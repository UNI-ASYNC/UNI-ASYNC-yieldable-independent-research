# Independent Final Review — Yieldable

> Public research edition. Read [third-pass corrections](FINAL_EVIDENCE_LIMITATIONS.md) and [publication notes](PUBLICATION_NOTES.md) for superseding findings and limitations. Supporting files are being imported; this release is not yet complete.

**Scope.** Yieldable's BNB Smart Chain contracts, related wallets, public repositories and published documentation, from the first deployment (2025-05-14 Treasury Safe; 2025-08-09 vault) to block 138,971,702 (2026-12-12 19:40 UTC).

**Method.** Read-only evidence-gathering, reproducible compilation and read-only simulation. No transaction was signed or broadcast, no wallet was connected, and no private communications are reproduced. Every claim below cites its classification; supporting hashes are in the linked reports.

## 1. What Yieldable actually is (Verified fact)

Yieldable is three upgradeable contracts deployed and administered by one externally owned account, `0x2B4f…A347`:

| Contract | Address | Role |
|---|---|---|
| Vault | `0x0d25…cF14` | Takes USDT deposits, keeps a per-user ledger, accrues interest per second, pays interest claims net of a weekly-declining "stability fee". Principal cannot be withdrawn on-chain |
| Splitter | `0x740e…5aa9` | On every deposit, moves 83% of the USDT to eight wallets labelled `yieldable-treasury`, `vitruveo-treasury`, `investment`, `support`, `operations`, `development`, `marketing` and `data`, plus 5% (initially 10%) to a referrer on first referred deposits |
| YES NFT | `0xbc4e…8e07` | Badge minted to qualifying depositors |

Only 17% of each deposit stays in the vault to pay interest that, until March 2026, accrued at up to 0.50% a day on 100% of the deposit.

The GitHub repositories named in the brief are **not** the product:

- `CryptoFNK/yieldable-api-clean` is a third-party Discord transaction monitor created on 2025-09-21.
- `CryptoFNK/yieldableapi` is empty.
- `yieldable/yieldable-tokens` is an unrelated 2021–22 ERC-20.

The `yieldablewebsite` submodule (`3e7de51f…`) has no published URL and cannot be recovered. The product front end and back end are not public, and both product domains are offline.

## 2. Does the source match the deployed product?

**Largely yes, and now completely accounted for.**

- 13 of the vault's 16 historical implementations, plus the Splitter and YES contracts, are verified on Sourcify. This review recompiled each one locally and reproduced the deployed runtime byte-for-byte, apart from the metadata tail and immutables.
- The two most recent vault implementations (2026-03-02, 2026-03-26) were **never published**. This review reconstructed both from the last verified source and matched them to the deployed bytecode exactly. Their only economic change is to the interest rate:
  - 2026-03-02: halved;
  - 2026-03-26: a flat 0.05% a day for every balance.
- The third unverified implementation (v12, live about 90 minutes on 2026-02-06, no user activity) was also reconstructed (second pass). It applied a flat 0.25% a day and was rolled back, an earlier, withdrawn rate cut. **All 16 implementations are now authenticated:** 5 vault implementations byte-exact, 8 executable-identical with differing metadata, 3 reconstructed.

**Reproducible technical finding.**

## 3. Does the financial behaviour match the published commitments?

