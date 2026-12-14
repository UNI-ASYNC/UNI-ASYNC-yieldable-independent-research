"""Exact (wei) reconciliation ledger of every BSC-USD movement into/out of the vault, with archive balance checks."""
import csv, json, os, sys, bisect, datetime as dt
sys.path.insert(0, os.path.dirname(__file__))
from rpc import rpc
from abi import word
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = "0x0d252f554cc011d89416414b815d7707bb23cf14"; USDT = "0x55d398326f99059fF775485246999027B3197955"
AR = ["https://bscrpc.pancakeswap.finance", "https://bsc-mainnet.public.blastapi.io"]
mv = {}  # (tx, li|key) -> row
def put(tx, li, bn, ts, frm, to, wei, cat):
    k = (tx, li, frm, to, wei)
    mv[k] = {"block": bn, "tx_hash": tx, "log_index": li, "date_utc": dt.datetime.fromtimestamp(ts, dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ") if ts else "",
             "from": frm, "to": to, "direction": "in" if to == V else "out", "amount_wei": wei, "category": cat}
for l in open(os.path.join(ROOT, "evidence/chain/events/deposits_via_safe.jsonl")):
    x = json.loads(l)
    for t in x["transfers"]:
        if V in (t["to"], t["from"]):
            put(x["tx"], t["li"], x["bn"], x["ts"], t["from"], t["to"], int(t["value"]), "deposit" if t["to"] == V else "splitter/referral payout")
for l in open(os.path.join(ROOT, "evidence/chain/events/vault_events.jsonl")):
    e = json.loads(l)
    c = [x for x in e["candidates"] if x["status"] == 1 and x["tx_from"].lower() == e["account"].lower()]
    if e["claim"] > 0: c = [x for x in c if x["selector"] == "0x4e71d92d"] or [x for x in e["candidates"] if x["selector"] == "0x4e71d92d" and x["status"] == 1]
    if not c: continue
    x = c[0]
    if e["deposit"] > 0 and (e["uid"], e["seq"]) != (13, 32): continue
    for t in x["transfers"]:
        if V in (t["to"], t["from"]):
            cat = "claim payout (net)" if e["claim"] > 0 else ("deposit" if t["to"] == V else "splitter/referral payout")
            put(x["tx"], t["li"], x["bn"], e["ts"], t["from"], t["to"], int(t["value"]), cat)
safe = json.load(open(os.path.join(ROOT, "evidence/chain/safe/safe_0x0Baf38dC7FcA07A58c64F657ffCcB471da1DE0a4.json")))
for t in safe["transfers"]:
    if (t.get("tokenAddress") or "").lower() == USDT.lower() and t["to"].lower() == V:
        ts = dt.datetime.fromisoformat(t["executionDate"].replace("Z", "+00:00")).timestamp()
        put(t["transactionHash"], "safe", t["blockNumber"], ts, t["from"].lower(), V, int(t["value"]), "treasury top-up")
extra = json.load(open(os.path.join(ROOT, "evidence/pass2/vault_residual_inflows.json"))) if os.path.exists(os.path.join(ROOT, "evidence/pass2/vault_residual_inflows.json")) else []
for x in extra: put(x["tx"], x["li"], x["bn"], x["ts"], x["from"], V, int(x["wei"]), "direct transfer (not via deposit)")
rows = sorted(mv.values(), key=lambda r: (r["block"], str(r["log_index"])))
bal = 0
for r in rows:
    bal += r["amount_wei"] if r["direction"] == "in" else -r["amount_wei"]; r["running_balance_wei"] = bal
blocks = [r["block"] for r in rows]; cum = [r["running_balance_wei"] for r in rows]
def L(b):
    i = bisect.bisect_right(blocks, b); return cum[i - 1] if i else 0
def onchain(b): return int(rpc("eth_call", [{"to": USDT, "data": "0x70a08231" + word(V)}, hex(b)], rpcs=AR), 16)
if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "write"
    if mode == "find":
        lo, hi = int(sys.argv[2]), int(sys.argv[3]); found = []
        def rec(a, b, da, db):
            if da == db: return
            if b - a == 1: found.append((b, db - da)); return
            m = (a + b) // 2; dm = onchain(m) - L(m); rec(a, m, da, dm); rec(m, b, dm, db)
        rec(lo, hi, onchain(lo) - L(lo), onchain(hi) - L(hi)); print("residual jumps (block, wei):", found)
        sys.exit()
    with open(os.path.join(ROOT, "VAULT_EXACT_RECONCILIATION_LEDGER.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    tot = {}
    for r in rows: tot[r["category"]] = tot.get(r["category"], 0) + r["amount_wei"]
    for k, v in tot.items(): print(f"{k:35s} {v:>30d} wei  = {v/1e18:,.18f}")
    final = onchain(138971702)
    print("ledger closing wei", bal, "on-chain closing wei", final, "difference wei", final - bal)
    for b in [58232148, 58293944, 60554045, 60554046, 70000000, 100000000, 138971702]:
        print("checkpoint", b, "onchain-ledger diff wei", onchain(b) - L(b))
