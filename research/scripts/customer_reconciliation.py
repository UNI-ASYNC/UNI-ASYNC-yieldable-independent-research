"""Per-customer reconciliation: replay every ledger entry, recompute interest from the rate code in force, and attach
claims paid, migrations, off-contract USDT payments and VTRU receipts. No network."""
import csv, json, os, datetime as dt, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "evidence/chain/vault_user_reports_latest.json")))
UP = json.load(open(os.path.join(ROOT, "evidence/chain/history2.json")))["upgrades"]
def ts(s): return dt.datetime.fromisoformat(s).timestamp()
vault_up = sorted([(ts(u["date"]), u["new_impl"].lower()) for u in UP if u["contract"].lower().startswith("0x0d252f")])
V9 = ts("2025-10-29T04:03:49+00:00"); V15 = ts("2026-03-02T20:29:10+00:00"); V16 = ts("2026-03-26T18:06:00+00:00")
def rate(balance_wei, t):
    b = balance_wei // 10**18
    if t >= V16: return 579
    tiers = ([(50000, 5787), (100000, 5208), (250000, 4630), (500000, 4051), (750000, 3472)], 2894) if t >= V9 else \
            ([(50000, 5787), (250000, 5208), (500000, 4630), (750000, 4051), (1000000, 3472)], 2894)
    r = next((x for lim, x in tiers[0] if b <= lim), tiers[1])
    if V15 <= t < V16:  # v15 constants read from bytecode (0x6950...): halved and rounded up where odd
        return {5787: 2894, 5208: 2604, 4630: 2315, 4051: 2026, 3472: 1736, 2894: 1447}[r]
    return r
def interest(balance, t0, t1):
    if t1 <= t0 or balance == 0: return 0
    i = balance * rate(balance, t1) * (t1 - t0) // 10**11
    return min(i, balance)
# claims paid (net) from exact ledger
paid = collections.Counter()
for r in csv.DictReader(open(os.path.join(ROOT, "VAULT_EXACT_RECONCILIATION_LEDGER.csv"), encoding="utf-8")):
    if r["category"] == "claim payout (net)": paid[r["to"].lower()] += int(r["amount_wei"])
mig = {28: ("0xa857dfb740396db406d91aea65256da4d21721e4", "0x7a58961f294f3e80f4cbd43527c033d086ff29a25dfe83af3b87dd4b819d7431"),
       29: ("0xb1849912a0e8ef50a4e3db44490bfa4736fe1762", "0x94581c6b69838baecc9a703bb725ee4731478ae742fdfc9d88e8aac1bcceb216")}
off = collections.Counter()
for r in csv.DictReader(open(os.path.join(ROOT, "FINANCIAL_TRANSACTION_LEDGER.csv"), encoding="utf-8")):
    if r["category"].startswith("Outflow to external"): off[r["to"]] += float(r["amount_usdt"])
vtru = collections.Counter()
for r in json.load(open(os.path.join(ROOT, "evidence/pass2/vtru_distribution_965e.json")))["recipients"]: vtru[r["recipient"]] += r["vtru"]
vtru["0xb9ba69d20a2ef17d397987c6b06706d7617f63b7"] += 5.0  # from DemoTest multisig 0x43B6 (2026-01-16)
rows = []; anomalies = []
for u in D["users"]:
    acct = u["account"].lower(); addrs = [acct] + ([mig[u["uid"]][0]] if u["uid"] in mig else [])
    prev = None; dep = clm = credited = 0; mism = 0; max_abs = 0
    for p in u["positions"]:
        t, idx, bal, tot_c, d, c, lit = p
        if prev is None:
            exp_bal = d
        else:
            acc = interest(prev[2], prev[6], t)
            exp_bal = prev[2] + d + acc if d > 0 else prev[2] - c
            if d > 0: credited += bal - prev[2] - d
            if c > 0 and c != acc:  # claim must equal accrued interest at claim time
                mism += 1; max_abs = max(max_abs, abs(c - acc)); anomalies.append((u["uid"], idx, "claim != recomputed accrual", c, acc))
        if bal != exp_bal:
            mism += 1; max_abs = max(max_abs, abs(bal - exp_bal)); anomalies.append((u["uid"], idx, "balance != replay", bal, exp_bal))
        dep += d; clm += c; prev = p
    last = u["positions"][-1]
    acc_now = interest(last[2], last[6], D["timestamp"])
    paid_net = sum(paid[a] for a in addrs)
    rows.append({"uid": u["uid"], "account": acct, "migrated_from": mig.get(u["uid"], ("", ""))[0], "migration_tx": mig.get(u["uid"], ("", ""))[1],
                 "entries": len(u["positions"]), "deposits_usdt": dep / 1e18, "interest_credited_on_compounding_usdt": credited / 1e18,
                 "claims_gross_usdt": clm / 1e18, "claims_paid_net_usdt": paid_net / 1e18, "stability_fees_usdt": (clm - paid_net) / 1e18,
                 "recorded_balance_usdt": last[2] / 1e18, "accrued_unclaimed_usdt": u["interest_now"] / 1e18,
                 "accrued_recomputed_usdt": acc_now / 1e18, "total_recorded_claim_usdt": (last[2] + u["interest_now"]) / 1e18,
                 "net_cash_position_usdt": (paid_net - dep) / 1e18,
                 "balance_identity_check": "OK" if abs(last[2] - (dep + credited - clm)) == 0 else "MISMATCH",
                 "replay_mismatches": mism, "max_abs_mismatch_wei": max_abs,
                 "off_contract_usdt_from_allocation_wallets": round(sum(off.get(a, 0) for a in addrs), 6),
                 "vtru_received_on_vitruveo": sum(vtru.get(a, 0) for a in addrs)})
H = list(rows[0].keys())
with open(os.path.join(ROOT, "CUSTOMER_BALANCE_RECONCILIATION.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=H); w.writeheader(); w.writerows(rows)
S = lambda k: sum(r[k] for r in rows)
print("users", len(rows), "deposits", round(S("deposits_usdt"), 6), "credited", round(S("interest_credited_on_compounding_usdt"), 6), "claims gross", round(S("claims_gross_usdt"), 6),
      "paid net", round(S("claims_paid_net_usdt"), 6), "fees", round(S("stability_fees_usdt"), 6))
print("recorded balance", round(S("recorded_balance_usdt"), 6), "accrued", round(S("accrued_unclaimed_usdt"), 6), "recomputed accrued", round(S("accrued_recomputed_usdt"), 6))
print("identity mismatches", sum(1 for r in rows if r["balance_identity_check"] != "OK"), "users with replay mismatches", sum(1 for r in rows if r["replay_mismatches"]))
print("anomalies (first 15):", anomalies[:15], "total", len(anomalies))
print("off-contract USDT to users", round(S("off_contract_usdt_from_allocation_wallets"), 2), "VTRU to users", S("vtru_received_on_vitruveo"))
json.dump(anomalies, open(os.path.join(ROOT, "evidence/pass2/customer_replay_anomalies.json"), "w"), indent=1, default=str)
