# Whitepaper Compliance Review

> Public research edition. Earlier figures are superseded where specified in [third-pass corrections](FINAL_EVIDENCE_LIMITATIONS.md) and [publication notes](PUBLICATION_NOTES.md). Supporting evidence import is incomplete.

**Published sources compared:**

| Document | Date | Location |
|---|---|---|
| (a) Whitepaper PDF "Yieldable Whitepaper_Official_Website TBC" | created 2025-08-31 (PDF metadata) | `evidence/repos/yieldable-api-clean/yieldable_sentiment/docs/` |
| (b) Pitch deck PDF | created 2025-08-31, modified 2025-09-03 | same folder |
| (c) yieldable.io/whitepaper, /faq, /disclaimer, homepage | Wayback snapshots 2026-04-22 | `evidence/web/wayback/` |

The live site is offline: `yieldable.io` returns NXDOMAIN and `yieldable.finance` shows Vercel "DEPLOYMENT_DISABLED" (both checked 2026-12-12).

**Deployed behaviour** comes from verified and reconstructed vault source (SOURCE_BYTECODE_VERIFICATION.md), the Splitter source and state, and decoded transactions.

**Status:** ✅ consistent · ⚠️ partially consistent or internally inconsistent documents · ❌ contradicted.

## 1. Allocation of deposits

| Whitepaper category (a)(c) | % | On-chain Splitter label → recipient | bps (since 2025-08-19) | Status |
|---|---:|---|---:|---|
| Treasury, Liquidity Buffers, Stability Reserve | 18 | `yieldable-treasury` → Safe `0x0Baf…DE0a4` | 1800 | ✅ |
| Short-Term Financing and Operational Float | 20 | **`vitruveo-treasury`** → EOA `0x1900…9093` | 2000 | ⚠️ Percentage matches. The on-chain label names a different organisation, and the whitepaper never mentions Vitruveo |
| RWA Income Streams and DeFi Venues | 20 | `investment` → EOA `0xC43f…02cC` | 2000 | ✅ by percentage. Whether any RWA/DeFi deployment occurred: see FINANCIAL_RECONCILIATION.md |
| Risk Coverage and Infrastructure Contingencies | 12 | `support` → EOA `0xE42F…4E24c` | 1200 | ✅ by percentage |
| Day-to-Day Platform Operations and Support | 5 | `operations` → EOA `0x903d…Cadce` | 500 | ✅ |
| Protocol and DApp Development | 5 | `development` → EOA `0xbacC…2a6E` | 500 | ✅ |
| Marketing, Documentation, Community Growth | 2 | `marketing` → EOA `0xDd0d…71f5` | 200 | ✅ |
| Data, Reporting, Analytics, Attestations | 1 | `data` → EOA `0xa722…FE5B` | 100 | ✅ |
| Rewards Pool Contract | 17 | retained in vault `0x0d25…cF14` | (remainder) | ✅ for unreferred deposits. ⚠️ A referred first deposit leaves only 12% (17% minus the 5% referral, or 7% while the referral rate was 10%) |

**Verified fact:** 423 deposit transactions were decoded, plus 1 located by timestamp. The split was:

| Period | Deposits | Split |
|---|---:|---|
| 2025-08-09 (first deposit) | 1 | 25% `vitruveo-treasury` (Safe `0x33Ad…`); "investment" share sent to the Support wallet `0xE42F…`; 8% support; no data share |
| 2025-08-09 to 2025-08-19 | 43 | 25% Vitruveo Safe, 20% investment `0xC43f…`, 8% support, 0% data |
| 2025-08-19 to 2026-04-03 (last deposit) | 379 | Exactly the whitepaper split |

The total sent to recipients was always 83%. The earliest whitepaper copy found (a) is dated 2025-08-31, after the change. Whether an earlier document promised a different split is unknown (Insufficient evidence).

## 2. Interest

