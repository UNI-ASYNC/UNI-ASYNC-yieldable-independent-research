"""Read-only BSC JSON-RPC helper. Only eth_* read methods are used; no signing, no sends."""
import json, sys, time, urllib.request

RPCS = [
    "https://bsc-dataseed.bnbchain.org",
    "https://bsc-dataseed1.defibit.io",
    "https://bsc-rpc.publicnode.com",
    "https://bsc.drpc.org",
    "https://1rpc.io/bnb",
]
ALLOWED = {"eth_getCode", "eth_getTransactionCount", "eth_getBalance", "eth_call", "eth_blockNumber",
           "eth_getStorageAt", "eth_getTransactionByHash", "eth_getTransactionReceipt", "eth_getBlockByNumber",
           "eth_getLogs", "eth_chainId", "debug_traceTransaction", "trace_transaction"}

def rpc(method, params, rpcs=None, retries=2, rounds=4):
    assert method in ALLOWED, method
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    last = None
    for rnd in range(rounds):
        limited = False
        for url in (rpcs or RPCS):
            for _ in range(retries):
                try:
                    req = urllib.request.Request(url, body, {"Content-Type": "application/json", "User-Agent": "rpc-reader/1.0"})
                    r = json.load(urllib.request.urlopen(req, timeout=30))
                    if "error" in r:
                        last = (url, r["error"])
                        if "rate" in str(r["error"]).lower() or "limit" in str(r["error"]).lower() and "range" not in str(r["error"]).lower():
                            limited = True
                        break
                    return r["result"]
                except Exception as e:
                    last = (url, repr(e))
                    if "429" in repr(e) or "503" in repr(e) or "timed out" in repr(e): limited = True
                    time.sleep(0.5)
        if not limited: break
        time.sleep(3 * (rnd + 1))
    raise RuntimeError(f"{method} failed: {last}")

USDT = "0x55d398326f99059fF775485246999027B3197955"

def erc20_balance(token, addr, block="latest"):
    data = "0x70a08231" + addr[2:].lower().rjust(64, "0")
    return int(rpc("eth_call", [{"to": token, "data": data}, block]), 16)

if __name__ == "__main__":
    print(json.dumps(rpc(sys.argv[1], json.loads(sys.argv[2])), indent=1))
