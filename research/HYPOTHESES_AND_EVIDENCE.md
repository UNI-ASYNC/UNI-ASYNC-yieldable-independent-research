# Research hypotheses and evidence

> Public research edition. Earlier figures are superseded where specified in [third-pass corrections](FINAL_EVIDENCE_LIMITATIONS.md) and [publication notes](PUBLICATION_NOTES.md). Supporting evidence import is incomplete.

These questions are evaluated against public code, public documents and on-chain records; they are not allegations of misconduct. No wallet is attributed to an individual.

Classification key: Verified fact · Reproducible technical finding · Supported inference · Unverified allegation · Contradicted allegation · Insufficient evidence.

---

## H1 — "A developer retains effective control over Yieldable."

**Supporting evidence**
1. **Verified fact.** At the cut-off (block 138,971,702), the only *active* holder of `DEFAULT_ADMIN_ROLE` and `UPGRADER_ROLE` on the Vault, Splitter and YES NFT is EOA `0x2B4fCc7a2b80ac4C0093C56F0Bd3023E3078A347`. The same EOA:
   - deployed all three systems on 2025-08-09 and 2025-09-03;
   - sent all 15 vault upgrades and the YES upgrade;
   - executed both `migrate` calls on 2026-02-26.
2. **Reproducible technical finding.** That key alone can:
   - replace the vault logic (and so take any USDT it holds);
   - redirect up to 100% of future deposits through the Splitter;
   - reassign user positions;
   - rescale interest accrual.

   No multisig or timelock sits in front of it.
3. **Verified fact.** Since launch, contract control has never moved to the Treasury Safe or to any other address. After the 2026-07-01 acquisition announcement there was no role grant or revoke. Role-holder history is in PRIVILEGED_CONTROL_MATRIX.csv.
4. **Verified fact.** The interest-rate cuts (2026-03-02, 2026-03-26) were made by this EOA through unverified upgrades, not through any governance process.

**Contradicting or limiting evidence**
1. A second `DEFAULT_ADMIN_ROLE` holder, `0xE1B8…1555`, is hard-coded in both Vault and Splitter `initialize()`. Whoever holds that key could revoke `0x2B4f…`'s roles. It has never transacted (nonce 0), so it is either a dormant backup or unused.
2. The 18% treasury bucket is controlled by a separate Safe (3-of-4) whose signer set does **not** include `0x2B4f…`. Treasury spending therefore needs other parties.
3. Whether `0x2B4f…` belongs to "a developer", or to whom, cannot be established. Public records show it is a deployer and admin key, not who holds it.
4. The "Development" allocation wallet (`0xbacC…2a6E`) is a different address. Its full outgoing history (106 transactions) contains **no transfer to `0x2B4f…`**; it bridged most of its funds to other chains via Mayan, Symbiosis and MetaBridge. There is no direct on-chain link between them (FINANCIAL_RECONCILIATION.md §5).

5. **Verified fact:** the admin EOA's complete outgoing history (145 transactions) contains **no token transfers at all**. It was used only to deploy and administer, so control was exercised without that key itself taking funds.

**Assessment:** **Supported inference** that effective technical control of the deployed contracts rests with a single key, the deployer and admin EOA. **Insufficient evidence** to say *who* holds that key or that it is "a developer" in any contractual sense.

---

## H2 — "Financial transfers may benefit parties beyond their disclosed compensation."

**Supporting evidence**
1. **Verified fact.** An allocation labelled `vitruveo-treasury` in the Splitter contract received **32,541.16 USDT**:

   | Recipient | Period | Share | USDT |
   |---|---|---:|---:|
   | Safe `0x33Ad…7037` | 2025-08-09 to 2025-08-19 | 25% | 5,115.92 |
   | EOA `0x1900…9093` | from 2025-08-19 | 20% | 27,425.24 |

   The whitepaper copies (2025-08-31, 2026-04-22) describe the matching 20% as "Short-Term Financing and Operational Float" and never mention Vitruveo.
2. **Verified fact.** The Yieldable Treasury Safe sent a further **17,630 USDT** to `0x1900…`:

   | Date | Amount (USDT) |
   |---|---:|
   | 2025-10-30 | 5,200 |
   | 2026-01-17 | 10 |
   | 2026-01-17 | 9,000 |
   | 2026-03-21 | 3,420 |

   No public disclosure was found. In total, Vitruveo-labelled wallets received **50,171.16 USDT** of Yieldable money, against **10,000 USDT** returned to the vault from the treasury.
