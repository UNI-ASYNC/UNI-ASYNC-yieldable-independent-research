"""Build VTRU_DISTRIBUTION_LEDGER.csv (no network): custody chain from CoreStakeV2 -> 'Treasury' -> 0x8D82 -> 0xb15d -> 'Yieldable Multi-Sig' -> 0x965e -> recipients,
plus other VTRU paid to Yieldable depositors (DemoTest multisig, ecosystem distributor 0x221a)."""
import csv, json, os, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(ROOT, "evidence/pass3/vtru_custody_chain.json")))
D = json.load(open(os.path.join(ROOT, "evidence/chain/vault_user_reports_latest.json")))
users = {u["account"].lower(): u["uid"] for u in D["users"]}
LAB = {"0x24b0bb73c1d1a6ee11c48cda1ce35be0f7811881": "CoreStakeV2 proxy (staking)", "0xbd48bcc0f11d851448ef99c2d8189934ce721bc3": "MutexWallet 'Treasury' (3-of-3)",
       "0x8d8258bd0ac3cb37e0f7e1c27b867475d4a9330d": "EOA 0x8D82 (intermediate)", "0xb15d66b66a2ac9ff29762adae4b80d4705ca406f": "EOA 0xb15d (creator/signer of Yieldable Multi-Sig)",
       "0x75c416c07823425200427b0e3ff7e0413e7c75c4": "MutexWallet 'Yieldable Multi-Sig' (3-of-4)", "0x965e0f3bd11548db93ac5e8d2cc41d5c84038f22": "EOA 0x965e (disbursement)",
       "0x221a92356d95668e63377d42fecef60ec26a23b2": "EOA 0x221a (ecosystem distributor)", "0x950c59ccfc6e069be50971fda1a6755798a699b7": "VIP proxy (Pretrend)",
       "0x8e7c7f0df435be6773641f8cf62c590d7dde5a8a": "Revenue-share proxy", "0xa722cdbec2be4ce92b83f403e3924beb344afe5b": "Yieldable Data allocation wallet",
       "0x352db29ada70ebe33b928a135ccab577468487fd": "WalletFactory", "0xfee06aec4d6b555ec1373ce29071c14f82863281": "EOA 0xFEE06 (VIP deployer)",
       "0x30c8a936fa629e351a2ac85a0437814ec50e70c6": "MutexWallet 'Operations' (3-of-3)", "0x43b645ce2091e3d8780a6d3f487b197ca94782d9": "MutexWallet 'DemoTest' (2-of-3)"}
def lab(a):
    a = a.lower()
    if a in users: return f"Yieldable depositor uid {users[a]}"
    return LAB.get(a, "unidentified")
rows = []; seen = set()
def add(stage, tx, block, ts, frm, to, wei, fee, approval, note=""):
    k = (tx, frm.lower(), to.lower(), str(wei))
    if k in seen: return
    seen.add(k)
    rows.append({"stage": stage, "tx_hash": tx, "block": block, "timestamp_utc": ts, "from": frm.lower(), "from_label": lab(frm), "to": to.lower(), "to_label": lab(to),
                 "amount_wei": str(wei), "amount_vtru": f"{int(wei)/1e18:.18f}".rstrip("0").rstrip("."), "fee_paid_by_sender_vtru": fee, "approval": approval, "note": note})
APPROVE = {}  # MutexWallet executions: approval = creator + signers (from tx list ordering)
tre = C["treasury_ms_bd48"]
seq = sorted(tre["txs"], key=lambda t: t["timestamp"]); cur = []
for t in seq:
    m = t.get("method"); cur.append(f"{m} by {t['from']['hash']} ({t['hash'][:12]}…)")
    if m == "signTransaction" and len([c for c in cur if c.startswith('signTransaction')]) == 2:
        APPROVE[t["hash"]] = "; ".join(cur); cur = []
