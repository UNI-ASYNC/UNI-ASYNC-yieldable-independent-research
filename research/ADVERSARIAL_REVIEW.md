# Second-Pass Adversarial Review — Evidence Challenge Results

> Public research edition. Read [third-pass corrections](FINAL_EVIDENCE_LIMITATIONS.md) and [publication notes](PUBLICATION_NOTES.md) for superseding findings and limitations. Supporting files are being imported; this release is not yet complete.

**Date:** 2026-12-12. **Baseline:** the first-pass reports are frozen read-only in `archive/v1_2026-12-12_first_pass/`, with SHA-256 of every report (`SHA256SUMS.txt`) and of all 176 original evidence files (`EVIDENCE_SHA256_AT_FREEZE.txt`). Original evidence was not modified; new evidence is under `evidence/pass2/`.

**Constraints.** Read-only throughout. No transaction signed or broadcast, no wallet connected, nothing published, no paid API used. Vitruveo data came from the public Blockscout instance `explorer.vitruveo.ai` and `rpc.vitruveo.ai`.

## Results by challenge item

| # | Challenge | Result | Where |
|---|---|---|---|
| 1 | Dated ownership/admin/upgrade history; active vs hard-coded admin | **Complete by construction:** 51 events. Only two addresses ever held admin roles. The active one's 145 BSC transactions are all traced, and the hard-coded one never sent a BSC transaction. No ownership transfer, revocation or new grantee ever | CONTRACT_CONTROL_HISTORY.md / .csv |
| 2 | Do admin/deployer/Vitruveo-treasury addresses appear in Vitruveo, Sabong, Pretrend etc.? | Active admin `0x2B4f…` and `vitruveo-treasury` wallets: **no** Vitruveo activity, no role in any product contract. **Dormant admin `0xE1B8…` is active on Vitruveo** (DemoTest multisig). **Two Treasury Safe signers co-sign a Vitruveo multisig titled "Yieldable Multi-Sig"**. Funding and co-signature links are mapped; no identities assumed | ADDRESS_RELATIONSHIPS.md |
| 3 | Trace the external USDT | Corrected total **136,394.93 USDT to 111 recipients**; the earlier ~125,700 predated the Development trace. Bridges (9,572.94), DEX swap legs (9,159.01) and depositors (770.02) are separated. At the second hop, **78 of 88 traced EOA recipients forwarded exactly their receipt to one collection wallet** `0xe647…` (EOA, nonce 44,107, ~676k USDT), and one more did so via an intermediate address. In total that is about 70% of all external value (96,081 pro rata, up to 96,776 USDT) | EXTERNAL_RECIPIENT_TRACE.md / .csv |
| 4 | Original announcement; VTRU / validator statements; was consideration transferred? | Announcement text identical on 2026-08-09 and 2026-12-12 ("is set to acquire"). **7,000,000 VTRU** moved on 2026-10-21 from a Vitruveo "Treasury" multisig to the new "Yieldable Multi-Sig" (Supported inference: consideration). **No evidence of validator-node transfer** | ACQUISITION_EVIDENCE_REPORT.md |
| 5 | Reconcile customer balances | All 608 ledger entries and every current accrual **replayed from code with zero deviation**: no administrative balance adjustments. 2 migrations (ownership only). Off-contract: 770.02 USDT to 2 customers; 701,455 VTRU to 18 customers | CUSTOMER_BALANCE_RECONCILIATION.md / .csv |
| 6 | The 1.16 USDT difference | **Explained to the wei:** eight direct USDT transfers into the vault (6 × 0.01 from `0x220e…`, then 1.10 and 0.001 from depositor uid 6), totalling 1.161 USDT. They bypassed `deposit()` and so were absent from the rounded aggregates. The exact ledger closes at 582,210,221,821,502,404 wei = on-chain `balanceOf`, with **0 wei difference** at all checkpoints | VAULT_EXACT_RECONCILIATION_LEDGER.csv; FINANCIAL_RECONCILIATION.md §1 |
| 7 | Exact vs normalised matches; the third unverified implementation | 7 byte-exact; 8 executable-identical with differing metadata; 3 reconstructed (metadata not reproducible). **v12 `0xf877…` resolved:** v11 source with a flat 0.25%/day rate, live about 90 minutes on 2026-02-06 and rolled back. All 16 implementations authenticated | SOURCE_BYTECODE_VERIFICATION.md §3, §7 |
| 8 | Reclassify defects | All "accidental" labels replaced by **[X] defect of undetermined intent** | SECURITY_FINDINGS.md; INDEPENDENT_FINAL_REVIEW.md §9 |
| 9 | Did advertised safeguards ever exist? | **Never:** multisig/timelock contract governance, effective circuit breaker, $10k/$25k caps, on-chain principal exit. **Partially:** $200 minimum (from 2025-11-01). **Only for the 18% bucket:** multisig treasury | WHITEPAPER_COMPLIANCE.md §6 |
| 10 | Standalone acquisition report | Written | ACQUISITION_EVIDENCE_REPORT.md |

