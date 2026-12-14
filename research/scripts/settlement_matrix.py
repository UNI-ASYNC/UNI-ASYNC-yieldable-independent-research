"""Build CUSTOMER_SETTLEMENT_MATRIX.csv (no network)."""
import csv, json, os, datetime as dt, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rec = {r["account"]: r for r in csv.DictReader(open(os.path.join(ROOT, "CUSTOMER_BALANCE_RECONCILIATION.csv"), encoding="utf-8"))}
scan = json.load(open(os.path.join(ROOT, "evidence/pass3/depositor_vitruveo_scan.json")))
oh = json.load(open(os.path.join(ROOT, "evidence/pass3/price/ohlcv_0xbe14641c6e776721ae8cff906612bdee81693e7e.json")))["data"]["attributes"]["ohlcv_list"]
px = {dt.datetime.fromtimestamp(t, dt.UTC).strftime("%Y-%m-%d"): c for t, o, h, l, c, v in oh}
def price(day):
    d = dt.date.fromisoformat(day)
    for i in range(10):
        k = (d - dt.timedelta(days=i)).isoformat()
        if k in px: return px[k], k
    return None, None
YMS = "0x965e0f3bd11548db93ac5e8d2cc41d5c84038f22"; DEMO = "0x43b645ce2091e3d8780a6d3f487b197ca94782d9"; LEG = "0x221a92356d95668e63377d42fecef60ec26a23b2"
mig = {"0xa857dfb740396db406d91aea65256da4d21721e4": "0xae9d6ae0527e8e088af6678ed41ad39da9919f74", "0xb1849912a0e8ef50a4e3db44490bfa4736fe1762": "0x3feaf3dd567c2a202f8a5957bcb1401db9eb78b6"}
agg = collections.defaultdict(lambda: collections.Counter()); dates = collections.defaultdict(list)
for a, v in scan.items():
    acct = mig.get(a, a)
    for i in v["incoming"]:
        f = i["from"].lower(); day = i["ts"][:10]
        cat = "yms" if f == YMS else "demo" if f == DEMO else "legacy" if f == LEG else "ecosystem_other"
        agg[acct][cat] += i["vtru"]
        if cat in ("yms", "demo", "legacy"):
            p, _ = price(day); agg[acct][cat + "_usd_nominal"] += i["vtru"] * (p or 0); dates[acct].append(f"{cat}:{day}:{i['vtru']:g}@{p:.6f}" if p else f"{cat}:{day}:{i['vtru']:g}@n/a")
rows = []
for acct, r in rec.items():
    g = agg[acct]
    rows.append({"uid": r["uid"], "account": acct, "migrated_from": r["migrated_from"],
                 "usdt_deposited": round(float(r["deposits_usdt"]), 6), "usdt_paid_by_vault_net": round(float(r["claims_paid_net_usdt"]), 6),
                 "usdt_off_contract_from_yieldable_wallets": r["off_contract_usdt_from_allocation_wallets"],
                 "recorded_balance_usdt": round(float(r["recorded_balance_usdt"]), 6), "accrued_unclaimed_usdt": round(float(r["accrued_unclaimed_usdt"]), 6),
                 "total_recorded_claim_usdt": round(float(r["total_recorded_claim_usdt"]), 6),
                 "net_cash_position_usdt": round(float(r["claims_paid_net_usdt"]) + float(r["off_contract_usdt_from_allocation_wallets"]) - float(r["deposits_usdt"]), 6),
                 "vtru_from_yieldable_multisig_disbursement": g["yms"], "vtru_from_demotest_multisig": g["demo"],
                 "vtru_from_ecosystem_distributor_0x221a_(legacy_validator_payout)": g["legacy"],
                 "vtru_other_ecosystem_income_(staking/revshare/prizes/peers)": round(g["ecosystem_other"], 6),
                 "vtru_yieldable_linked_total": g["yms"] + g["demo"],
                 "usd_nominal_of_yieldable_linked_vtru_at_receipt": round(g["yms_usd_nominal"] + g["demo_usd_nominal"], 2),
                 "yieldable_linked_nominal_as_pct_of_recorded_claim": round((g["yms_usd_nominal"] + g["demo_usd_nominal"]) / float(r["total_recorded_claim_usdt"]) * 100, 3) if float(r["total_recorded_claim_usdt"]) else "",
                 "receipt_detail(cat:date:vtru@usd)": "; ".join(dates[acct]),
                 "documented_settlement_acceptance": "none found (no on-chain acceptance mechanism; vault ledger unchanged; no public statement)",
                 "vault_ledger_reduced_by_any_settlement": "no"})
rows.sort(key=lambda r: int(r["uid"]))
with open(os.path.join(ROOT, "CUSTOMER_SETTLEMENT_MATRIX.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
S = lambda k: sum(float(r[k] or 0) for r in rows)
yl = [r for r in rows if r["vtru_yieldable_linked_total"] > 0]
print("customers", len(rows), "with Yieldable-linked VTRU", len(yl), "VTRU", S("vtru_yieldable_linked_total"), "nominal USD", round(S("usd_nominal_of_yieldable_linked_vtru_at_receipt"), 2))
print("legacy-distributor VTRU to customers", S("vtru_from_ecosystem_distributor_0x221a_(legacy_validator_payout)"), "customers", sum(1 for r in rows if r["vtru_from_ecosystem_distributor_0x221a_(legacy_validator_payout)"] > 0))
print("recorded claims of VTRU recipients", round(sum(float(r["total_recorded_claim_usdt"]) for r in yl), 2))
for r in sorted(yl, key=lambda r: -r["vtru_yieldable_linked_total"])[:20]:
    print(r["uid"], r["vtru_yieldable_linked_total"], r["usd_nominal_of_yieldable_linked_vtru_at_receipt"], r["total_recorded_claim_usdt"], r["yieldable_linked_nominal_as_pct_of_recorded_claim"])
