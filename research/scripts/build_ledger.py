"""Build FINANCIAL_TRANSACTION_LEDGER.csv from decoded evidence (no network)."""
import csv, json, glob, os, datetime as dt, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = os.path.join(ROOT, "evidence", "chain")
USDT = "0x55d398326f99059ff775485246999027b3197955"
V = "0x0d252f554cc011d89416414b815d7707bb23cf14"
LAB = {V: "Vault", "0x0baf38dc7fca07a58c64f657ffccb471da1de0a4": "Treasury Safe", "0x33ad01c7ea2878933391c1192ba108dc15867037": "Vitruveo Safe v1",
       "0x1900cf423cd5a69340a6482979dda0da29ce9093": "vitruveo-treasury v2", "0xc43fa4f44e58c3e01e6148242ebdfdff920b02cc": "Investment",
       "0xe42f3a5c4e0b73a026e70e65a17daf78f0e4e24c": "Support", "0x903df903cd3faffc32beaf78127ca5193dfcadce": "Operations",
       "0xbaccda0dd59d5121ed13c85c802dd03d12382a6e": "Development", "0xdd0de6583e49e2a9890a0da010ec1036965f71f5": "Marketing",
       "0xa722cdbec2be4ce92b83f403e3924beb344afe5b": "Data", "0x2b4fcc7a2b80ac4c0093c56f0bd3023e3078a347": "Admin/Deployer EOA"}
INTERNAL = set(LAB)
SPLIT = {"0x0baf38dc7fca07a58c64f657ffccb471da1de0a4": "Treasury allocation (18%)", "0x33ad01c7ea2878933391c1192ba108dc15867037": "vitruveo-treasury allocation (25%, v1)",
         "0x1900cf423cd5a69340a6482979dda0da29ce9093": "vitruveo-treasury allocation (20%)", "0xc43fa4f44e58c3e01e6148242ebdfdff920b02cc": "Investment allocation (20%)",
         "0xe42f3a5c4e0b73a026e70e65a17daf78f0e4e24c": "Support allocation (8%/12%)", "0x903df903cd3faffc32beaf78127ca5193dfcadce": "Operations allocation (5%)",
         "0xbaccda0dd59d5121ed13c85c802dd03d12382a6e": "Developer compensation allocation (5%)", "0xdd0de6583e49e2a9890a0da010ec1036965f71f5": "Marketing allocation (2%)",
         "0xa722cdbec2be4ce92b83f403e3924beb344afe5b": "Data allocation (1%)"}
