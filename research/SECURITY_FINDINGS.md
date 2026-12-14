# Security and Design Review

> Public research edition. Earlier figures are superseded where specified in [third-pass corrections](FINAL_EVIDENCE_LIMITATIONS.md) and [publication notes](PUBLICATION_NOTES.md). Supporting evidence import is incomplete.

**Scope:**
- Vault implementations v1–v16. v16 is current; it is reconstructed from the verified v14 source with an authenticated rate patch.
- `YieldableSplitter`, `YieldableYES` and the Treasury Safe configuration.

**Method:**
- Source review.
- Instruction-level bytecode diffs.
- Local recompilation.
- Read-only `eth_call` simulations against live state. No transaction was signed or broadcast.

Each finding is classified per the brief and marked **[X]** software defect of undetermined intent (no evidence establishes whether it was accidental or deliberate), **[D]** documented functionality, or **[U]** undocumented functionality. Severity reflects impact on users' funds.

## Critical

### S-01 Vault cannot pay any withdrawal: insolvency in fact. Reproducible technical finding. [Design outcome]
- `eth_call claim()` from five user accounts (smallest accrued 2.04 USDT, largest 11,891.60 USDT) at block ≈138.97M reverts with **"Insufficient payout funds"**.
- The vault holds **0.582210 USDT**. Recorded user balances total **221,992.74 USDT** plus **30,145.20 USDT** accrued interest (sum of `userReport()` for all 71 users).
- The last successful claim was on 2026-08-07.
- Reproduce: `scripts/` plus the calls in `evidence/chain/vault_admin_simulation.json`. Any public RPC returns the same revert.

### S-02 83% of every deposit leaves the vault immediately, but users are credited 100% and accrue on 100%. Verified fact. [D: percentages; U: solvency implication]
- `_processPayment` approves the Splitter for the full amount. `distributePayment` then moves 83% to eight wallets (plus 5–10% to a referrer on referred first deposits).
- `_recordTransaction` credits the full deposit to the user's interest-bearing balance.
- At the advertised 0.50%/day, the 17% retained covers 34 days of accrual on that deposit (17 / 0.5). After that, payments depend on new deposits or on money returned from the eight wallets.
- The design therefore needs continuous inflows or external top-ups. That contradicts the whitepaper's "not reliant on constant inflows".
- Whether that was intended cannot be determined from code (intent undetermined).

### S-03 Single-EOA control of upgrade and administration; no timelock. Verified fact. [U: whitepaper promises multisig + timelock]
- `UPGRADER_ROLE` and `DEFAULT_ADMIN_ROLE` on Vault, Splitter and YES are held by EOA `0x2B4f…A347` alone. A second `DEFAULT_ADMIN_ROLE` is held by hard-coded EOA `0xE1B8…1555`, which has never transacted.
- That one key can:
  - replace vault logic, and with it take all USDT the vault holds;
  - repoint the Splitter;
  - re-route or resize every distribution;
  - reassign user positions;
  - alter time accounting.
- 15 upgrades were executed with no delay, including two that cut interest rates (see S-05).

## High

### S-04 Splitter admin can redirect deposits and drain vault reserves via `updateDistribution`. Reproducible technical finding (source). [U]
- `updateDistribution(label, recipient, bps)` has no bounds. It does not check `recipient != 0`, `bps < 10000`, or that the sum stays ≤ 10000.
- `distributePayment` uses `transferFrom(msg.sender=vault, …)` against the vault's approval.
- The vault approves only `amount` per deposit (`USDT.approve(Splitter, amount)`), so a single deposit's payouts are capped by that allowance. The distribution percentages can still be raised to 100% of each deposit, leaving nothing for the rewards pool.
- `setReferralBasisPoints` allows up to 100%.

### S-05 Interest-rate cuts deployed through unverified code without notice. Reproducible technical finding. [U]
- v15 (2026-03-02, tx `0xa3c1e208…f5cb`) halved all rate tiers.
- v16 (2026-03-26, tx `0x08d571d4…de40`) set a flat 0.05%/day.
- Neither source was published. This review reconstructed both and matched the deployed bytecode (SOURCE_BYTECODE_VERIFICATION.md).
- Archived marketing pages still advertised 0.50%/day on 2026-04-22.

### S-06 `adminWithdraw` existed for ≈12h52m. Verified fact (code). [U]
- Implementation v2 (2025-08-20 06:44 → 19:37 UTC) contained `adminWithdraw(account, amount)`, letting the admin transfer any amount of vault USDT to any address.
- It was removed in v3.
- Whether it was called: see FINANCIAL_RECONCILIATION.md §6, which reconciles the vault balance across the window. At any time, the upgrade power in S-03 can recreate the same capability.

### S-07 Admin can reassign any user's position (`migrate`). Reproducible technical finding. [U]
- Added in v14 (2026-02-26).
- `eth_call migrate(user2, freshAddress)` from the admin succeeds.
- Used twice, about 30 minutes after deployment:

  | Tx | Record moved |
  |---|---|
  | `0x7a58961f294f3e80f4cbd43527c033d086ff29a25dfe83af3b87dd4b819d7431` | uid 28: `0xa857…21e4` → `0xae9d…9f74` |
  | `0x94581c6b69838baecc9a703bb725ee4731478ae742fdfc9d88e8aac1bcceb216` | uid 29: `0xb184…1762` → `0x3fea…78b6` |

