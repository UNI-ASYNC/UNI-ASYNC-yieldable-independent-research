# Address Relationships: Yieldable ⇄ Vitruveo / Vertical Foundation Products

> Public research edition. Earlier figures are superseded where specified in [third-pass corrections](FINAL_EVIDENCE_LIMITATIONS.md) and [publication notes](PUBLICATION_NOTES.md). Supporting evidence import is incomplete.

**Question (challenge item 2).** Do the Yieldable administrator, deployer, or Vitruveo-labelled treasury addresses appear in other Vitruveo, Sabong, Pretrend or associated contracts?

**Method.**
- **BNB Smart Chain:** archive RPC, Sourcify, and a complete trace of the admin EOA's 145 transactions.
- **Vitruveo chain (1490):** public Blockscout API `explorer.vitruveo.ai/api/v2`, plus `rpc.vitruveo.ai` for contract state.
- **Relationship test:** two addresses are "related" only when a recorded transaction, contract role or co-signature connects them.

**No human identity is assumed for any address.** Raw data is in `evidence/pass2/vitruveo_*.json` and `admin_bsc_created_contracts.json`.

## 1. Yieldable addresses on the Vitruveo chain

| Yieldable role (BSC) | Address | Vitruveo activity | Relationship found |
|---|---|---|---|
| Admin / deployer / upgrader | `0x2B4f…A347` | **None** (0 txs, no balance) | None |
| Dormant hard-coded admin (never transacted on BSC) | `0xE1B8…1555` | 4 txs (2026-01-16 → 01-27), 19.99 VTRU | Funded 20 VTRU by `0x984C…9237`. Created MutexWallet **"DemoTest"** `0x43B6…82D9` via the ecosystem `WalletFactory` (signers `0xE1B8…`, `0xABBA…dc59`, `0x984C…`; 2-of-3). Called `makeDemoRequest` on HOSTDemo proxy `0x89eB…739C` (created by ecosystem deployer `0xAC51…`) |
| `vitruveo-treasury` v2 | `0x1900…9093` | None | None on Vitruveo |
| `vitruveo-treasury` v1 Safe | `0x33Ad…7037` | None | None on Vitruveo (its BSC owners: see below) |
| Treasury Safe signer | `0xCB27…7Efbc` | 3 txs | Funded 200 VTRU by `0x984C…` (2026-11-04). **Signer of "Yieldable Multi-Sig"** `0x75c4…`; signed its 2.5M VTRU release |
| Treasury Safe signer | `0xD5e0…341B` | 2 txs | Funded 10 VTRU by `0xde1f…79Dc`. **Signer of "Yieldable Multi-Sig"**; executed the 2.5M VTRU release |
| Treasury Safe signers `0xA454…`, `0x13FA…`; ex-signers | — | None | — |
| Development allocation | `0xbacC…2a6E` | 2 txs; holds 1,992.63 VTRU | Sent 20 VTRU to `0xEA07…93cD` |
| Data allocation | `0xa722…FE5B` | 6 txs, 24 token transfers; holds 10,044.82 VTRU | Received 10,000 VTRU from `0x965e…` (the "Yieldable Multi-Sig" disbursement wallet). Migrated legacy VTX/VERSE NFTs into VIP (Pretrend-era validator token, contract `0x8db9…` by deployer `0xFEE06…`). Claims revenue share on `0x8e7c…`; received VIBE NFT and VITEX tokens |
| Operations, Investment, Support, Marketing | — | None | — |
| Original Vitruveo Safe owners (BSC) `0x6624…`, `0x1891…`, `0xd162…` | — | VIBE NFTs (2026-11-25); `0x1891…` migrated VTX→VIP and holds VTRO | Ecosystem participants |

## 2. Ecosystem contracts and their creators (Vitruveo)

| Contract / product | Address | Creator |
|---|---|---|
| PretrendMarkets (×2) | `0xa035…0dCA`, `0x285F…8FbD` | `0xAC51…6922` |
| VUSD proxy (named on Vertical Foundation news page) | `0xA173…6652` | `0xAC51…6922` |
| WalletFactory (Scope multisig wallets) | `0x352d…487fD` | `0xAC51…6922` |
| HOSTDemo proxy | `0x89eB…739C` | `0xAC51…6922` |
| VIBE, VTRU, CoreStake/CoreStakeV2, Vortex, VNSRegistrar | (see `vitruveo_related_actors.json`) | `0xAC51…6922` |
| VIP ("Vitruveo Inspired Pretrend") proxies | `0x8db9…d626`, `0x950C…99b7` | `0xFEE06…3281` (funded 191.5M VTRU by `0xFEE12…`) |
| BridgedUSDT (USDT bridge named on news page) | `0xB5D7…E6AE` | `0x4cF5…1b21` |
| Sabong Evolution (Hatchling, Permits NFT, Bridged SEVO) | `0x855B…`, `0xEF2f…`, `0x2A34…` | creator not exposed by explorer |
| "Treasury" MutexWallet (3-of-3, 38.5M VTRU) | `0xbd48…1BC3` | via WalletFactory |
| **"Yieldable Multi-Sig"** MutexWallet (3-of-4, 4.5M VTRU) | `0x75c4…75c4` | via WalletFactory, by `0xb15d…406F` |