for t in sorted(tre["internal"], key=lambda t: t["timestamp"]):
    v = int(t["value"])
    if v == 0: continue
    to = (t["to"] or {}).get("hash", ""); frm = t["from"]["hash"]
    if to.lower() == "0x5247a266c6ee8bab8ebb9ee248a9e832982f2cc9": continue  # delegatecall plumbing to implementation
    stage = "S1 Treasury funding" if to.lower() == tre["address"].lower() else "S2 Treasury outflow"
    add(stage, t["transaction_hash"], t.get("block_number"), t["timestamp"], frm, to, v, "", APPROVE.get(t["transaction_hash"], "3-of-3 MutexWallet execution" if stage.startswith("S2") else ""),
        "creation funding via WalletFactory.createWallet (tx sender 0xFEE06)" if t["transaction_hash"].startswith("0x5e6f02d9") else ("released from CoreStakeV2 staking proxy" if frm.lower().startswith("0x24b0") else ""))
for k, stage in [("hop_8D82", "S3 0x8D82 outflow"), ("creator_b15d", "S4 0xb15d"), ("disburser_965e", "S6 disbursement")]:
    o = C[k]; a = o["address"].lower()
    for t in sorted(o["txs"], key=lambda t: t["timestamp"]):
        v = int(t["value"])
        if v == 0 or t.get("status") != "ok": continue
        if t["from"]["hash"].lower() != a and not (k == "creator_b15d"): continue
        fee = int((t.get("fee") or {}).get("value") or 0) / 1e18
        add(stage, t["hash"], t.get("block_number") or t.get("block"), t["timestamp"], t["from"]["hash"], t["to"]["hash"], v, f"{fee:.18f}".rstrip("0"), "single-key EOA")
ms = C["yieldable_ms_75c4"]
appr = "; ".join(f"{t.get('method')} by {t['from']['hash']} ({t['hash'][:12]}…)" for t in sorted(ms["txs"], key=lambda t: t["timestamp"]) if t.get("method") in ("createTransaction", "signTransaction"))
for t in ms["internal"]:
    v = int(t["value"]); to = (t["to"] or {}).get("hash", "")
    if v and to.lower() != "0x5247a266c6ee8bab8ebb9ee248a9e832982f2cc9" and t["from"]["hash"].lower() == ms["address"].lower():
        add("S5 Yieldable Multi-Sig release", t["transaction_hash"], t.get("block_number"), t["timestamp"], t["from"]["hash"], to, v, "", "3-of-4 MutexWallet: " + appr)
# other VTRU to depositors
dep = json.load(open(os.path.join(ROOT, "evidence/pass3/depositor_vitruveo_scan.json")))
for a, v in dep.items():
    for i in v["incoming"]:
        if i["from"].lower() in ("0x43b645ce2091e3d8780a6d3f487b197ca94782d9", "0x221a92356d95668e63377d42fecef60ec26a23b2"):
            add("S7 other VTRU to Yieldable depositors", i["tx"], i.get("block"), i["ts"], i["from"], a, int(round(i["vtru"] * 1e18)), "",
                "DemoTest 2-of-3 MutexWallet" if i["from"].lower().startswith("0x43b6") else "single-key EOA",
                "ecosystem-wide distribution: 25 recipients x 31,436 VTRU; only 3 are Yieldable depositors" if i["from"].lower().startswith("0x221a") else "")
rows.sort(key=lambda r: (r["timestamp_utc"], r["stage"]))
with open(os.path.join(ROOT, "VTRU_DISTRIBUTION_LEDGER.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
s = collections.Counter(); n = collections.Counter()
for r in rows: s[(r["stage"], r["to_label"].split(" uid")[0])] += int(r["amount_wei"]) / 1e18; n[(r["stage"], r["to_label"].split(" uid")[0])] += 1
for k in sorted(s): print(f"{k[0]:38s} {k[1]:48s} {n[k]:4d} {s[k]:>18,.6f}")
print("rows", len(rows))