- The function emits no event. A benign purpose, such as recovering a compromised wallet at the user's request, is plausible but unverified.

### S-08 `setTimeMultiplier` lets the admin rewrite accrual. Reproducible technical finding (source). [U]
- The multiplier (1–86,400) scales `block.timestamp` both in stored timestamps and in accrual.
- Raising it makes `accelerated now − lastInterestTimestamp` jump. Accrued interest balloons until capped at 100% of balance.
- Lowering it makes current accelerated time fall below the stored timestamps, so accrual returns 0 until real time catches up.
- It is a testing feature left in production. `config.timeMultiplier` = 1 at the cut-off; its history is in FINANCIAL_RECONCILIATION.md §6.

### S-09 Principal is not withdrawable on-chain. Verified fact. [D in FAQ/disclaimer]
- There is no function returning Investment Balance.
- "Full Exit" requires off-chain manual approval and a 50% fee.
- Users depend entirely on operator discretion to recover principal.

## Medium

### S-10 `pause()` protects nothing. Verified fact. [X]
`deposit`, `depositReferred` and `claim` lack `whenNotPaused`. Advertised "circuit breakers" are therefore non-functional.

### S-11 Claims reduce the interest-bearing balance. Verified fact. [D in FAQ]
- `newBalance = lastTx.balance − amount` on claim.
- Combined with S-09, every "interest" withdrawal is economically a return of principal at the stability-fee discount.
- No user received more than they deposited (Verified fact: for all 71 users, Σclaims ≤ Σdeposits).

### S-12 Retroactive fee and rate changes. Verified fact. [U]
- v9 (2025-10-29) added a 40% week-1 fee and re-banded the rate tiers.
- v15 and v16 cut rates.
- All applied instantly to existing balances.

### S-13 Fees retained in the general pool, not a reserve. Verified fact. [U vs whitepaper]
- `claim()` adds the gross amount to `stats.claimTotal` and pays the net amount.
- The fee simply stays in the vault. There is no separate Stability Reserve accounting.

### S-14 Deposit-limit inconsistencies. Verified fact. [X]
- No $10,000 cap.
- v10's minimum formula returned 0 for balances under $25k (fixed 8 minutes later in v11).
- The admin set the minimum to 20, then 50, then 100 USDT between 2025-08-09 and 2025-11-01, below the advertised 200. One `setMinimumDeposit` call was mis-scaled (2×10¹⁹ USDT), which shows the function multiplies its input by 10¹⁸ again.
- `config.timeMultiplier` stayed at 1 throughout (dense sampling).

### S-15 Treasury Safe governance lapse. Verified fact.
- On 2025-10-19, between 18:16 and 18:52 UTC, a sequence of `removeOwner(…, _threshold=1)` calls left the Treasury Safe at **threshold 1** for about 36 minutes before `changeThreshold(3)`.
- The original Vitruveo Safe was 1-of-1 and then 1-of-7. While still at threshold 1 it moved all its 5,115.92 USDT to an EOA (2025-08-21).

### S-16 Splitter `toggleDistribution` accounting bug. Reproducible technical finding (source). [X]
- The re-activation branch `else if (!active && dist.active)` duplicates the deactivation condition.
- `totalActiveBasisPoints` is never restored on re-activation.
- The variable is informational only and is not used in payout maths, so the impact is low.

### S-17 Unbounded loops. [X]
- `leaderboard()` runs a bubble sort over all referrers.
- `migrate` loops over referral arrays.
- `getClaimFeePercentage` walks the whole ledger backwards.
- Gas grows with usage but is not exploitable at the current scale (71 users).

## Low and informational
- **S-18:** YES NFT has no supply cap. `DEFAULT_ADMIN_ROLE` (the same EOA) can mint arbitrarily. The NFT carries no financial rights in code. [U]
- **S-19:** The fee-tier comment says "23%" for a 30% fee (cosmetic). [X]
- **S-20:** USDT `transfer`/`transferFrom` return values are unchecked. Safe for BSC-USD, which reverts on failure. [X]
- **S-21:** Address-poisoning spam targets project wallets: fake "BUSDT" and "U5DT" tokens and look-alike addresses. Any reconciliation must filter to BSC-USD `0x55d3…7955`. [External]

## Positive findings
- The vault, Splitter and YES were deployed from source that is largely published and reproducible: 13 of 16 vault versions are verified, and the 2 unverified economic versions were reconstructed exactly.
- Splitter payouts are deterministic and auditable. Every one of 424 deposits followed the configured split to the wei.
- No hidden fee was found. All value leaving the vault on deposit goes to the eight disclosed buckets or a referrer.
- No user was paid more than recorded. Claim payouts match `gross − fee` exactly.
- The settlement asset is BSC-USD. There is no oracle, no external DEX call and no arbitrary external call in the vault.
- `adminWithdraw` was removed after one day and remained commented out in all later verified versions.
