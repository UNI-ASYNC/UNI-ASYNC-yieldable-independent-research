"""Locate every outgoing transaction of an EOA by bisecting its historical nonce (archive eth_getTransactionCount),
then decode the tx and its USDT transfers. Read-only."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from rpc import rpc

R = ["https://bscrpc.pancakeswap.finance", "https://bsc-mainnet.public.blastapi.io"]
RX = ["https://bsc-dataseed.bnbchain.org", "https://bsc-dataseed1.defibit.io", "https://bsc-dataseed2.ninicoin.io"]
USDT = "0x55d398326f99059ff775485246999027b3197955"
T = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"

def nonce(a, b): return int(rpc("eth_getTransactionCount", [a, hex(b)], rpcs=R), 16)

def change_blocks(a, lo, hi, nlo, nhi, out):
    """blocks where nonce increases; nonce(lo)=nlo, nonce(hi)=nhi"""
    if nlo == nhi: return
    if hi - lo == 1: out.append((hi, nlo, nhi)); return
    m = (lo + hi) // 2; nm = nonce(a, m)
    change_blocks(a, lo, m, nlo, nm, out); change_blocks(a, m, hi, nm, nhi, out)

def decode_block(a, b):
    blk = rpc("eth_getBlockByNumber", [hex(b), True], rpcs=RX + R)
    rows = []
    for t in blk["transactions"]:
        if t["from"].lower() != a.lower(): continue
        rc = rpc("eth_getTransactionReceipt", [t["hash"]], rpcs=RX + R)
        tr = [{"token": l["address"].lower(), "from": "0x" + l["topics"][1][-40:], "to": "0x" + l["topics"][2][-40:], "value": str(int(l["data"], 16))}
              for l in rc["logs"] if l["topics"] and l["topics"][0] == T and len(l["topics"]) == 3]
        rows.append({"tx": t["hash"], "bn": b, "ts": int(blk["timestamp"], 16), "nonce": int(t["nonce"], 16), "to": t["to"], "value_bnb": int(t["value"], 16) / 1e18,
                     "selector": t["input"][:10], "status": int(rc["status"], 16), "erc20": tr})
    return rows

if __name__ == "__main__":
    a, label, lo, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
    hi = int(rpc("eth_blockNumber", [], rpcs=R), 16)
    nlo, nhi = nonce(a, lo), nonce(a, hi)
    cb = []
    change_blocks(a, lo, hi, nlo, nhi, cb)
    res = {"address": a, "label": label, "scan_from_block": lo, "nonce_at_start": nlo, "nonce_now": nhi, "txs": []}
    for b, _, _ in cb:
        res["txs"] += decode_block(a, b)
    json.dump(res, open(out, "w"), indent=1)
    print(label, "nonce", nlo, "->", nhi, "found txs", len(res["txs"]), flush=True)
