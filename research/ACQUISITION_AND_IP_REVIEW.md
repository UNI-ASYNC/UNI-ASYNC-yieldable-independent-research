# Acquisition and Intellectual Property Review: Yieldable / Vertical Foundation

> Public research edition. Earlier figures are superseded where specified in [third-pass corrections](FINAL_EVIDENCE_LIMITATIONS.md) and [publication notes](PUBLICATION_NOTES.md). Supporting evidence import is incomplete.

## 1. The public announcement (Verified fact: the statement exists)

Source: https://www.verticalfoundation.net/news/, post dated **2026-07-01**, "Vertical Foundation Established to Steward Vitruveo". Captured 2026-12-12; SHA-256 `d6b284a8…5689` (`evidence/web/www.verticalfoundation.net_news_.html`).

Relevant statements, paraphrased with key words quoted:

- Vertical Foundation "has been established as the governing body of the Vitruveo blockchain". Its founding leadership is named by the pseudonyms **phantom, ctitch and techbubble**. The Foundation "**intends to** formally incorporate".
- "Vertical Foundation **is set to acquire** Yieldable … The acquisition brings Yieldable's assets, intellectual property, smart contracts, and brand under the Foundation's ownership. Yieldable will continue operating … with phantom and ctitch continuing to lead its development."
- "In consideration for the transfer, Yieldable receives an agreed-upon allocation of VTRU, along with three Vitruveo validator nodes …"
- The same page lists as achievements "Set up multi-sig wallets with 3-of-3 signers for all important wallets", and later (2026-11-11) a USDT⇄VUSD bridge `0xB5D7314F2042A922A6EFe9a646a216cfD59dE6AE` for the Pretrend prediction market.

**Classification:**

- The language is prospective ("is set to acquire", "intends to formally incorporate"). The post describes an **announced intention**, not a completed transaction.
- At the date of the announcement, the Foundation stated it was **not yet incorporated**. Whether an unincorporated body could hold title to IP, enter binding agreements or assume liabilities depends on jurisdiction and on facts not in the public record (Insufficient evidence).
- The text names leadership pseudonyms. This review does **not** link any pseudonym to any wallet address; no public evidence supports such a link.

## 2. Evidence test

| Element | Public evidence of completion? | Findings | Classification |
|---|---|---|---|
| Executed acquisition agreement | **None found** | No agreement, term sheet, registry filing or signed statement by a Yieldable entity is public. No Yieldable legal entity is named in any reviewed document; the site footers say only "© 2025 Yieldable" | Insufficient evidence |
| Transfer of intellectual property | **None found** | No assignment or licence. Verified contract sources carry MIT SPDX headers, which already allow anyone to reuse those sources. Front end, back end, brand and domain carry no public licence. `yieldable.io` has lapsed (NXDOMAIN); `yieldable.finance` hosting is disabled | Insufficient evidence |
| Transfer of administrative control | **No.** On-chain control is unchanged since deployment | At the cut-off, `DEFAULT_ADMIN_ROLE` and `UPGRADER_ROLE` on Vault, Splitter and YES remain with deployer EOA `0x2B4f…A347` (plus dormant `0xE1B8…1555`). No `RoleGranted` or `RoleRevoked` to any new party; role-history results are in PRIVILEGED_CONTROL_MATRIX.csv. The last vault upgrade (2026-03-26) predates the announcement | Verified fact: no on-chain transfer of contract control |
| Transfer of treasury assets | **No transfer to an identified Foundation address found** | Treasury Safe outflows: 17,630 USDT to the `vitruveo-treasury` EOA `0x1900…9093` (2025-10-30, 2026-01-17 ×2, 2026-03-21), all **before** the announcement; 10,000 USDT back to the vault (top-ups); 754 USDT on 2026-10-21 to `0x2999A78a…d574` (purpose unknown). No address published by Vertical Foundation (VUSD, bridge) appears as a recipient in the data reviewed | Insufficient evidence of a completed asset transfer. The flows to a Vitruveo-labelled wallet are a Verified fact, and their purpose is not established |
| Assumption of financial liabilities | **None found** | The vault's recorded user balances (≈252,138 USDT including accrued interest; FINANCIAL_RECONCILIATION.md) remain recorded in the same contract, which holds 0.58 USDT. No public undertaking by any party to fund them | Insufficient evidence |
| Transfer of operational infrastructure | **None found** | Website hosting disabled; domain lapsed; monitoring tools are third-party | Insufficient evidence |
| Independent maintenance rights | **Not demonstrated** | Anyone may reuse the MIT-headed verified sources, but only the admin EOA can upgrade or administer the deployed contracts. The front-end and back-end source is not public | Supported inference: the Foundation would depend on whoever controls `0x2B4f…A347` |
| Applicable software licences | Partial | MIT headers on the verified Solidity. No licence on either GitHub repository, so they are all-rights-reserved by default. No licence for the UI | Verified fact |

## 3. Pre-existing on-chain links between Yieldable and Vitruveo (Verified fact)

These predate the July 2026 announcement:

1. **The Splitter contract's own initialiser** (deployed 2025-08-09) names a recipient `"vitruveo-treasury"`. It took 25% of every deposit (Safe `0x33Ad…7037`) until 2025-08-19, then 20% (EOA `0x1900…9093`). Total received through the Splitter: **32,541.16 USDT**.
2. **The original Vitruveo Safe forwarded its entire receipts (5,115.92 USDT) to `0x1900…`** on 2025-08-21 (tx `0xad3b712ee3212ae3b5d2222255103144be663903425bc1fa33678770d612ddd0`), signed by a single owner while the threshold was 1.
3. **The Yieldable Treasury Safe transferred 17,630 USDT to `0x1900…`** in four transactions:

   | Date (UTC) | Amount (USDT) | Tx |
   |---|---:|---|
   | 2025-10-30 | 5,200 | `0xac453cac…a408` |
   | 2026-01-17 | 10 | `0x267b5055…7c14` |
   | 2026-01-17 | 9,000 | `0xf67e6f38…3604` |
   | 2026-03-21 | 3,420 | `0xd49da758…3c3d` |

   No public document describes these transfers.
4. Whitepaper copies dated 2025-08-31 and 2026-04-22 describe this 20% as "Short-Term Financing and Operational Float" and never mention Vitruveo.

In total, wallets labelled for Vitruveo received **50,171.16 USDT** that originated from Yieldable deposits or treasury: 32,541.16 via the Splitter plus 17,630 from the Treasury Safe. The 5,115.92 USDT forwarded from Safe to EOA is internal and counted once. Where these funds went next depends on the outflow trace of `0x1900…`, covered in FINANCIAL_RECONCILIATION.md.

## 4. Conclusions

- **Verified fact:** a public intention to acquire Yieldable was announced on 2026-07-01.
- **Insufficient evidence:** that any acquisition agreement was executed, or that IP, treasury assets, liabilities or infrastructure were transferred.
- **Verified fact (negative):** administrative and upgrade control of the deployed contracts has **not** moved on-chain. It remains with the original deployer EOA.
- **Verified fact:** a "vitruveo-treasury" allocation was built into the Yieldable contracts from launch and received 20–25% of deposits, plus later treasury transfers. This allocation was not disclosed in the published whitepaper.
- **Open questions** that public records cannot answer:
  - Who controls `0x2B4f…A347`, `0x1900…9093` and the Safe signers?
  - Is there a written agreement, and with which legal entity?
  - Were the VTRU allocation and the validator nodes delivered?
  - Has anyone assumed the user balances?