def iso(ts): return dt.datetime.fromtimestamp(int(ts), dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
def lab(a): return LAB.get(a.lower(), "external")
rows = []; seen = set()
def add(tx, li, bn, ts, frm, to, val, cat, src, basis="On-chain fact", note=""):
    k = (tx, li, frm.lower(), to.lower(), str(val))
    if k in seen: return
    seen.add(k)
    rows.append({"tx_hash": tx, "log_index": li, "block": bn, "date_utc": iso(ts) if ts else "", "token": "BSC-USD", "from": frm.lower(), "from_label": lab(frm), "to": to.lower(), "to_label": lab(to),
                 "amount_usdt": f"{int(val) / 1e18:.6f}", "category": cat, "internal_transfer": "yes" if frm.lower() in INTERNAL and to.lower() in INTERNAL else "no", "source": src, "basis": basis, "note": note})

# deposits (and their splits)
deps = [json.loads(l) for l in open(os.path.join(E, "events", "deposits_via_safe.jsonl"))]
evs = [json.loads(l) for l in open(os.path.join(E, "events", "vault_events.jsonl"))]
for e in evs:
    if e["deposit"] > 0 and (e["uid"], e["seq"]) == (13, 32):
        c = [x for x in e["candidates"] if x["tx_from"].lower() == e["account"]][0]
        deps.append({"tx": c["tx"], "bn": c["bn"], "ts": e["ts"], "transfers": c["transfers"]})
for x in deps:
    for t in x["transfers"]:
        if t["to"] == V: add(x["tx"], t["li"], x["bn"], x["ts"], t["from"], t["to"], t["value"], "User deposit", "receipt (tx hash from Safe Tx Service / timestamp match)")
        elif t["from"] == V:
            cat = SPLIT.get(t["to"], "Referral payment")
            add(x["tx"], t["li"], x["bn"], x["ts"], t["from"], t["to"], t["value"], cat, "receipt")
# claims
for e in evs:
    if e["claim"] <= 0: continue
    c = [x for x in e["candidates"] if x["selector"] == "0x4e71d92d" and x["status"] == 1]
    p = [x for x in c if x["tx_from"].lower() == e["account"].lower()] or c
    if len(p) != 1: continue
    x = p[0]
    for t in x["transfers"]:
        if t["from"] == V:
            fee = e["claim"] - int(t["value"])
            add(x["tx"], t["li"], x["bn"], e["ts"], t["from"], t["to"], t["value"], "Interest claim payout (net of stability fee)", "receipt (located via vault ledger timestamp)",
                note=f"gross booked {e['claim']/1e18:.6f}; fee retained {fee/1e18:.6f}")
# Safes
for s in glob.glob(os.path.join(E, "safe", "safe_*.json")):
    d = json.load(open(s)); me = d["info"]["address"].lower()
    for t in d["transfers"]:
        if (t.get("tokenAddress") or "").lower() != USDT: continue
        frm, to = t["from"].lower(), t["to"].lower()
        if frm == V: continue  # already from receipts
        ts = dt.datetime.fromisoformat(t["executionDate"].replace("Z", "+00:00")).timestamp()
        if to == V: cat = "Treasury top-up to vault (reinvestment)"
        elif frm == "0x33ad01c7ea2878933391c1192ba108dc15867037" and to == "0x1900cf423cd5a69340a6482979dda0da29ce9093": cat = "Vitruveo Safe v1 forward to vitruveo-treasury v2"
        elif frm == me and to == "0x1900cf423cd5a69340a6482979dda0da29ce9093": cat = "Treasury transfer to vitruveo-treasury wallet"
        elif frm == me: cat = "Treasury outflow (external)"
        else: cat = "Inflow to Safe (external)"
        add(t["transactionHash"], "", t["blockNumber"], ts, frm, to, t["value"], cat, "Safe Transaction Service (BSC-USD only; spam excluded)")
# EOA outflows
for f in glob.glob(os.path.join(E, "eoa", "*.json")):
    d = json.load(open(f))
    for t in d["txs"]:
        for x in t["erc20"]:
            if x["token"] != USDT or x["from"].lower() != d["address"].lower(): continue
            to = x["to"]
            cat = ("Internal transfer" if to in INTERNAL else "Outflow to external address") + f" from {d['label']}"
            add(t["tx"], "", t["bn"], t["ts"], x["from"], to, x["value"], cat, "nonce-bisection + receipt")
add('0x79a2bbf9dff94709a9b281ae55c4405d5b0513b0ece809e2b882c3ca16a1a72a', '', 60554046, 1757414089, '0xe51d5ea6f8a37448682449c2dbe76e02457b1092', V, 1100000000000000000, 'Direct transfer to vault (not via deposit)', 'located by archive balance-vs-ledger bisection')
rows.sort(key=lambda r: (int(r["block"] or 0), r["tx_hash"], str(r["log_index"])))
H = list(rows[0].keys())
with open(os.path.join(ROOT, "FINANCIAL_TRANSACTION_LEDGER.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=H); w.writeheader(); w.writerows(rows)
c = collections.Counter(); s = collections.Counter()
for r in rows: c[r["category"]] += 1; s[r["category"]] += float(r["amount_usdt"])
for k in sorted(c): print(f"{k:70s} {c[k]:5d} {s[k]:14.2f}")
print("rows", len(rows))