| Commitment | Finding | Classification |
|---|---|---|
| 18/20/20/12/5/5/2/1% allocation + 17% rewards pool | Matches exactly from 2025-08-19. The first 44 deposits used 25% Vitruveo / 8% support / 0% data | Verified fact |
| "Short-Term Financing and Operational Float" 20% | Routed to a wallet the contract labels **`vitruveo-treasury`**; Vitruveo is not mentioned in the whitepaper | Verified fact |
| Up to 0.50%/day, tiered | True until 2026-03-02. Cut to 0.25% and then a flat 0.05% by unpublished upgrades; still advertised at 0.50% on 2026-04-22 | Verified fact / Reproducible technical finding |
| Multisig + timelock, circuit breakers | Single EOA admin and upgrader; no timelock; `pause()` gates nothing | Verified fact |
| $10k deposit cap, $25k withdrawal and interest caps | Not implemented | Verified fact |
| Referral credited to balance, "not a cash drain" | Paid in USDT to the referrer's wallet (FAQ agrees with code; whitepaper does not) | Verified fact |
| Yield from RWA/DeFi; not dependent on inflows | No inflow to the vault other than deposits and 10,000 USDT of Treasury top-ups. The `investment` wallet did spot swaps (USDT/BTCB/BNB/XRP) via a DEX aggregator and paid other buckets and external addresses. No RWA or yield position was found, and nothing went back to the vault. Claims were funded from deposit retention | Verified fact (flows); Supported inference (funding source) |
| No hidden fees | No undisclosed deduction found. Every deposit split exactly per configuration, every claim paid exactly gross − fee | Verified fact (positive) |

## 4. Money: where it came from and where it went (Verified fact)

- **Deposits:** 157,589.89 USDT, from 71 users in 424 transactions (2025-08-09 to 2026-04-03).
- **Sent out by the Splitter:** 130,799.61 USDT.

  | Bucket | USDT |
  |---|---:|
  | Vitruveo-labelled | 32,541.16 |
  | Investment | 31,513.98 |
  | Treasury Safe | 28,366.18 |
  | Support | 18,096.24 |
  | Operations | 7,879.49 |
  | Development | 7,879.49 |
  | Marketing | 3,151.80 |
  | Data | 1,371.26 |

  Referrals took a further 72.00 USDT.
- **Paid to users:** 36,718.86 USDT net, in 184 claims; 445.63 USDT of fees stayed in the vault. The last claim was on 2026-08-07.
- **Treasury Safe:** sent 17,630 USDT to the Vitruveo-labelled wallet and returned 10,000 USDT to the vault.
- **Vault lifetime reconciliation:** closes exactly to the wei (second-pass reconciliation).
  - Closing balance: 0.58 USDT.
  - Archive balances match the ledger at every checkpoint tested, including either side of the 13-hour window in which an `adminWithdraw` function existed. **No admin withdrawal occurred.**
- **The Vitruveo-labelled EOA `0x1900…`** received 50,171 USDT. It sent about half to other Yieldable buckets and the rest to external addresses, including two vault depositors (FINANCIAL_RECONCILIATION.md §5).
- **External recipients (second pass):** 136,394.93 USDT went from the allocation wallets to 111 addresses.
  - 9,572.94 went to cross-chain bridges and 9,159.01 to DEX pools (swap legs).
  - About 70% (96,081 USDT pro rata; up to 96,776) reached a single collection wallet `0xe647…` (EOA, nonce 44,107) through 79 deposit-style addresses that forwarded exactly what they received. That is consistent with an exchange's deposit system, and public tracing ends there.
  - About 12% went to unidentified contracts (EXTERNAL_RECIPIENT_TRACE.md).

## 5. Current position (Verified fact)

- Recorded user balances: 221,992.74 USDT, plus 30,145.20 USDT accrued.
- Vault assets: 0.58 USDT.
- **Every `claim()` call reverts with "Insufficient payout funds."** No on-chain path returns principal.
- At the cut-off, the remaining USDT in all nine disclosed wallets together is under 15 USDT.

## 6. Who controls it

- **Verified fact:**
  - One EOA (`0x2B4f…A347`) can upgrade and administer every Yieldable contract. A second hard-coded admin (`0xE1B8…1555`) has never acted.
  - The 18% treasury is a separate Safe, now 3-of-4, whose signer set changed four times. It briefly ran at threshold 1 on 2025-10-19.
  - Everything else sits in single-key EOAs.
- **Verified fact:** the admin EOA never transferred any token. It only deployed and administered.
- **Verified fact:** the developer-compensation wallet made no transfer to the admin EOA. It bridged its funds to other chains.
- **Insufficient evidence:** who holds any of these keys. This review attributes no wallet to any person.