3. **Verified fact.** The original Vitruveo Safe forwarded all its receipts to `0x1900…` while at threshold 1-of-7.
4. **Verified fact.** From 2025-08-19, 65% of every deposit went to single-key EOAs (40% during the first 44 deposits): vitruveo-treasury v2, investment, support, operations, development, marketing and data.

**Contradicting or limiting evidence**
1. The *percentages* are disclosed in the whitepaper, and every one of 424 deposits followed the configured split exactly (to the wei). Nothing was skimmed outside the configured buckets.
2. Developer compensation (5%) is disclosed and was paid at exactly 5%: **7,879.49 USDT**.
3. A "vitruveo-treasury" bucket may be the vehicle for the whitepaper's "Short-Term Financing and Operational Float". The public record does not show what was financed or whether funds came back.
4. Where the funds went *after* reaching each wallet (FINANCIAL_RECONCILIATION.md §5) shows transfers, not beneficial ownership. Without knowing who controls the recipient addresses, "benefit to parties" cannot be shown.
5. **Contradicting evidence: the `vitruveo-treasury` wallet `0x1900…` behaves like a Yieldable operating hub.** About 25,420 of its 51,963 USDT outflows went back into Yieldable's own buckets (Investment 16,694; Operations 6,270; Development 2,250; Data 206). Treasury inflows were often forwarded the same day. None of its recipients matched any address published by Vertical Foundation (bridge, VUSD) or any owner of the original Vitruveo Safe.
6. **Further supporting evidence** for scrutiny:
   - The allocation wallets, mostly Support, Operations, vitruveo-treasury and Investment, paid about 125,700 USDT to 94 external addresses. 89 are unidentified EOAs; of the 5 contracts, 9,133 USDT went to PancakeSwap pools as swap legs, 1,134 USDT to a cross-chain bridge, and 13,857 USDT to two unverified contracts.
   - The `investment` bucket was used for spot trading and transfers, not identifiable RWA yield.

   The recipients' identities, and so any personal benefit, remain unknown.

**Assessment:**
- **Verified fact:** undisclosed transfers to a Vitruveo-labelled wallet, beyond the disclosed percentages, totalled 17,630 USDT.
- **Verified fact:** the 20% bucket's on-chain label differs from its whitepaper description.
- **Insufficient evidence** that any individual benefited beyond disclosed compensation.

---

## H3 — "Yieldable's nominal management may lack independent operational control."

**Supporting evidence**
1. **Verified fact.** Every lever that changes user economics sits with the admin EOA, not with the Treasury Safe signers. That includes interest rates, fees, allocation recipients, upgrades and position migration. The Safe holds **no role** on any Yieldable contract.
2. **Verified fact.** The Treasury Safe signer set changed four times:
   - 2025-10-19: two owners removed, with the threshold briefly at 1;
   - 2025-10-27: two owners added;
   - 2026-10-18: those two removed;
   - 2026-10-21: one owner added.

   A frequently changing signer set is consistent with shifting operational control, but it does not prove it.

**Contradicting or limiting evidence**
1. Public records do not identify who "nominal management" is, nor which addresses (if any) they control. If management holds `0x2B4f…` or `0xE1B8…`, they *do* have full control.
2. Treasury Safe transactions did occur, so the Safe signers do exercise control over the 18% bucket. Examples: top-ups to the vault (2026-02-27, 2026-03-24) and transfers to `0x1900…`.

**Assessment:** **Insufficient evidence.** The on-chain facts show *where* control sits (one admin key; a separate Safe for the treasury). They cannot show *who* holds those keys, so they cannot settle whether "nominal management" lacks control.

---

## H4 — "The proposed acquisition or integration with Vitruveo may involve unresolved ownership and financial obligations."

**Supporting evidence**
1. **Verified fact.** The vault records **252,137.94 USDT** of user balances and accrued interest across 71 accounts, and holds **0.58 USDT**. Every `claim()` currently reverts.
2. **Verified fact.** The 2026-07-01 announcement says only that the Foundation "is set to acquire" Yieldable and "intends to formally incorporate". No executed agreement, IP assignment, liability assumption or control transfer is public, and on-chain admin control has not moved (ACQUISITION_AND_IP_REVIEW.md).
3. **Verified fact.** Funds flowed from Yieldable to Vitruveo-labelled wallets (50,171.16 USDT) *before* the announcement. How those flows are treated in any acquisition is unknown.