**None of these contracts was created by, or names as admin, any Yieldable BSC admin, deployer or allocation address** (Verified fact for the contracts listed). On BSC, the bridged VTRU token `0xb085…4955` was deployed in 2024 by `0x8cc8…0E0a`, and no Yieldable address holds a role on it.

## 3. Yieldable admin's own BSC deployments
All 55 contracts created by `0x2B4f…` are Yieldable-family or unverified:

| Type | Count |
|---|---:|
| Yieldable | 13 |
| ERC1967 proxies | 10 |
| YYYY | 9 |
| test_Yieldable | 7 |
| YieldableNFT | 6 |
| test_YieldableSplitter | 3 |
| YieldableYES | 2 |
| YieldableSplitter | 1 |
| Unverified | 4 |

No Vitruveo product contract was found among them (Verified fact).

## 4. Relationship map (recorded links only)

```
Vitruveo "Treasury" MutexWallet 0xbd48 (3-of-3) --25,000,000 VTRU--> 0x8D82 --7,000,000--> 0xb15d
0xb15d --creates & funds 6,999,990--> "Yieldable Multi-Sig" 0x75c4 [signers: 0xb15d, 0xCB27*, 0xD5e0*, 0x3711]
"Yieldable Multi-Sig" --2,500,000 (signed by 0xCB27*, 0xD5e0*)--> 0x965e --> 17 Yieldable depositors (701,450),
                                                                         revenue-share 0x8e7c (500,000),
                                                                         Data wallet 0xa722 (10,000), 23 others
0x984C --20 VTRU--> 0xE1B8 (dormant Yieldable admin)      0x984C --200 VTRU--> 0xCB27* (Treasury signer)
"DemoTest" MutexWallet 0x43B6 [signers: 0xE1B8, 0xABBA, 0x984C] --5 VTRU--> Yieldable depositor uid 5
0xABBA --250 VTRU--> 0xAC51 (ecosystem deployer);   0xABBA <--2.391514 USDT (BSC, 2026-01-14, tx 0x2b4b1efb...)-- Yieldable Development wallet 0xbacC
0xABBA --50 VTRU (2026-01-16 19:33)--> 0x984C --createWallet (19:44)--> ... ; DemoTest 0x43B6 created by 0xE1B8 (20:27)
0x220e (BSC) --6 x 0.01 USDT--> Yieldable vault;   0x220e --BNB--> original Vitruveo Safe 0x33Ad
* = current signer of Yieldable's BSC Treasury Safe 0x0Baf
```

## 5. Findings
1. **Verified fact.** Two current Yieldable Treasury Safe signers are also signers of a Vitruveo multisig titled "Yieldable Multi-Sig". It was funded from a Vitruveo "Treasury" multisig and created through the Vertical Foundation ecosystem's `WalletFactory`.
2. **Verified fact.** The dormant Yieldable admin key `0xE1B8…` (never used on BSC) is used on Vitruveo, in a multisig with `0x984C…` and `0xABBA…`. `0x984C…` also funded a Yieldable Treasury signer. `0xABBA…` paid VTRU to the ecosystem deployer and, two days before the DemoTest wallet was set up, received 2.391514 USDT on BSC from the **Yieldable Development allocation wallet** (tx `0x2b4b1efb9a619f7f4bde3d34a1eebdac7352a099c4889031c64b53fa2d412e73`). This is a recorded transaction chain linking the developer-compensation wallet, `0xABBA…`, and the dormant admin key's multisig. It is not evidence of common ownership.
3. **Verified fact (negative).** The active Yieldable admin/deployer `0x2B4f…` and the `vitruveo-treasury` wallets have **no** Vitruveo-chain activity and no role in any Vitruveo, Pretrend, Sabong, VUSD or bridge contract examined.
4. **Supported inference.** Operational links between Yieldable's treasury signers and Vitruveo ecosystem infrastructure existed by October–November 2026, consistent with the announced integration.
5. **Insufficient evidence.** Whether any of these addresses are held by the same person or by named individuals. Shared funding and co-signing show coordination between keys, not identity.
