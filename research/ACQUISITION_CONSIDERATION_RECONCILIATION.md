# Acquisition Consideration Reconciliation

> Public research edition. Read [third-pass corrections](FINAL_EVIDENCE_LIMITATIONS.md) and [publication notes](PUBLICATION_NOTES.md) for superseding findings and limitations. Supporting files are being imported; this release is not yet complete.

**Scope:** challenge items 4–10 (third pass). Companion files:
- `TREASURY_AUTHORIZATION_REPORT.md` (origin and approvals);
- `VTRU_DISTRIBUTION_LEDGER.csv` (every VTRU movement, in wei, with hashes, blocks, fees and approvals);
- `CUSTOMER_SETTLEMENT_MATRIX.csv` (one row per depositor).

**Data:** Vitruveo chain via public Blockscout and RPC; BSC via public archive RPC; prices via the public GeckoTerminal API (`evidence/pass3/price/`).

Contradictory evidence is kept side by side. No intent is inferred.

## 1. The 2,500,000 VTRU released from the "Yieldable Multi-Sig" (Verified fact; reconciled to the wei)

**Multisig `0x75c4…75c4`:** received 6,999,989.999999999068677425 VTRU and released 2,500,000 (2026-11-04 05:50:59, block 5,297,599, approved by `0xb15d…`, `0xCB27…`, `0xD5e0…`). It holds **4,499,990 VTRU**. That is its only release, with no other inflows; the event log shows one created, three signed and one executed transaction.

**Disbursement wallet `0x965e…8F22`:**

| | VTRU |
|---|---:|
| Received (only receipt ever) | 2,500,000.000000000226 |
| Sent to 42 recipients (75 transactions, 2026-11-04 → 2026-12-12, none failed) | 1,786,460.000000000000 |
| Transaction fees | 0.001628480010811 |
| Balance at cut-off | 713,539.998371520216 |
| **Difference** | **0 wei** |

| Recipient group | Recipients | VTRU | Share of 2.5M |
|---|---:|---:|---:|
| Yieldable depositors | 17 | 701,450 | 28.06% |
| Revenue-share proxy `0x8e7c…5a8a` (plain transfer, 2026-11-07, tx `0x3917cdd8…4230`; no beneficiary data) | 1 | 500,000 | 20.00% |
| Yieldable Data allocation wallet `0xa722…` | 1 | 10,000 | 0.40% |
| Unidentified addresses | 23 | 575,010 | 23.00% |
| Still held by `0x965e…` | — | 713,539.998 | 28.54% |

## 2. Reconciling "17 depositors" with "18 depositors" (Verified fact)
All 71 depositor addresses, plus the two pre-migration addresses, were scanned for every incoming VTRU transfer on Vitruveo (`evidence/pass3/depositor_vitruveo_scan.json`).

