# The Proposed Acquisition of Yieldable by Vertical Foundation — Evidence Report

> Public research edition. Earlier figures are superseded where specified in [third-pass corrections](FINAL_EVIDENCE_LIMITATIONS.md) and [publication notes](PUBLICATION_NOTES.md). Supporting evidence import is incomplete.

**Standalone report** (second pass). Evidence cut-off: BNB Smart Chain block 138,971,702 and Vitruveo (chain 1490) state as served by `explorer.vitruveo.ai` / `rpc.vitruveo.ai` on 2026-12-12.

**Method.** Every on-chain statement was read directly from public chain data. No wallet was connected and nothing was signed or broadcast. Wallet addresses are related to one another only through recorded transactions and contract state. **No address is attributed to any person or pseudonym.**

Classification key: Verified fact · Reproducible technical finding · Supported inference · Unverified allegation · Contradicted allegation · Insufficient evidence.

---

## 1. What was announced

### 1.1 Primary statement (Verified fact: the statement exists)
Vertical Foundation news post, **dated 2026-07-01**, "Vertical Foundation Established to Steward Vitruveo". It was captured live on 2026-12-12 (`evidence/web/www.verticalfoundation.net_news_.html`) and from the Wayback Machine snapshot of 2026-08-09 (`evidence/pass2/web/vf_news_20260809074337.*`). **The wording is identical in both captures.**

> "As one of its first initiatives, Vertical Foundation **is set to acquire** Yieldable, a decentralized finance project operating on BNB Smart Chain. The acquisition brings Yieldable's assets, intellectual property, smart contracts, and brand under the Foundation's ownership. Yieldable will continue operating as an ongoing project within the Vertical Foundation ecosystem, with phantom and ctitch continuing to lead its development."
>
> "In consideration for the transfer, Yieldable receives an agreed-upon allocation of VTRU, along with three Vitruveo validator nodes and the full rights and rewards that come with operating them."

The same post says the Foundation "**intends to** formally incorporate". The Foundation's archived home and validators pages (2026-08-09) do not mention Yieldable.

### 1.2 Earlier public statements about the relationship
- **2025-07 (secondary source, not retrieved):** a third-party "Vitruveo Spotlight" post on X (status 1948861343685378494) is summarised by a search engine as announcing a Vitruveo–Yieldable *partnership*, with "25% of funds go[ing] back to support Vitruveo's growth". X returned HTTP 402 to this review, so the wording is **unverified**. If accurate, it matches the Splitter's initial 25% `vitruveo-treasury` allocation (2025-08-09 to 2025-08-19). It would also mean the Vitruveo allocation was publicised in Vitruveo channels even though the whitepaper omits it.
- **2025-08-01 and 2025-09-06 (Verified fact):** Vitruveo Podcast episodes S1 EP20 "Yieldable" and EP24 "Yieldable Futures Launch" (Apple Podcasts listing). They promote Yieldable and discuss "potential integration points within the Vitruveo ecosystem". They make no ownership or acquisition statement.
- **No Yieldable-side announcement was found.** `yieldable.io` no longer resolves; `yieldable.finance` is disabled; the archived Yieldable site (2026-04-22) does not mention Vertical Foundation or Vitruveo.

### 1.3 Assessment of the announcement
The language is prospective ("is set to acquire", "intends to incorporate"), and no later public statement reports completion. **Classification: announced intention (Verified fact). Completion is not evidenced (Insufficient evidence).**

---

## 2. Was any consideration transferred?

### 2.1 VTRU allocation: a transfer exists; its purpose is not stated on-chain

**Verified facts (Vitruveo chain):**

| Date (UTC) | From | To | VTRU | Evidence |
|---|---|---|---:|---|
| 2026-10-21 21:40 | MutexWallet **"Treasury"** `0xbd48…1BC3` (3-of-3; signers `0xdd1c…8200`, `0x9771…8851`, `0xe635…efd7`; balance now 38,500,000) | EOA `0x8D82…330D` | 25,000,000 | internal tx in multisig execution |
| 2026-10-21 21:41 | `0x8D82…330D` | EOA `0xb15d…406F` | 7,000,000 | tx `0x78e7af749394…` |
| 2026-10-21 21:41 | `0xb15d…406F` → `WalletFactory` `0x352d…` | creates MutexWallet **"Yieldable Multi-Sig"** `0x75c4…75c4` | — | tx `0x8e634e21a50a…` |
| 2026-10-21 21:45 | `0xb15d…406F` | "Yieldable Multi-Sig" | 6,999,990 | tx `0xa77d45b0b782…` |
| 2026-11-04 04:48–05:50 | "Yieldable Multi-Sig": proposal by `0xb15d…`, signatures by **`0xCB27…7Efbc`** and **`0xD5e0…341B`** | EOA `0x965e…8F22` | 2,500,000 | txs `0x55ba293a1f1d…`, `0xec2c7e80f24a…`, `0xc443e1c789e7…` |