| Claim | Source | Deployed behaviour | Status |
|---|---|---|---|
| "Target up to 0.50% daily"; tier bands 0.50/0.45/0.40/0.35/0.30/0.25% at $50k/$250k/$500k/$750k/$1M | (a)(c) | v1–v14: 0.50% ≤$50k, 0.45% ≤$250k (v1–v8) or ≤$100k (v9+), and so on | ⚠️ The band thresholds in code (v9+) differ from the documents: 0.40% applies from $100k |
| Same claims, still published on 2026-04-22 | (c) | **2026-03-02: all tiers halved (0.25% top tier). 2026-03-26: flat 0.05%/day for all balances** | ❌ Contradicted. The cuts were made by upgrading unverified code, with no on-chain notice or event |
| "$25,000 ceiling on accrued Interest; accrual pauses" | (a)(c) | Code caps accrued interest at the **balance**, not $25,000 | ❌ Not implemented as described |
| "Separation of Principal and Accruals" | (a)(c) | `claim()` deducts the claimed interest from the interest-bearing balance | ⚠️ The FAQ (c) discloses this ("Withdrawing Interest reduces Investment Balance by the same amount"). It contradicts the whitepaper's separation language |
| Interest accrues immediately, in real time | FAQ | Per-second accrual from the last ledger entry | ✅ |

## 3. Deposits and withdrawals

| Claim | Deployed behaviour | Status |
|---|---|---|
| Minimum $200 per deposit | Admin `setMinimumDeposit` history (archive state, dense sampling): 200 → 2×10¹⁹ (mis-scaled, 08:50) → **20** (08:59:06; first deposit of 20 USDT 12 s later, tx `0xb3208fb2…`) → 200 (09:03) → **50** (09:15, 2025-08-09) → **100** (2025-08-10) → **200 only from 2025-11-01** (block 66,608,395). From v10 (2026-01-07) the minimum is balance-scaled: 200 × ⌊balance/25,000⌋ USDT | ❌ Contradicted between 2025-08-09 and 2025-11-01 (the 2025-08-31 whitepaper stated $200 while the contract accepted 50–100). Scaling is undocumented |
| Maximum $10,000 per deposit | No maximum in any version | ❌ Not enforced |
| Withdraw interest any time, max $25,000 per transaction | No maximum. Partial withdrawals impossible (claim takes all accrued interest) | ⚠️ The all-or-nothing behaviour matches the FAQ; the cap is not enforced |
| Stability fee 40/30/20/10/0% by week since last withdrawal | v1–v8: 30/20/10/0. **v9 (2025-10-29) onward: 40/30/20/10/0.** First claim is always fee-free | ⚠️ The deck (b) shows 30/20/10/0; the whitepaper (a)(c) shows 40/30/20/10/0. The higher fee was applied retroactively to existing depositors by upgrade |
| Fees "fund the Stability Reserve" | Fees are simply not paid out and stay in the vault's general balance | ⚠️ No segregated reserve |
| "Full Exit" of Investment Balance: manual approval, 50% fee | No on-chain function lets a user withdraw principal. Exit depends entirely on off-chain discretion | ⚠️ Disclosed in FAQ and disclaimer, but **principal is never withdrawable on-chain** |
| "Deposits are completely fee-free" | Users are credited 100% of their deposit in the ledger, while 83% of the cash leaves the vault immediately | ⚠️ Literally true for ledger credit; economically, only 17% backs the balances |
| Referral: "5% … credited to the referrer's Balance (not as a cash drain)" (a)(c, whitepaper) vs "paid directly to your wallet in USDT" (FAQ) | Splitter transfers USDT to the referrer's wallet. Rate was 10% until changed to 5%. Total paid 72 USDT | ❌ Whitepaper contradicted; FAQ consistent |

## 4. Security and governance representations

