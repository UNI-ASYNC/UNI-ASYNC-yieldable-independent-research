"""Map each vault position record (timestamp known from contract state) to its on-chain transaction.
Read-only: eth_getBlockByNumber, eth_getLogs, eth_getTransactionReceipt."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from rpc import rpc
from abi import word

R = ["https://56.rpc.thirdweb.com", "https://bsc-mainnet.gateway.tatum.io", "https://api.zan.top/bsc-mainnet"]
USDT = "0x55d398326f99059fF775485246999027B3197955"
T = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
V = "0x0d252f554cc011d89416414b815d7707bb23cf14"
_ts = {}

def bts(n):
    if n not in _ts:
        _ts[n] = int(rpc("eth_getBlockByNumber", [hex(n), False], rpcs=R)["timestamp"], 16)
    return _ts[n]

def first_block_at_or_after(ts, lo, hi):
    # interpolation + binary search; invariant bts(lo) < ts <= bts(hi)
    while hi - lo > 1:
        tl, th = bts(lo), bts(hi)
        if th == tl: mid = (lo + hi) // 2
        else:
            mid = lo + int((ts - tl) * (hi - lo) / (th - tl))
            mid = min(max(mid, lo + 1), hi - 1)
            # mix with bisection to guarantee convergence
            if hi - lo > 64: mid = (mid * 3 + (lo + hi) // 2) // 4
        if bts(mid) < ts: lo = mid
        else: hi = mid
    return hi

def logs(fr, to, topics):
    for i in range(6):
        try: return rpc("eth_getLogs", [{"address": USDT, "topics": topics, "fromBlock": hex(fr), "toBlock": hex(to)}], rpcs=R[:1], retries=1)
        except Exception as e: err = e; time.sleep(1 + i)
    raise err

def main(reports, out):
    d = json.load(open(reports))
    events = []
    for u in d["users"]:
        for p in u["positions"]:
            events.append({"uid": u["uid"], "account": u["account"], "ts": p[0], "seq": p[1], "deposit": p[4], "claim": p[5]})
    done = {}
    if os.path.exists(out):
        for l in open(out): x = json.loads(l); done[(x["uid"], x["seq"])] = 1
    lo_anchor, hi_anchor = 56_970_000, int(rpc("eth_blockNumber", [], rpcs=R), 16)
    import threading
    from concurrent.futures import ThreadPoolExecutor
    lock = threading.Lock()
    f = open(out, "a")
    def work(ev):
        try:
            one(ev, f, lock, lo_anchor, hi_anchor)
        except Exception as e:
            print("ERR", ev["uid"], ev["seq"], e, flush=True)
    todo = [ev for ev in events if (ev["uid"], ev["seq"]) not in done and (ev["claim"] > 0 or (ev["uid"], ev["seq"]) == (13, 32))]
    print("todo", len(todo), flush=True)
    with ThreadPoolExecutor(int(os.environ.get("W", "6"))) as ex:
        list(ex.map(work, todo))

def one(ev, f, lock, lo_anchor, hi_anchor):
    if True:
            b0 = first_block_at_or_after(ev["ts"], lo_anchor, hi_anchor)
            b1 = first_block_at_or_after(ev["ts"] + 1, b0 - 1, hi_anchor) - 1
            acct = "0x" + word(ev["account"])
            if ev["deposit"] > 0: topics = [T, None, "0x" + word(V)]
            else: topics = [T, "0x" + word(V), None]
            found = logs(b0, max(b0, b1), topics)
            txs = sorted({l["transactionHash"] for l in found})
            matched = []
            for h in txs:
                tx = rpc("eth_getTransactionByHash", [h], rpcs=R)
                rc = rpc("eth_getTransactionReceipt", [h], rpcs=R)
                transfers = [{"li": int(l["logIndex"], 16), "from": "0x" + l["topics"][1][-40:], "to": "0x" + l["topics"][2][-40:], "value": str(int(l["data"], 16))}
                             for l in rc["logs"] if l["address"].lower() == USDT.lower() and l["topics"] and l["topics"][0] == T and len(l["topics"]) == 3]
                matched.append({"tx": h, "bn": int(rc["blockNumber"], 16), "tx_from": tx["from"], "tx_to": tx["to"], "selector": tx["input"][:10],
                                "status": int(rc["status"], 16), "gasUsed": int(rc["gasUsed"], 16), "transfers": transfers})
            # choose the tx sent by the user account where possible
            ev["candidates"] = matched
            ev["block_range"] = [b0, b1]
            with lock:
                f.write(json.dumps(ev) + "\n"); f.flush()

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