- **"Yieldable Multi-Sig"** (`0x75c416c07823425200427b0e3Ff7E0413E7c75c4`) has its title set on-chain (`title()`). It has 4 signers and a threshold of 3: `0xb15d…406F`, `0xCB27…7Efbc`, `0xD5e0…341B` and `0x3711…fc8a`. **`0xCB27…` and `0xD5e0…` are also current signers of Yieldable's BSC Treasury Safe** `0x0Baf…DE0a4`. It holds 4,499,990 VTRU at the cut-off.
- `WalletFactory` and HOSTDemo were created by `0xAC51…6922`. The same address created PretrendMarkets, the VUSD proxy `0xA173…6652` that the Foundation's own news page names, VIBE, VTRU, CoreStake, Vortex and VNS registrars. It is therefore the deployer of Vitruveo/Vertical Foundation ecosystem contracts (Verified fact: contract creation records).
- `0x8D82…` also received 1,000 VTRU from `0xFEE12…`, the address that funded the VIP-contract deployer `0xFEE06…` with 191.5M VTRU.

**Supported inference.** Seven million VTRU moved, on one day, from a multisig titled "Treasury" in the Vitruveo ecosystem to a newly created multisig titled "Yieldable Multi-Sig", whose signers include two Yieldable Treasury signers. This is consistent with delivery of the "agreed-upon allocation of VTRU".

**What is not established:**
- that this transfer is the acquisition consideration (no memo, agreement or statement links them);
- the agreed amount;
- that the counterparty is a Yieldable legal entity (none is identified).

### 2.2 What happened to the VTRU afterwards (Verified fact)
`0x965e…8F22` received only the 2,500,000 VTRU and has sent **1,786,460 VTRU to 42 addresses** (2026-11-04 to 2026-12-12, still continuing). It holds 713,540.

| Recipient group | VTRU | Notes |
|---|---:|---|
| **17 Yieldable vault depositors** (matched to on-chain vault accounts, including one migrated account) | 701,450 | Mostly a flat ~50,000 or 10,000 per address, **not proportional** to recorded USDT balances (e.g., uid 4: 173.66 USDT balance → 50,000 VTRU; uid 15: 85,550.18 → 50,440). Per-user figures are in `CUSTOMER_BALANCE_RECONCILIATION.csv` |
| Revenue-share proxy `0x8e7c…5a8a` (validator/VIBE revenue contract) | 500,000 | |
| Yieldable Data allocation wallet `0xa722…FE5B` | 10,000 | |
| 23 other addresses | 575,010 | Unidentified |

The dormant BSC admin key `0xE1B8…` also appears on Vitruveo. Its "DemoTest" multisig (`0x43B6…`, signers `0xE1B8…`, `0xABBA…`, `0x984C…`) paid 5 VTRU to depositor uid 5. `0x984C…` also funded Treasury signer `0xCB27…` with 200 VTRU.

**Supported inference.** Part of the VTRU has been passed to Yieldable depositors. The flat amounts suggest a per-account distribution rather than settlement of recorded balances.

**Insufficient evidence** for:
- whether recipients accepted it as settlement;
- what VTRU was worth (the explorer publishes no price);
- whether any terms were offered.

### 2.3 Three validator nodes: no evidence of transfer
- Vitruveo's ecosystem deployer created three `CoreStakeV2` contracts on 2026-10-21, the same day as the VTRU transfer. All three have **no transactions after creation** and no link to any Yieldable-related address (Verified fact).
- "Yieldable Multi-Sig", its four signers and the Yieldable BSC wallets hold **no** validator, staking or VIP tokens on Vitruveo (Blockscout token holdings, 2026-12-12).
- The Data wallet migrated its *own* pre-existing VTX/VERSE NFTs into a VIP token on 2026-07-03 and claims revenue share. Those were not transferred to it by the Foundation.

**Classification: Insufficient evidence** that any validator node was transferred.

---

## 3. Did ownership or control transfer?