| Claim | Deployed reality | Status |
|---|---|---|
| "Multisig + timelock for parameter changes" (a)(c) | Vault, Splitter and YES admin and upgrade rights are held by **one EOA** (`0x2B4f…A347`), plus a dormant hard-coded EOA admin. No timelock exists. 15 vault upgrades were executed directly by that EOA | ❌ Contradicted |
| "Multi-sig treasury" (homepage) | The 18% treasury is a Safe (3-of-5 → 3-of-3 → 3-of-5 → 3-of-3 → 3-of-4). The 20% `vitruveo-treasury` V2, 20% investment, 12% support and other buckets are single-key EOAs. The Treasury Safe briefly ran at threshold 1 on 2025-10-19 | ⚠️ True only for the 18% bucket |
| "Circuit breakers for emergencies" | `pause()` exists but neither `deposit()` nor `claim()` checks `whenNotPaused` | ❌ Ineffective |
| "Audit-ready contracts"; "Audit in progress… report will be published" (FAQ) | No audit report was found | Insufficient evidence of an audit |
| "Bug bounty program" | None found | Insufficient evidence |
| "Monthly statements, treasury snapshots, public change logs" | None found in archived pages. Upgrades emitted only standard `Upgraded` events; rate changes have no event | Insufficient evidence; no change log found |
| "Non-custodial" | Users keep their keys, but deposited funds are pooled and 83% is transferred to project-controlled wallets. Principal withdrawal requires off-chain approval | ❌ Economically custodial |
| "Real yield from RWA and DeFi; no emissions; not reliant on constant inflows" | The only inflows to the vault besides deposits were **10,000 USDT of top-ups from the Treasury Safe** (2026-02-27, 2026-03-24). The `investment` wallet's 149 transactions show **spot swaps** between USDT, BTCB, WBNB, USDC, ETH and XRP through a DEX aggregator (`0x709d…3dba`, `SwapExactTokenForToken`). They also show transfers to Support (20,830), Operations (7,321) and external addresses. No RWA protocol, lending venue or yield-bearing position was identified, and nothing was returned to the vault. See FINANCIAL_RECONCILIATION.md §5 | ❌ No evidence of RWA yield. Supported inference: claims were paid from the 17% deposit retention plus treasury top-ups |

## 5. Overall assessment

- **Consistent:** headline allocation percentages (since 2025-08-19); the existence of tiered rates and weekly-declining fees; real-time accrual.
- **Inconsistent or contradicted:** governance (single-EOA control, no timelock); interest (cut 50% and then 90% via unverified upgrades while still advertised at 0.50%); deposit and withdrawal caps; circuit breakers; referral mechanics in the whitepaper; the 20% "operational float" routed to a wallet labelled `vitruveo-treasury`.
- These are documented-versus-deployed discrepancies. Under the brief's standard, intent cannot be inferred from them. They are reported as facts with classifications.

## 6. Did the advertised safeguards ever exist in any implementation? (Second pass)

All 16 vault implementations were scanned (`evidence/pass2/safeguard_scan.json`): 13 verified sources and 3 reconstructed. Comments were excluded, and positive controls confirmed the patterns fire where the constructs exist. The Splitter and YES sources and the deployed role holders over time (CONTRACT_CONTROL_HISTORY.md) were also checked.

| Advertised safeguard | Present in any version? | Evidence |
|---|---|---|
| Multisig control of contract parameters/upgrades | **Never** | Admin and upgrader were always EOA `0x2B4f…` (plus dormant EOA `0xE1B8…`). No multisig or Safe ever held a role on any of the three contracts |
| Timelock on parameter changes | **Never** | No timelock code in any version, and no timelock contract ever held a role. All 16 upgrades and every parameter change took effect in the same transaction |
| Circuit breaker / pause protecting users | **Never effective** | `pause()`/`unpause()` exist in every version, but `whenNotPaused` is applied to no Yieldable function in any version. Pause was never triggered |
| $10,000 maximum per deposit | **Never** | No maximum-deposit check in any version |
| $25,000 maximum per withdrawal | **Never** | No claim cap in any version |
| $25,000 accrued-interest ceiling | **Never** | Interest is capped at 100% of balance in every version, never at $25,000 |
| $200 minimum deposit | **Partially** | Present as an admin-set parameter from v1, but set to 20/50/100 between 2025-08-09 and 2025-11-01. Enforced at 200 from 2025-11-01 (balance-scaled from v10) |
| Stability fee schedule | **Yes**, but changed | v1–v8: 30/20/10/0; v9 onward: 40/30/20/10/0 |
| Principal ("Full Exit") on-chain | **Never** | No principal-withdrawal function in any version. The only direct withdrawal function, `adminWithdraw`, existed for 12 h 52 m in v2, was admin-only, and was never used |
| Multisig treasury | **Yes, for the 18% bucket only** | Treasury Safe (threshold 3, except about 36 minutes at threshold 1 on 2025-10-19). From 2025-08-19, the other 65% of each deposit went to single-key EOAs. During the first 44 deposits it was 40%, because the 25% Vitruveo share then went to a Safe (threshold 1 until 2025-08-26) |
| Audit / bug bounty | No evidence in code or public record | — |

**Verified fact:** none of the advertised contract-level safeguards (multisig or timelock governance, effective circuit breakers, deposit, withdrawal or interest caps) existed in any historical implementation.
