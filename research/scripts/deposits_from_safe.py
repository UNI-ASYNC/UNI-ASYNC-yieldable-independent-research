"""Decode every vault deposit tx using tx hashes indexed by the Safe Transaction Service (vault -> Treasury Safe payouts)."""
import json, os, sys, datetime as dt
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(__file__))
from rpc import rpc

USDT = "0x55d398326f99059ff775485246999027b3197955"
T = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
V = "0x0d252f554cc011d89416414b815d7707bb23cf14"
R = ["https://bsc-dataseed.bnbchain.org", "https://bsc-dataseed1.defibit.io", "https://bsc-dataseed2.ninicoin.io", "https://56.rpc.thirdweb.com"]

safe = json.load(open(sys.argv[1]))
hashes = sorted({t["transactionHash"] for t in safe["transfers"]
                 if (t.get("tokenAddress") or "").lower() == USDT and t["from"].lower() == V})
print("candidate deposit txs", len(hashes), flush=True)

def one(h):
    tx = rpc("eth_getTransactionByHash", [h], rpcs=R); rc = rpc("eth_getTransactionReceipt", [h], rpcs=R)
    blk = rpc("eth_getBlockByNumber", [rc["blockNumber"], False], rpcs=R)
    tr = [{"li": int(l["logIndex"], 16), "from": "0x" + l["topics"][1][-40:], "to": "0x" + l["topics"][2][-40:], "value": str(int(l["data"], 16))}
          for l in rc["logs"] if l["address"].lower() == USDT and l["topics"] and l["topics"][0] == T and len(l["topics"]) == 3]
    return {"tx": h, "bn": int(rc["blockNumber"], 16), "ts": int(blk["timestamp"], 16), "tx_from": tx["from"], "tx_to": tx["to"],
            "selector": tx["input"][:10], "status": int(rc["status"], 16), "transfers": tr}

with ThreadPoolExecutor(4) as ex:
    res = list(ex.map(one, hashes))
with open(sys.argv[2], "w") as f:
    for r in sorted(res, key=lambda r: (r["bn"], r["tx"])): f.write(json.dumps(r) + "\n")
print("written", len(res))