| Source | Depositors | VTRU | Classification |
|---|---:|---:|---|
| `0x965e…` (from the Yieldable Multi-Sig) | **17** | **701,450** | Yieldable-linked |
| "DemoTest" multisig `0x43B6…` (signers include Yieldable's dormant admin key) → uid 5 | **1** | **5** | Yieldable-linked |
| **Yieldable-linked total** | **18** | **701,455** | |
| Ecosystem distributor `0x221a…` → uid 3, 33, 69 (31,436 each; one of 25 identical payments on 2026-10-17, funded by the Vitruveo "Operations" multisig) | 3 | 94,308 | **Not Yieldable-specific.** Only 3 of 25 recipients are depositors. uid 33 and uid 69 appear in the on-chain legacy-validator lists (Supported inference: legacy-validator payout) |
| Staking (CoreStakeV2), revenue share, Pretrend prizes, peer transfers | many | various | Ordinary ecosystem activity, unrelated to Yieldable |

**"17" counts depositors paid by `0x965e…`; "18" adds uid 5's 5 VTRU from the DemoTest multisig.** No other Yieldable-linked VTRU receipt exists for any depositor.

## 3. Per-depositor comparison (summary of CUSTOMER_SETTLEMENT_MATRIX.csv)

| | 18 VTRU recipients | All 71 depositors |
|---|---:|---:|
| USDT deposited | — | 157,589.89 |
| Recorded claims (balance + accrued) | 155,864.60 | 252,137.94 |
| Yieldable-linked VTRU | 701,455 | 701,455 |
| Nominal USD value at receipt date (bridged-VTRU USDC pool close) | **≈ $1,006** | ≈ $1,006 |
| Nominal value as % of recorded claims | 0.65% (range 0.075% to 69%) | 0.40% |
| Documented settlement acceptance | **none found** | none found |
| Vault ledger reduced by any settlement | **no** | no |

- **Amounts are flat, not pro rata.** 11 accounts received 50,000, 3 received 10,000, uid 25 received 10,010, uid 3 received 61,000, uid 15 received 50,440, and uid 5 received 5 (sum 701,455). Recorded claims of those accounts range from 143.90 to 97,441.79 USDT.
- **No acceptance mechanism exists.** There is no on-chain signature, claim transaction or ledger change by which a depositor accepted VTRU in settlement, and no public statement offers terms.

## 4. VTRU price and liquidity (nominal ≠ realisable)
**Venue.** No VTRU market price is published by the Vitruveo explorer, and CoinGecko's search returned no VTRU listing. The only public price series found is from PancakeSwap pools of **bridged VTRU on BSC** (`0xb085…4955`), via GeckoTerminal.

| Date | Event | Close (USDC 1% pool) | Nominal value of amount | Quote-side liquidity in BSC pools (archive `balanceOf`) |
|---|---|---:|---:|---|
| 2026-10-21 | 7,000,000 to Yieldable Multi-Sig | $0.0021012 | $14,708.65 | ≈ 808 USDC + 57 USDT + 0.36 WBNB (+ VTRU/PHNX pool) |
| 2026-11-04 | 2,500,000 released | $0.0014165 (11-03; no trade on 11-04) | $3,541.19 | ≈ 163 USDC + 44 USDT + 0.36 WBNB |
| 2026-11-04 → 12-12 | 701,455 to 18 depositors | $0.00088–0.00187 by date | ≈ $1,006 total | ≈ 160–165 USDC + 43–53 USDT |
| 2026-12-12 | 4,499,990 remain in multisig | $0.0011206 | $5,042.90 | ≈ 156 USDC + 42.5 USDT + 0.36 WBNB |

Trading volume over 2026-10-07 → 11-04 was **about $792 (USDC pool), $790 (USDT pool) and $2,046 (PHNX pool) in total**. Selling more than a few hundred thousand VTRU on these pools would have exhausted the quote side.

**Realisable proceeds were therefore a small fraction of nominal value** (Supported inference): on BSC, likely hundreds to low thousands of USD for the whole 7M at the time. Vitruveo-native DEX liquidity and any off-chain OTC or exchange market were **not** established.

## 5. Validator nodes (challenge item 9)

| Search | Result |
|---|---|
| Validator, node or slot contracts on the Vitruveo explorer (search "Node", "Validator", "Slot", "Legacy") | None named. The Foundation's validators page loads slot data that could not be tied to a public contract |
| Legacy-validator lists set on-chain by `0xFEE06…` (12 `setLegacyValidators` calls, 2026-06-28/29, about 378 addresses) | **No Yieldable entity address.** Depositors uid 33, 38 and 69 are listed in their own right |
| VIP / VIBE / staking holdings of the Yieldable Multi-Sig, its signers, `0x965e…`, `0xE1B8…`, the admin and Treasury addresses | **None.** The Data wallet holds VIP #91 and VIBE #43241, obtained by migrating its *own* earlier VTX/VERSE NFTs on 2026-07-03 |
| Three CoreStakeV2 contracts created 2026-10-21 by `0xAC51…` | No transactions after creation; no link to Yieldable |
| Archived validators page (2026-08-09) | Nodes are *purchased* (Basic $100, Super $200, Hyper $3,000; one per wallet) with VTRU rewards. No reservation for Yieldable |

**Classification:** Insufficient evidence that any validator node, reservation or entitlement was transferred to Yieldable.

## 6. The July 2025 announcement (challenge item 10)

| Attribute | Finding |
|---|---|
| Location | X post `https://x.com/VividaPhotoPC/status/1948861343685378494` ("Vitruveo Spotlight S7E7"). Search engines describe the account as a third-party community recap account |
| Date | **2025-07-25 21:42:07 UTC**, decoded from the post ID (X snowflake: `(id >> 22) + 1288834974657` ms). Reproducible |
| Text | Retrievable only as search-index excerpts: "the partnership with Yieldable, a decentralized finance (DeFi) protocol"; "Yieldable offers up to 0.5% daily rewards in USDT — equivalent to 182.5% APY"; "**25% of funds go back to support Vitruveo's growth**, making it a key sustainability tool for the ecosystem" |
| Authentication | **Not authenticated.** X returns HTTP 402 to automated access. No Wayback capture was found. Third-party mirror services were not used, because they would circumvent the platform's access restriction |
| Consistency with chain | **Consistent.** The Splitter allocated 25% of each deposit to `vitruveo-treasury` from 2025-08-09 (initialised two weeks after this post) until 2025-08-19 |
| Classification | The statement is an **unverified secondary report** of a Vitruveo Spotlight broadcast; the 25% allocation itself is a **Verified fact** on-chain |

## 7. What did the 7,000,000 VTRU represent? (challenge item 7)

| Hypothesis | Supporting evidence | Contradicting or limiting evidence | Assessment |
|---|---|---|---|
| **Acquisition consideration** | The announcement says Yieldable "receives an agreed-upon allocation of VTRU". The recipient multisig is titled "Yieldable Multi-Sig" and co-controlled by two Yieldable Treasury signers. It was funded from a Vitruveo "Treasury" multisig, after the announcement, in one coordinated sequence | No memo, agreement or stated amount. Yieldable has no identified legal entity; the Foundation was not incorporated at announcement. The multisig's creator and fourth signer are not Yieldable-linked addresses. The announced validator nodes were not observed. Contract control and assets did not move to the Foundation | **Most consistent with the evidence (Supported inference); not established** |
| **Customer compensation** | 701,455 VTRU (28% of the release) reached 18 depositors. One release was signed by Yieldable signers. A depositor's address supplied gas to a signer | Flat amounts unrelated to claims; nominal ≈ 0.4% of total recorded claims; 25 of 42 recipients are not depositors; 500,000 to a revenue-share contract; 4.5M still unreleased; no acceptance; ledger unchanged | **Partial use for depositors is a Verified fact.** That the transfer *as a whole* was compensation is **not supported** |
| **Asset purchase** | The announcement frames VTRU as consideration "for the transfer" of assets, IP, contracts and brand | No transfer of any asset, admin role, treasury funds or infrastructure was observed (CONTRACT_CONTROL_HISTORY.md) | **Insufficient evidence** |
| **Rescue arrangement** | — | No USDT or other value entered the Yieldable vault; claims still revert; vault holds 0.58 USDT | **Contradicted** as a rescue of the vault on-chain |
| **Ecosystem funding / other** | 500,000 VTRU went to a revenue-share contract; `0x8D82…` kept 20.19M of the 27.7M it received from "Treasury" | — | **Possible for part of the flow; Insufficient evidence** |

## 8. Bottom line
- **Verified facts:**
  - 7,000,000 VTRU moved to a "Yieldable Multi-Sig" on 2026-10-21.
  - 2,500,000 was released on 2026-11-04 and is reconciled to the wei.
  - 701,455 VTRU reached 18 depositors in flat amounts, nominally worth about $1,006, against recorded claims of $155,865 for those depositors.
  - 4,499,990 VTRU remain in the multisig and 713,540 with the disbursement wallet.
- **Supported inferences:**
  - The transfer is most consistent with the announced acquisition consideration.
  - Realisable value was far below the roughly $14,700 nominal value, given liquidity of about $1,000 or less.
- **Insufficient evidence:**
  - the agreed terms, the purpose of each tranche, any depositor's acceptance of VTRU as settlement;
  - any validator-node transfer.
