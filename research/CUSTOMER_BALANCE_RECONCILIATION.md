# Customer Balance Reconciliation

> Public research edition. Earlier figures are superseded where specified in [third-pass corrections](FINAL_EVIDENCE_LIMITATIONS.md) and [publication notes](PUBLICATION_NOTES.md). Supporting evidence import is incomplete.

**Data.** `CUSTOMER_BALANCE_RECONCILIATION.csv` has one row per vault account (71). **Method:** `scripts/customer_reconciliation.py`, with no network calls, working from:

- the vault's own ledger (`userReport()` for every user at block 138,971,702);
- the exact wei transaction ledger (`VAULT_EXACT_RECONCILIATION_LEDGER.csv`);
- the decoded admin history (`CONTRACT_CONTROL_HISTORY.csv`);
- the allocation-wallet traces;
- Vitruveo-chain distributions.

## 1. Replay test: were balances ever adjusted outside the code? (Reproducible technical finding)
Every one of the 608 ledger entries was replayed from first principles:

- **Deposit:** new balance = previous balance + deposit + interest accrued since the previous entry.
- **Claim:** new balance = previous balance − claim. The claim must equal the interest accrued at that moment.
- **Interest** = `balance × rate × seconds / 10¹¹`, capped at the balance. The rate comes from the implementation in force at that timestamp:

  | Versions | Period | Rates |
  |---|---|---|
  | v1–v8 | to 2025-10-29 | original tiers |
  | v9–v14 | to 2026-03-02 | re-banded tiers |
  | v15 | to 2026-03-26 | rates halved: 2894 / 2604 / 2315 / 2026 / 1736 / 1447 |
  | v16 | from 2026-03-26 | flat 579 |

  The v12 flat rate of 2894 was live for about 90 minutes and no entries fall in that window.

**Result: 0 deviations out of 608 entries, and every user's current accrued interest recomputed to the wei** (30,145.199822 USDT).
- `config.timeMultiplier` stayed at 1 throughout.
- In all 16 implementations, the ledger (`transactions[...]`) is written only by the internal functions `_recordTransaction` and `_handleUserCreation`, which are reachable only from `deposit`, `depositReferred` and `claim`. `migrate` remaps account ownership without touching ledger entries. The other references to the ledger (`getInterestInfo`, `getClaimFeePercentage`, `userReport`) are read-only.
- Therefore **no administrative adjustment of any customer balance occurred** (Verified fact). The two `migrate` calls (uid 28, uid 29; 2026-02-26) changed which address owns a position, not its amounts.

*An earlier replay draft showed 19 apparent deviations during v15. They came from modelling v15 as integer-halved rates (5787 → 2893); the deployed bytecode uses 2894. Once the replay used the exact bytecode constants, the deviations disappeared.*

## 2. Aggregate reconciliation (Verified fact)

| Component | USDT |
|---|---:|
| Deposits | 157,589.887740 |
| + Interest credited into balances at compounding (each deposit rolls accrued interest in) | 101,567.336357 |
| − Claims booked (gross) | 37,164.485442 |
| **= Recorded investment balances** | **221,992.738655** (identity holds exactly for all 71 users) |
| + Accrued unclaimed interest | 30,145.199822 |
| **= Total recorded customer claims** | **252,137.938477** |
| Claims actually paid in USDT (net) | 36,718.859706 |
| Stability fees retained in vault | 445.625736 |
| Net cash position of customers (paid − deposited) | −120,871.03 |

- No customer has received back as much as they deposited: paid ≥ deposits for 0 of 71.
- 20 customers never made a claim.
- The largest account (uid 15) deposited 43,753.90, was paid 5,935.10, and records 97,441.79 including interest.

## 3. Off-contract settlements (Verified fact: transfers; purpose: Insufficient evidence)

| Customer | Off-contract USDT (BSC) | Source | VTRU received (Vitruveo) |
|---|---:|---|---:|
| uid 2 | 325.02 | `vitruveo-treasury` v2 `0x1900…` (2 txs, 2025-11-18 / 11-22) | 50,000 |
| uid 42 | 445.00 | `0x1900…` 245 (3 txs, 2025-10) + Support wallet 200 | — |
| uid 5 | — | — | 5 (from the "DemoTest" multisig of the dormant admin key) |
| 16 further customers | — | — | 701,450 in total across the 17 recipients from `0x965e…` |

- Total off-contract USDT to customers: **770.02**. Total VTRU to customers: **701,455** (18 accounts).
- The VTRU amounts are mostly flat (50,000 or 10,000 per account) and **do not track recorded balances**. They therefore cannot be treated as balance settlements without evidence of the terms.
- No public statement describes these payments. Recorded on-chain balances were **not** reduced by any of them, because the vault ledger is unchanged.

## 4. Conclusions
1. **Verified fact.** Recorded customer balances are exactly what the deployed code computes from deposits, time and the rate changes. Nothing was edited administratively.
2. **Verified fact.** About 46% of recorded balances (101,567 of 221,993 USDT) is interest credited at compounding, mostly at rates of 0.25–0.50% a day.
3. **Verified fact.** Customers' net cash position is −120,871.03 USDT; recorded claims are 252,137.94 USDT; vault assets are 0.58 USDT.
4. **Insufficient evidence.** Whether the 770.02 USDT and 701,455 VTRU paid outside the contract were offered or accepted as settlement. The on-chain ledger does not reflect them.