## Corrections to the first pass

| First-pass statement | Correction | Basis |
|---|---|---|
| Splitter: support → 12% and `data` added together at 2025-08-19 20:55:50 | Support changed at 20:55:50 (block 58,185,048); **`data` was added at 21:00:10** (block 58,185,395, tx `0x0cd34daf…`). Four Splitter configuration changes, not three | Decoded admin transactions |
| Third unverified implementation "unverifiable" | **Reconstructed**: flat 2894 (0.25%/day), an earlier, withdrawn rate cut | Recompilation |
| ~125,700 USDT to 94 external addresses | **136,394.93 USDT to 111** (includes the Development trace) | Ledger |
| "Unidentified residual 0.06 USDT" | Identified: six 0.01 transfers from `0x220e…` and 0.001 from uid 6 | Archive balance bisection |
| "Vitruveo allocation undisclosed" | **Qualified:** omitted from the whitepaper, but a July 2025 third-party post is *reported* to have announced the 25% Vitruveo share. Not retrievable (HTTP 402), so classified unverified | Web search |
| Defects marked "[A] accidental" | **[X] undetermined intent** | Challenge item 8 |
| "65% of deposits to single-key EOAs" / "63%" | **65% from 2025-08-19; 40% during the first 44 deposits** (the Vitruveo share then went to a Safe) | Splitter configuration history |
| Rounded "Byte-for-byte apart from metadata and immutables" for all verified versions | Split: 7 are byte-exact including metadata once the deterministic immutable is inserted; 8 need metadata normalisation | `scripts/exactness.py` |

## New findings (not in the first pass)
1. **Vitruveo "Yieldable Multi-Sig"** `0x75c4…`: 3-of-4, with two Yieldable Treasury signers among the four. Funded with 6,999,990 VTRU on 2026-10-21 from a 3-of-3 Vitruveo "Treasury" multisig via two hops. 2.5M released on 2026-11-04, of which 701,450 VTRU reached 17 depositors in mostly flat amounts.
2. **The dormant admin key is live on Vitruveo.** A recorded transaction chain runs from the Development wallet (BSC) to `0xABBA…`, a co-signer with that key.
3. **The interest ledger is exactly the code's output**, so customer balances are free of manual edits.
4. **External money flows:** about 70% ends at a single custodial-style collection wallet; 7% left via bridges; 12% went to unidentified contracts. Recipients behave like exchange deposit addresses, which is where public tracing stops.
5. **The Data allocation wallet** holds 2,178.48 bridged VTRU on BSC and 10,044.82 VTRU on Vitruveo, and participates in Vitruveo validator revenue sharing.

## Remaining evidence gaps
- Identities behind all keys, including the Vitruveo multisig signers, `0xb15d…`, `0x965e…` and the collection wallet `0xe647…`. Public data cannot resolve these, and this review does not attribute them.
- Exchange-side records beyond `0xe647…`; flows beyond cross-chain bridges (Mayan, Symbiosis, MetaBridge, Bridgers).
- The July 2025 X post (blocked) and any non-public announcements (Discord/Telegram).
- Any written acquisition agreement, its parties and consideration terms; VTRU valuation.
- The Data wallet's 877 BSC transactions (still not itemised; free endpoints rate-limit heavily). This includes the origin of its 2,178 bridged VTRU.
- Grants of roles to addresses unknown to this review are excluded by construction (§1). That conclusion rests on the completeness of the nonce-bisection trace of `0x2B4f…` (145 of 145 transactions found).
