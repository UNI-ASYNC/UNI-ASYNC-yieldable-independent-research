"""Classify every external USDT recipient of the allocation wallets (read-only)."""
import csv, json, os, sys, urllib.request, collections
sys.path.insert(0, os.path.dirname(__file__))
from rpc import rpc, erc20_balance, USDT
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = ["https://bsc-dataseed.bnbchain.org", "https://bsc-dataseed1.defibit.io", "https://bsc-dataseed2.ninicoin.io"]
rows = list(csv.DictReader(open(os.path.join(ROOT, "FINANCIAL_TRANSACTION_LEDGER.csv"), encoding="utf-8")))
users = {u["account"].lower(): u["uid"] for u in json.load(open(os.path.join(ROOT, "evidence/chain/vault_user_reports_latest.json")))["users"]}
users.update({"0xa857dfb740396db406d91aea65256da4d21721e4": 28, "0xb1849912a0e8ef50a4e3db44490bfa4736fe1762": 29})
ext = collections.defaultdict(lambda: {"usdt": 0.0, "n": 0, "senders": collections.Counter(), "first_block": None, "txs": []})
for r in rows:
    if not r["category"].startswith("Outflow to external"): continue
    e = ext[r["to"]]; v = float(r["amount_usdt"]); e["usdt"] += v; e["n"] += 1
    e["senders"][r["from_label"]] += v; b = int(r["block"]); e["first_block"] = min(e["first_block"] or b, b); e["txs"].append(r["tx_hash"])
BRIDGE = ("Mayan", "MetaRouter", "MetaBridge", "Bridgers", "Bridge", "Forwarder", "Stargate", "Portal", "Router")
out = []
for a, e in sorted(ext.items(), key=lambda kv: -kv[1]["usdt"]):
    code = rpc("eth_getCode", [a, "latest"], rpcs=R); nb = (len(code) - 2) // 2
    nonce = int(rpc("eth_getTransactionCount", [a, "latest"], rpcs=R), 16)
    bal = erc20_balance(USDT, a) / 1e18
    name = ""
    if nb > 23:
        try:
            s = json.load(urllib.request.urlopen(urllib.request.Request(f"https://sourcify.dev/server/v2/contract/56/{a}?fields=compilation", headers={"User-Agent": "r"}), timeout=30))
            name = ((s.get("compilation") or {}).get("fullyQualifiedName") or "").split(":")[-1]
        except Exception: name = "unverified"
    if a in users: cls = f"Vault depositor (uid {users[a]})"
    elif nb > 23 and "PancakeV3Pool" in name: cls = "DEX pool (swap leg, not a final recipient)"
    elif nb > 23 and any(k in name for k in BRIDGE): cls = "Cross-chain bridge (destination off-BSC)"
    elif nb > 23: cls = "Contract (" + (name or "unverified") + ")"
    elif nb == 23: cls = "EOA with EIP-7702 delegation"
    else: cls = "EOA"
    out.append({"recipient": a, "usdt_received": round(e["usdt"], 6), "transfers": e["n"], "from_wallets": "; ".join(f"{k} {v:.2f}" for k, v in e["senders"].most_common()),
                "first_block": e["first_block"], "code_bytes": nb, "contract_name": name, "nonce_now": nonce, "usdt_balance_now": round(bal, 6), "class": cls})
    print(cls, a, round(e["usdt"], 2), "nonce", nonce, name, flush=True)
with open(os.path.join(ROOT, "evidence/pass2/external_recipients_classified.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
c = collections.Counter(); s = collections.Counter()
for o in out: k = o["class"].split(" (")[0]; c[k] += 1; s[k] += o["usdt_received"]
for k in c: print(f"{k:45s} {c[k]:4d} {s[k]:12.2f}")
print("total", round(sum(s.values()), 2), "recipients", len(out))