**Contradicting or limiting evidence**
1. The announcement states consideration flowing *to* Yieldable: VTRU plus three validator nodes. The terms might address obligations privately.
2. The "obligations" figure is the contract's own ledger. Whether it is legally owed depends on terms of service: the disclaimer limits liability, and the FAQ applies a 50% exit fee on principal. That is a legal question outside this review.

**Assessment:**
- **Supported inference** that large recorded user obligations remain unfunded and are not publicly addressed by any acquisition document.
- **Insufficient evidence** about the private terms.

---

## What cannot be established from public code and chain data
- Identity of holders of `0x2B4f…`, `0xE1B8…`, `0x1900…`, the allocation EOAs and the Safe signers.
- Existence or terms of any agreement between Yieldable (or its operators) and Vertical Foundation or Vitruveo.
- Whether "investment" or "vitruveo-treasury" funds were deployed into RWA or DeFi strategies off-chain, on other chains, or via centralised exchanges, beyond traceable BSC transfers.
- Whether the users whose positions were `migrate`d asked for it.
- Off-chain approvals for "Full Exit" and any off-chain repayments to users.

---

## Second-pass updates (adversarial review, 2026-12-12)

New evidence comes from the Vitruveo chain (public Blockscout API and RPC) and from exact reconstruction. It does not change any assessment to "verified". It adds material both for and against each hypothesis.

**H1 (developer control)**
- *Supports:* `CONTRACT_CONTROL_HISTORY.csv` proves, by construction, that every administrative act on the three contracts came from `0x2B4f…`. No control was ever handed to anyone else.
- *New relationship:* the dormant hard-coded admin key `0xE1B8…` is **in use on Vitruveo** (2026-01-16), in a 2-of-3 "DemoTest" multisig with `0xABBA…` and `0x984C…`.
  - Two days earlier, `0xABBA…` received 2.391514 USDT on BSC from the **Development allocation wallet**.
  - `0x984C…` later funded Treasury signer `0xCB27…`.

  This is a recorded chain linking the developer-compensation wallet, a co-signer of the dormant admin key, and a Treasury signer. It shows coordination between keys, **not** common ownership or identity.
- *Limits:* `0x2B4f…` itself has no Vitruveo activity and no link to the Development wallet.
- **Assessment unchanged:** Supported inference of single-key technical control; holder not established.

**H2 (benefit beyond disclosed compensation)**
- *Contradicting:* a July 2025 third-party post (secondary; text not retrievable, HTTP 402) is reported to have announced that "25% of funds go back to support Vitruveo's growth". If accurate, the Vitruveo allocation was publicised in Vitruveo channels at launch, although the whitepaper omits it.
- *Contradicting:* value later flowed **towards** Yieldable-linked parties. 7,000,000 VTRU went from a Vitruveo "Treasury" multisig to a "Yieldable Multi-Sig", and 701,455 VTRU reached 18 depositors.
- *Supports scrutiny:* 136,394.93 USDT left the allocation wallets to 111 external addresses. The second hop shows about 70% entering exchange-style deposit addresses that sweep to one collection wallet (EXTERNAL_RECIPIENT_TRACE.md). Ultimate beneficiaries are not identifiable from public data.
- **Assessment unchanged:** Insufficient evidence of personal benefit.

**H3 (nominal management lacks independent control)**
- *New:* two current Treasury Safe signers (`0xCB27…`, `0xD5e0…`) co-sign the Vitruveo "Yieldable Multi-Sig" (3-of-4) with `0xb15d…` (who funded and created it) and `0x3711…`. The 2.5M VTRU release needed both Treasury signers plus the creator.
- Treasury signers therefore have control over the VTRU on Vitruveo, shared with non-Yieldable signers. They still have none over the BSC contracts.
- **Assessment unchanged:** Insufficient evidence.

**H4 (acquisition with unresolved obligations)**
- *Supports:* the announcement wording is unchanged from 2026-08-09 to 2026-12-12 ("is set to acquire"). Contract control has not moved. Recorded customer claims of 252,137.94 USDT, replayed exactly from code, remain unfunded with every claim reverting. No public statement assumes them.
- *Contradicting:* VTRU consideration appears to have been delivered (Supported inference), and part of it went to depositors. Validator nodes: no evidence.
- **Assessment:** Supported inference that obligations remain unresolved on-chain. Whether off-chain arrangements address them is Insufficient evidence.
