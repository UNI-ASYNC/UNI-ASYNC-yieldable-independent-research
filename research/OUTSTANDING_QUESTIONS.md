# Yieldable — Outstanding Questions (post-archive)

**Status:** The investigation cutoff is 13 December 2026. This list records what public code, blockchain records and public documents **could not** establish, so it remain open for documented clarification by the relevant parties.

Evidence references point to the archived reports in [``](). No individual is identified; nothing here implies wrongdoing.

## A. Corporate
1. **Is there a Yieldable legal entity, and where?** No entity is named in any Yieldable document or website footer ("© 2025 Yieldable").
   - [ACQUISITION_AND_IP_REVIEW.md](ACQUISITION_AND_IP_REVIEW.md)
2. **Has Vertical Foundation incorporated?** On 2026-07-01 it said it "intends to formally incorporate"; no incorporation record was found.
   - [ACQUISITION_EVIDENCE_REPORT.md](ACQUISITION_EVIDENCE_REPORT.md)
3. **Who may legally bind each party** to an acquisition, asset transfer or assumption of liabilities?

## B. Ownership and control
4. **Who holds the keys:**
   - the Yieldable admin/upgrader EOA `0x2B4f…A347`;
   - the dormant hard-coded admin `0xE1B8…1555`, which is active on Vitruveo;
   - the allocation EOAs;
   - the BSC Treasury Safe signers?

   See [CONTRACT_CONTROL_HISTORY.md](CONTRACT_CONTROL_HISTORY.md) and [ADDRESS_RELATIONSHIPS.md](ADDRESS_RELATIONSHIPS.md).
5. **Who holds the keys to the Vitruveo multisigs?**
   - "Treasury" `0xbd48…`;
   - "Operations";
   - "Revenue-1";
   - "Yieldable Multi-Sig" `0x75c4…`, including its creator `0xb15d…` and fourth signer `0x3711…`;
   - intermediaries `0x8D82…` and `0x965e…`.

   See [TREASURY_AUTHORIZATION_REPORT.md](TREASURY_AUTHORIZATION_REPORT.md).
6. **Who owns the intellectual property** (front end, back end, brand, domains)? `yieldable.io` has lapsed; `yieldable.finance` hosting is disabled. Only the verified Solidity carries MIT headers.
7. **Smart-contract control has never moved.** If an acquisition completes, who will receive admin/upgrade roles, and how?

## C. Acquisition and consideration
8. **Is there an executed acquisition agreement?** What are its parties, date and terms?
9. **Was the 7,000,000 VTRU of 2026-10-21 the "agreed-upon allocation"?** What is the agreed amount, and what is the purpose of each tranche (2.5M released; 4.5M held)?
   - [ACQUISITION_CONSIDERATION_RECONCILIATION.md](ACQUISITION_CONSIDERATION_RECONCILIATION.md)
10. **Were the "three Vitruveo validator nodes" delivered or reserved?** No on-chain evidence was found.
11. **What governance authorized the transfer?** No proposal, vote or resolution is public.
12. **What is the VTRU's realisable value?** Only thin BSC bridged-pool liquidity was observed; Vitruveo-native and OTC markets are unknown.

## D. Customer obligations and settlement
13. **Who, if anyone, assumes the 252,137.94 USDT of recorded customer balances?**
    - [CUSTOMER_BALANCE_RECONCILIATION.md](CUSTOMER_BALANCE_RECONCILIATION.md)
14. **Were the VTRU payments to 18 depositors (701,455 VTRU, about $1,006 nominal) offered or accepted as settlement?** On what terms? The vault ledger is unchanged.
    - [CUSTOMER_SETTLEMENT_MATRIX.csv](CUSTOMER_SETTLEMENT_MATRIX.csv)
15. **What was the purpose of the 770.02 USDT paid off-contract to two depositors?** Were any "Full Exit" requests approved off-chain?
16. **Were the two `migrate` calls** (uid 28, uid 29; 2026-02-26) requested by the users?

## E. Funds tracing beyond public reach
17. **Who owns the exchange-style collection wallet `0xe647…3b10`?** About 70% of external outflows ended there. Answering this needs records from the platform.
    - [EXTERNAL_RECIPIENT_TRACE.md](EXTERNAL_RECIPIENT_TRACE.md)
18. **Where did the bridged funds end up?** (Mayan, Symbiosis, MetaBridge, Bridgers.) What are the unidentified contracts?
19. **What do the remaining untraced wallets show?** 11 active EOA recipients, and the Data wallet's 877 BSC transactions.
20. **What did the July 2025 "Vitruveo Spotlight" post actually say?** Only search-engine excerpts are available.
    - [FINAL_EVIDENCE_LIMITATIONS.md](FINAL_EVIDENCE_LIMITATIONS.md)

## Evidence boundaries
Read-only research; no wallet attribution without reliable evidence. Submit independently reproducible public evidence and sourced corrections. Do not include private communications or credentials.
