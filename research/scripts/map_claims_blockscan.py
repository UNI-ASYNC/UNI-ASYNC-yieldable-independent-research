"""Map remaining claim records to transactions without eth_getLogs: locate the block(s) with the record's timestamp
on standard BSC full nodes, scan their transactions for calls to the vault from the account, decode receipts. Read-only."""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(__file__))
from rpc import rpc
import map_events as me

R = ["https://bsc-dataseed.bnbchain.org", "https://bsc-dataseed1.defibit.io", "https://bsc-dataseed2.ninicoin.io", "https://bsc-dataseed1.ninicoin.io", "https://bsc-dataseed2.defibit.io"]
me.R = R  # use full nodes for block headers
V = "0x0d252f554cc011d89416414b815d7707bb23cf14"
USDT = "0x55d398326f99059ff775485246999027b3197955"
T = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"

def one(ev, hi):
    b0 = me.first_block_at_or_after(ev["ts"], 56_970_000, hi)
    b1 = me.first_block_at_or_after(ev["ts"] + 1, b0 - 1, hi) - 1
    matched = []
    for b in range(b0, max(b0, b1) + 1):
        blk = rpc("eth_getBlockByNumber", [hex(b), True], rpcs=R)
        for t in blk["transactions"]:
            if (t.get("to") or "").lower() != V: continue
            rc = rpc("eth_getTransactionReceipt", [t["hash"]], rpcs=R)
            tr = [{"li": int(l["logIndex"], 16), "from": "0x" + l["topics"][1][-40:], "to": "0x" + l["topics"][2][-40:], "value": str(int(l["data"], 16))}
                  for l in rc["logs"] if l["address"].lower() == USDT and l["topics"] and l["topics"][0] == T and len(l["topics"]) == 3]
            matched.append({"tx": t["hash"], "bn": b, "tx_from": t["from"], "tx_to": t["to"], "selector": t["input"][:10],
                            "status": int(rc["status"], 16), "gasUsed": int(rc["gasUsed"], 16), "transfers": tr})
    ev["candidates"] = matched; ev["block_range"] = [b0, b1]; ev["method"] = "blockscan"
    return ev

if __name__ == "__main__":
    reports, out = sys.argv[1], sys.argv[2]
    d = json.load(open(reports))
    done = {(json.loads(l)["uid"], json.loads(l)["seq"]) for l in open(out)}
    todo = [{"uid": u["uid"], "account": u["account"], "ts": p[0], "seq": p[1], "deposit": p[4], "claim": p[5]}
            for u in d["users"] for p in u["positions"] if p[5] > 0 and (u["uid"], p[1]) not in done]
    print("todo", len(todo), flush=True)
    hi = int(rpc("eth_blockNumber", [], rpcs=R), 16)
    with open(out, "a") as f, ThreadPoolExecutor(3) as ex:
        for ev in ex.map(lambda e: one(e, hi), todo):
            f.write(json.dumps(ev) + "\n"); f.flush()
    print("done", flush=True)
