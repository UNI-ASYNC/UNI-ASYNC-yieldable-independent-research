"""Build EXTERNAL_RECIPIENT_TRACE.csv from recipient classification + second-hop traces (no network except optional profiling of new destinations)."""
import csv, json, glob, os, sys, collections
sys.path.insert(0, os.path.dirname(__file__))
from rpc import rpc, erc20_balance, USDT
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
U = USDT.lower()
cls = {r["recipient"]: r for r in csv.DictReader(open(os.path.join(ROOT, "evidence/pass2/external_recipients_classified.csv"), encoding="utf-8"))}
hop = {}
for f in glob.glob(os.path.join(ROOT, "evidence/pass2/hop2/*.json")):
    d = json.load(open(f)); hop[d["address"].lower()] = d
dest_tot = collections.Counter(); rows = []
for a, c in cls.items():
    d = hop.get(a); outs = collections.Counter(); first_out = None
    if d:
        for t in d["txs"]:
            for x in t["erc20"]:
                if x["token"] == U and x["from"].lower() == a:
                    outs[x["to"].lower()] += int(x["value"]) / 1e18; first_out = first_out or t["ts"]
    for k, v in outs.items(): dest_tot[k] += v
    rows.append({**{k: c[k] for k in ("recipient", "usdt_received", "from_wallets", "class", "nonce_now", "usdt_balance_now", "contract_name")},
                 "hop2_traced": "yes" if d else ("n/a (" + ("bridge/pool/contract" if not c["class"].startswith("EOA") else "not traced") + ")"),
                 "hop2_usdt_out_total": round(sum(outs.values()), 6), "hop2_destinations": "; ".join(f"{k} {v:.2f}" for k, v in outs.most_common(3)),
                 "hop2_dest_is_another_listed_recipient": "yes" if any(k in cls for k in outs) else "no"})
prof = {}
for k, v in dest_tot.most_common(8):
    code = (len(rpc("eth_getCode", [k, "latest"])) - 2) // 2; n = int(rpc("eth_getTransactionCount", [k, "latest"]), 16)
    prof[k] = {"usdt_in_from_traced": round(v, 2), "code_bytes": code, "nonce": n, "usdt_balance": round(erc20_balance(USDT, k) / 1e18, 2)}
with open(os.path.join(ROOT, "EXTERNAL_RECIPIENT_TRACE.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
json.dump(prof, open(os.path.join(ROOT, "evidence/pass2/hop2_destination_profiles.json"), "w"), indent=1)
traced = [r for r in rows if r["hop2_traced"] == "yes"]
print("recipients", len(rows), "traced", len(traced), "received by traced", round(sum(float(r["usdt_received"]) for r in traced), 2))
print("destinations:", json.dumps(prof, indent=1))
to_main = sum(1 for r in traced if r["hop2_destinations"].startswith(next(iter(prof), "x")))
print("traced recipients whose top destination is the main collector:", to_main)
print("traced with zero USDT out (still holding / other path):", [(r["recipient"], r["usdt_balance_now"]) for r in traced if r["hop2_usdt_out_total"] == 0])
