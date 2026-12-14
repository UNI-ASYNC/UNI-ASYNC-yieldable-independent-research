"""Resumable read-only scan of USDT (BSC-USD) Transfer logs touching a watch-list of addresses.
Writes one JSON object per log to OUT (JSONL) and a checkpoint file. eth_getLogs only."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from rpc import rpc
from abi import word

USDT = "0x55d398326f99059fF775485246999027B3197955"
T = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
U = ["https://public-bsc-mainnet.fastnode.io"]
W = ["0x0d252f554cC011D89416414b815d7707bB23cF14", "0x903dF903CD3fafFC32beAf78127ca5193DFCadce",
     "0xbacCDa0DD59D5121ed13c85c802dD03D12382a6E", "0xDd0dE6583E49e2a9890a0da010Ec1036965f71f5",
     "0xC43fA4F44E58C3e01e6148242eBdFDff920B02cC", "0x0Baf38dC7FcA07A58c64F657ffCcB471da1DE0a4",
     "0xE42F3A5c4e0b73a026e70e65A17Daf78F0e4E24c", "0x1900cf423cD5a69340A6482979DdA0da29Ce9093",
     "0xa722cDBEC2be4ce92B83f403e3924bEb344AFe5B", "0x33Ad01C7ea2878933391C1192Ba108dc15867037",
     "0x2B4fCc7a2b80ac4C0093C56F0Bd3023E3078A347", "0x740e381f4fe7947020511748f4ce6be97c735aa9",
     "0x2999A78aabfD84673653961c227e0176c737d574", "0xE1B8dc9924f453c299d1a43Bd8A574FB41461555"]
TW = ["0x" + word(a) for a in W]

def get(fr, to, topics, depth=0):
    for attempt in range(6):
        try:
            return rpc("eth_getLogs", [{"address": USDT, "topics": topics, "fromBlock": hex(fr), "toBlock": hex(to)}], rpcs=U, retries=1)
        except Exception as e:
            msg = str(e)
            if to > fr and ("504" in msg or "exceed" in msg or "limit" in msg or "too many" in msg.lower()) and attempt >= 1:
                mid = (fr + to) // 2
                return get(fr, mid, topics, depth + 1) + get(mid + 1, to, topics, depth + 1)
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"failed {fr}-{to}")

def main(start, end, out, ckpt, step=10000):
    cur = start
    if os.path.exists(ckpt):
        cur = int(open(ckpt).read().strip()) + 1
    with open(out, "a") as f:
        while cur <= end:
            to = min(cur + step - 1, end)
            seen = set()
            for topics in ([T, TW, None], [T, None, TW]):
                for lg in get(cur, to, topics):
                    k = (lg["transactionHash"], lg["logIndex"])
                    if k in seen: continue
                    seen.add(k)
                    f.write(json.dumps({"tx": lg["transactionHash"], "li": int(lg["logIndex"], 16), "bn": int(lg["blockNumber"], 16),
                                        "from": "0x" + lg["topics"][1][-40:], "to": "0x" + lg["topics"][2][-40:],
                                        "value": str(int(lg["data"], 16))}) + "\n")
            f.flush(); open(ckpt, "w").write(str(to)); cur = to + 1

if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4])