| Element | Evidence | Classification |
|---|---|---|
| Executed acquisition agreement | None public. No Yieldable legal entity is named anywhere; the Foundation itself said it was not yet incorporated | Insufficient evidence |
| Smart-contract control (Vault, Splitter, YES) | Unchanged. Every admin action ever taken on the three contracts is enumerated in `CONTRACT_CONTROL_HISTORY.csv` (51 events, complete by construction: only `0x2B4f…` and `0xE1B8…` held admin; `0x2B4f…`'s 145 BSC transactions are all traced and `0xE1B8…` has never sent a BSC transaction). The last action by the admin EOA was 2026-05-15. No role was ever granted to any address other than those given at deployment, apart from `YIELDABLE_ROLE` to the vault | **Verified fact: no transfer of control** |
| Upgrade authority | `UPGRADER_ROLE` on all three contracts is still held solely by `0x2B4f…A347` | Verified fact |
| Treasury assets (BSC) | No BSC transfer from any Yieldable wallet to an address published by Vertical Foundation (bridge `0xB5D7…`, VUSD `0xA173…`). The Treasury Safe holds 1.44 USDT | Verified fact (negative) |
| Treasury governance | Treasury Safe signers changed on 2026-10-18 (two removed) and 2026-10-21 (`0xA454…` added), the **same day** "Yieldable Multi-Sig" was created on Vitruveo. Two Treasury signers co-sign that multisig | Verified fact (timing). The connection to the acquisition is a Supported inference |
| Intellectual property | No assignment or licence published. The verified Solidity carries MIT SPDX headers; all 16 vault implementations' code is now public or reconstructed. Front end, back end, brand and domains have no licence; `yieldable.io` has lapsed and `yieldable.finance` hosting is disabled | Insufficient evidence of an IP transfer |
| Operational infrastructure | Website offline; no public handover | Insufficient evidence |
| Independent maintenance ability | The Foundation cannot upgrade or administer the deployed contracts unless it controls `0x2B4f…` or `0xE1B8…`. The dormant key `0xE1B8…` *is* active on Vitruveo in the ecosystem's `WalletFactory` ("DemoTest", with `0xABBA…` and `0x984C…`), but who holds it is not established | Insufficient evidence |

---

## 4. Unresolved financial obligations (Verified fact unless stated)

| Item | USDT |
|---|---:|
| User deposits (71 accounts, 424 deposits) | 157,589.887740 |
| Interest credited into balances on compounding | 101,567.336357 |
| Claims booked (gross) | 37,164.485442 |
| — of which paid in USDT (net of fees) | 36,718.859706 |
| **Recorded investment balances** | **221,992.738655** |
| **Accrued, unclaimed interest** | **30,145.199822** |
| Total recorded | 252,137.938477 |
| Vault assets | 0.582210 |
| Off-contract USDT paid by allocation wallets to depositors (uid 2, uid 42) | 770.02 |
| VTRU paid to depositors on Vitruveo (17 accounts) | 701,455 VTRU (no USDT value established) |

- Every ledger entry was replayed from the deployed rate code with **zero deviation**, so the recorded figures are the contract's own arithmetic.
- **Every `claim()` call reverts** ("Insufficient payout funds"). No on-chain function returns principal.
- **No public document says who, if anyone, assumes these obligations.** The announcement's "assets … under the Foundation's ownership" language does not mention liabilities.
- Whether recorded balances are legally owed, given the disclaimer's liability limits and the 50% Full-Exit fee, is a legal question outside this review.

**Classification:** recorded obligations of 252,137.94 USDT are unfunded on-chain (Verified fact). They are not addressed by any public acquisition statement (Verified fact). Whether the VTRU distribution is meant to settle them is Insufficient evidence.

---

## 5. Conclusions

1. **Announced, not evidenced as completed.** The acquisition was announced on 2026-07-01 as an intention. No public evidence shows an executed agreement, an incorporated acquirer, an IP assignment, or an assumption of liabilities.
2. **VTRU moved (Supported inference).** On 2026-10-21, 7,000,000 VTRU moved from a Vitruveo multisig titled "Treasury" to a new multisig titled "Yieldable Multi-Sig" co-controlled by two Yieldable Treasury signers. Of that, 2.5M was released and at least 701,450 VTRU reached 17 Yieldable depositors.
3. **No validator nodes (Insufficient evidence).** Nothing shows any of the three validator nodes being transferred.
4. **Contract control has not moved (Verified fact).** It remains with the original admin EOA, and the dormant hard-coded admin key is in use on Vitruveo.
5. **Recorded balances remain unfunded at the cutoff; no public assumption of liabilities located.** Customer balances of about 252k USDT remain unfunded; no public statement addresses them.

## 6. Evidence gaps
- The text of the July 2025 X post (blocked, HTTP 402) and any Discord/Telegram announcements (not public).
- Any written agreement, its parties, and the agreed VTRU amount.
- Identity of the signers of the "Treasury" and "Yieldable Multi-Sig" multisigs, of `0xb15d…`, `0x965e…` and `0x3711…`.
- VTRU market value at the transfer dates (the explorer publishes no price).
- Whether the depositors receiving VTRU were told it settles their Yieldable balances.

Supporting data: `evidence/pass2/vitruveo_*.json`, `vtru_distribution_965e.json`, `vitruveo_multisig_state.json`, `MutexWallet_impl_source.sol`, `CONTRACT_CONTROL_HISTORY.csv`, `CUSTOMER_BALANCE_RECONCILIATION.csv`.
