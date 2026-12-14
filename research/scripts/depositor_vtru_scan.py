"""Scan every Yieldable depositor address on the Vitruveo chain for all incoming VTRU (native and internal) and token receipts. Read-only."""
import json, os, sys, time, collections
sys.path.insert(0, os.path.dirname(__file__))
from vtru_probe import get, pages
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "evidence/chain/vault_user_reports_latest.json")))
addrs = {u["account"].lower(): u["uid"] for u in D["users"]}
addrs.update({"0xa857dfb740396db406d91aea65256da4d21721e4": 28, "0xb1849912a0e8ef50a4e3db44490bfa4736fe1762": 29})
out = {}
for a, uid in addrs.items():
    info = get(f"/addresses/{a}") or {}
    txs = pages(f"/addresses/{a}/transactions", maxp=10) if info else []
    itx = pages(f"/addresses/{a}/internal-transactions", maxp=5) if info else []
    tt = pages(f"/addresses/{a}/token-transfers", maxp=5) if info else []
    inc = []
    for t in txs:
        if t["to"] and t["to"]["hash"].lower() == a and int(t["value"]) > 0 and t.get("status") == "ok":
            inc.append({"kind": "native", "tx": t["hash"], "block": t.get("block_number"), "ts": t["timestamp"], "from": t["from"]["hash"], "vtru": int(t["value"]) / 1e18})
    for t in itx:
        if t["to"] and t["to"]["hash"].lower() == a and int(t["value"]) > 0:
            inc.append({"kind": "internal", "tx": t["transaction_hash"], "block": t.get("block_number"), "ts": t["timestamp"], "from": t["from"]["hash"], "vtru": int(t["value"]) / 1e18})
    outv = sum(int(t["value"]) / 1e18 for t in txs if t["from"]["hash"].lower() == a)
    out[a] = {"uid": uid, "exists": bool(info), "balance_vtru": int(info.get("coin_balance") or 0) / 1e18, "tx_count": len(txs), "incoming": inc,
              "vtru_sent_out": outv, "token_transfers": [{"tx": x.get("transaction_hash"), "ts": x["timestamp"], "symbol": (x.get("token") or {}).get("symbol"),
              "type": (x.get("token") or {}).get("type"), "from": x["from"]["hash"], "to": x["to"]["hash"], "total": x.get("total")} for x in tt]}
    s = collections.Counter()
    for i in inc: s[i["from"]] += i["vtru"]
    if inc or tt: print(uid, a, "in:", {k[:10]: round(v, 2) for k, v in s.items()}, "tokens:", len(tt), "bal", round(out[a]["balance_vtru"], 2), flush=True)
    time.sleep(0.25)
json.dump(out, open(os.path.join(ROOT, "evidence/pass3/depositor_vitruveo_scan.json"), "w"), indent=1)
print("scanned", len(out), "with any VTRU receipt", sum(1 for v in out.values() if v["incoming"]))