## 7. Acquisition by Vertical Foundation

- **Verified fact:** announced as an intention on 2026-07-01 ("is set to acquire").
- **Insufficient evidence** of an executed agreement, IP assignment, treasury transfer, assumption of liabilities, or infrastructure handover.
- **Verified fact:** on-chain administrative control has not moved.
- **Verified fact:** a Vitruveo-labelled allocation existed from launch, more than ten months before the announcement. A July 2025 third-party post is reported (unretrievable) to have announced the 25% Vitruveo share.
- **Supported inference (second pass):** Transfer consistent with possible VTRU consideration. On 2026-10-21, 7,000,000 VTRU went from a Vitruveo multisig titled "Treasury" to a new multisig titled **"Yieldable Multi-Sig"**, which two Yieldable Treasury Safe signers co-control. 2.5M was released, and 701,450 VTRU reached 17 depositors in mostly flat amounts.
- **Insufficient evidence:** that any of the three validator nodes was transferred. Full analysis: ACQUISITION_EVIDENCE_REPORT.md.

## 8. Hypotheses (summary; detail in hypotheses summary below; full public-source analysis pending import)

| # | Hypothesis | Result |
|---|---|---|
| H1 | Developer retains effective control | **Supported inference** that control rests with a single deployer/admin key; holder **not established** |
| H2 | Transfers benefit parties beyond disclosed compensation | **Verified:** treasury transfers for which no public disclosure was located to the Vitruveo-labelled wallet and a label absent from the reviewed whitepaper for the 20% bucket. **Insufficient evidence** of personal benefit; about half of that wallet's outflows went back into Yieldable's own buckets |
| H3 | Nominal management lacks independent control | **Insufficient evidence** (identities unknown); the control structure is documented |
| H4 | Acquisition involves unresolved obligations | **Supported inference:** 252k USDT of recorded balances are unfunded and not addressed publicly |

## 9. Defect versus intent

This review does **not** infer malicious intent from any finding. Findings are separated as follows:

| Category | Findings |
|---|---|
| Software defects, intent undetermined | Ineffective `pause`, `toggleDistribution` bookkeeping bug, v10 zero-minimum, mis-scaled `setMinimumDeposit` input, unbounded loops, unchecked transfer return values |
| Documented functionality | Claims reduce balance, all-or-nothing claims, 50% Full Exit fee, manual approval |
| Undocumented functionality | Single-EOA control, unannounced rate cuts, `migrate`, `setTimeMultiplier`, the 13-hour `adminWithdraw`, `vitruveo-treasury` label, treasury-to-Vitruveo-wallet transfers, retroactive fee increase |

The economic design keeps 17% of deposits against interest promised on 100%. Together with the absence of any identified external yield, that is sufficient on its own to explain the vault's exhaustion.

## 9a. Second-pass checks (ADVERSARIAL_REVIEW.md)
- **Customer balances:** replayed from the deployed rate code with zero deviation across all 608 ledger entries. No administrative balance adjustments (Verified fact).
- **Vault reconciliation:** exact to the wei. The 1.16 USDT gap in rounded figures is eight direct transfers that bypassed `deposit()`.
- **Control history:** complete by construction. No ownership or role transfer has ever occurred. The dormant hard-coded admin key is active on the Vitruveo chain.
- **Safeguards:** none of the advertised contract-level safeguards existed in any historical version.

## 10. What remains open
1. Who controls the admin key, the `vitruveo-treasury` wallet, the allocation EOAs and the Safe signers.
2. Whether any RWA or DeFi deployment happened off-chain, on other chains or on exchanges, beyond the BSC transfers traced here.
3. Terms, if any, of an agreement with Vertical Foundation; delivery of the stated VTRU and validator-node consideration.
4. Whether off-contract payments to depositors (two identified) represent settlements of Full Exit requests.
5. The purpose of the 754 USDT Treasury payment of 2026-10-21 and the reasons for the Treasury Safe signer changes. (The 19.26 USDT received by the Treasury came from the admin's own mainnet test vault.)
