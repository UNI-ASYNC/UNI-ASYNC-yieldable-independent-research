# Source-to-Bytecode Verification

> Public research edition. Earlier figures are superseded where specified in [third-pass corrections](FINAL_EVIDENCE_LIMITATIONS.md) and [publication notes](PUBLICATION_NOTES.md). Supporting evidence import is incomplete.

Evidence cut-off: block 138,971,702 (2026-12-12 19:40 UTC). Bytecode was read directly from BNB Smart Chain (`eth_getCode`). Historical state came from archive `eth_getStorageAt`, `eth_call` and `eth_getCode` calls. Sources were downloaded from Sourcify. All compilation was done locally using the official `solc-windows-amd64-v0.8.17+commit.8df45f5f.exe`, whose SHA-256 `7615e019…5c69` matches binaries.soliditylang.org.

## 1. Architecture (Verified fact)

```
 user ──deposit(amount)/depositReferred(amount,code)──▶ Vault proxy 0x0d25…cF14  (ERC-1967, UUPS)
                                                          │ delegatecall → current impl 0x336e…d886
                                                          │ transferFrom(user → vault, amount)
                                                          │ approve(Splitter, amount)
                                                          ▼
                                 Splitter proxy 0x740e…5aa9 → impl 0x82ad…7ed5 (YieldableSplitter)
                                   transferFrom(vault → referrer, 5%)      [first deposit only, if referred]
                                   transferFrom(vault → 8 recipients, 83%) [see WALLET_REGISTRY.csv]
                                                          │
 Vault keeps the remainder (17% of unreferred deposits, 12% of referred first deposits)
 user ──claim()──▶ Vault pays (accrued interest − stability fee) from its own USDT balance
 Vault ──mint()──▶ YES NFT proxy 0xbc4e…8e07 (vault holds COMMERCE_ROLE)
```

- The vault, splitter and YES NFT are all UUPS proxies created by EOA `0x2B4fCc7a2b80ac4C0093C56F0Bd3023E3078A347`. The proxy runtimes are identical, standard 170-byte OpenZeppelin `ERC1967Proxy` code (SHA-256 `c85d18dc…f6db`). The ERC-1967 admin slot is empty in all three. Upgrade authority sits in each implementation's `_authorizeUpgrade`, gated by `onlyRole(UPGRADER_ROLE)`.
- No timelock, governor or multisig sits between the admin EOA and these contracts (see PRIVILEGED_CONTROL_MATRIX.csv).

## 2. Creation transactions

| Contract | Creation tx | Block | UTC | Deployer |
|---|---|---|---|---|
| Splitter impl | `0xdc9ace0bcb56492591d804d0f07c7e22ad00a8188f5a5e24e9c103fbfd8e57af` | 56,974,612 | 2025-08-09 08:43:50 | `0x2B4f…A347` |
| Splitter proxy | `0x1b76d400e67ca95ef76e2b429ac7659ee9dd86cca813b372f0baf62f9b426d94` | 56,974,616 | 2025-08-09 08:43:53 | `0x2B4f…A347` |
| Vault proxy | `0x239a2a55c3e5f83c3c65b090687bb32cd8907d784b9090f871b7b42080f54620` | 56,974,764 | 2025-08-09 08:45:44 | `0x2B4f…A347` |
| YES proxy | `0x55f551f65d54674d5bc917ef156a97ffa9cf76a2306db801bc0a09509c2952f0` | 59,844,683 | 2025-09-03 06:46:35 | `0x2B4f…A347` |
| YES impl (current) | `0x4c598b01f1b0049f7d6cac924c0a618fa38a112f5650f52b522a19f6850b8c73` | 59,845,171 | 2025-09-03 | `0x2B4f…A347` |
| Treasury Safe | `0xe9224bd43e133deb0cf4e5e4ac9c5b3f02ea3789de796198c1b199522136972a` | 49,637,493 | 2025-05-14 05:11:15 | `0x13FA…02D9` (Safe factory call) |
| Original Vitruveo Safe | `0x8da1231b80b4b0ee5500811546166bcab582da7a0604b7cf8e27203769c67455` | 50,642,266 | 2025-05-31 16:00:43 | `0x123b…9BdE` |

Each proxy was initialised in its constructor transaction. Its logs contain `Upgraded`, three `RoleGranted` and `Initialized` events, which I've treated as one constructor-plus-initialize call.

## 3. Vault implementation history and classification

The ERC-1967 implementation slot was bisected across every block from creation to the cut-off. All 15 changes were then confirmed by an `Upgraded` event and an `upgradeTo` (`0x3659cfe6`) transaction sent by `0x2B4f…A347`. Method: change-point detection. It would miss a value that changed and then reverted between two samples, but every detected change was confirmed by its transaction.

| v | Implementation | Activated (UTC) | Upgrade tx | Runtime bytes | Sourcify | Local recompilation | Classification | Functional change vs previous |
|---|---|---|---|---|---|---|---|---|
| 1 | `0x05db092f…e942` | 2025-08-09 08:45 | (constructor) `0x239a2a55…4620` | 13,786 | exact | identical | **Exact match** | Initial: 0.50%/day tier-1, fee 30/20/10/0 |
| 2 | `0x519acfb5…45e5` | 2025-08-20 06:44 | `0xd81a8c7b…0020` | 14,278 | exact | identical | **Exact match** | **Adds `adminWithdraw(account, amount)`** (admin can transfer any vault USDT) |
| 3 | `0xd976ad71…c759` | 2025-08-20 19:37 | `0x66242435…c084` | 13,786 | exact | identical | **Exact match** | Removes `adminWithdraw` (≈12 h 52 m exposure) |
| 4 | `0xf7e26ebf…e2b0` | 2025-08-26 06:28 | `0xce7ecba3…ed17` | 14,454 | exact | identical | **Exact match** | Adds OG-NFT mint on first deposit (`0x4D52…A6BC`), `setOgNftParams` |
| 5 | `0xa7112c51…45be` | 2025-09-03 06:47 | `0x3d4b750c…54df` | 14,454 | exact | identical | **Exact match** | Switches NFT to YES `0xbc4e…8e07` |
| 6 | `0x6c2d376f…6721` | 2025-09-23 02:30 | `0xd3cf37a6…539c` | 15,193 | partial | identical* | **Explainable difference** | Referral paid on first deposit only; `cleanupReferrals` |
| 7 | `0x9c95ab73…c001` | 2025-09-23 06:26 | `0x319a7dcf…a144` | 15,193 | partial | identical* | **Explainable difference** | Same source as v6 (redeploy) |
| 8 | `0xbdca0d31…8acd` | 2025-10-01 23:35 | `0x32bff17d…1710` | 15,341 | partial | identical* | **Explainable difference** | Referral storage v2; removes `cleanupReferrals` |
| 9 | `0xe9f39a3d…0588` | 2025-10-29 04:03 | `0xb119c585…bd91` | 15,373 | partial | identical* | **Explainable difference** | **Adds 40% week-1 fee**; re-bands rate tiers |
| 10 | `0x630cb31d…4196` | 2026-01-07 00:41 | `0xb6d62de7…037a` | 15,518 | partial | identical* | **Explainable difference** | Minimum deposit becomes balance-scaled function (buggy) |
| 11 | `0x2848025a…991b` | 2026-01-07 00:49 | `0x28ea2a14…7bbe` | 15,530 | partial | identical* | **Explainable difference** | Fixes v10 minimum (floor 200 USDT) |
| 12 | `0xf8777fe5…7494` | 2026-02-06 17:31 | `0x7ff83136…d5f1` | 15,390 | **not verified** | **reproduced (second pass)** from v11 source with `getInterestRatePerSecond` returning a flat 2894 | **Explainable difference (reconstructed by this review)** | **Flat 0.25%/day for all balances.** Live ≈90 min; no user deposits or claims in that window; reverted by v13 (= v11 source) |
| 13 | `0x691eaafc…68f9` | 2026-02-06 19:01 | `0x355c3340…2125` | 15,530 | partial | identical* | **Explainable difference** | Same source as v11 |
| 14 | `0x2a12ef96…ce8c` | 2026-02-26 06:15 | `0xaceb8f41…f5af2` | 17,245 | partial | identical* | **Explainable difference** | **Adds `migrate(old, new)`** (admin reassigns a user's position) |
| 15 | `0x6950a9a4…777c` | 2026-03-02 20:29 | `0xa3c1e208…f5cb` | 17,245 | **not verified** | **reproduced** from v14 source with all six rate tiers halved | **Explainable difference (reconstructed by this review)** | **Interest rates halved** (tier-1 0.50% → 0.25%/day) |
| 16 (current) | `0x336e45fe…d886` | 2026-03-26 18:06 | `0x08d571d4…de40` | 17,145 | **not verified** | **reproduced** from v14 source with `getInterestRatePerSecond` returning a flat 579 | **Explainable difference (reconstructed by this review)** | **Flat 0.05%/day for all balances** (90% below advertised tier-1) |

\* "identical" means the locally compiled runtime equals the on-chain runtime byte-for-byte, once two things are masked:

1. **The CBOR metadata tail.** This explains why Sourcify reports a "partial" match: the published flattened file's metadata hash differs, but the executable code is identical.
2. **The UUPS `__self` immutable.** This is the implementation's own address, written into code at deploy time.

Both maskings are explainable differences. Script: `scripts/compile_compare.py`.

**Reproducible technical finding (v15, v16).** The two rate-cutting implementations were never published. Two things establish exactly what they contain:

- **v15:** an instruction-level diff against v14 shows only 11 differing instructions. Five are the `__self` immutable. The other six are the PUSH2 rate constants 5787/5208/4630/4051/3472/2894, changed to 2894/2604/2315/2026/1736/1447.
- **v16:** recompiling the v14 source with the patch `uint256 baseAmount = balance / DECIMALS; return 579;` gives a runtime identical to on-chain `0x336e…`. Other syntactic variants did not match.

The reconstructed sources are stored as `evidence/contracts/reconstructed/*_RECONSTRUCTED.sol`, with a header stating that they are reconstructions.

Accrual rates observed from archive `eth_call getInterestRatePerSecond(1e18)`:

| Block | UTC | Rate (×10⁻¹¹/s) | Daily rate |
|---|---|---:|---:|
| 56,974,764 | 2025-08-09 | 5787 | 0.50% |
| 84,305,077 | 2026-03-02 | 2894 | 0.25% |
| 88,887,818 → present | 2026-03-26 | 579 | 0.05% |

This independently matches user-level ledger data. For example, user 2's balance grew 340 → 489.7166 USDT over 1.0098 days plus a 148 USDT deposit, which implies 0.50%/day.

## 4. Other contracts

| Contract | Classification | Notes |
|---|---|---|
| Splitter impl `0x82ad…7ed5` | **Exact match** (Sourcify exact; local recompilation identical) | Never upgraded (implementation slot unchanged since creation) |
| YES impl v1 `0x9e22…e7d7` | **Exact match** (Sourcify) | Replaced after 497 blocks by v2 |
| YES impl v2 `0xDedeC5…e066` | **Exact match** (Sourcify exact; local recompilation identical) | Current |
| Proxies (vault, splitter, YES) | **Explainable difference** | Sourcify's "partial match" is against a generic ERC-1967 proxy source. The runtime is the standard OZ proxy, so it carries no project-specific logic |
| Treasury Safe and Vitruveo Safe | **Exact match** to canonical Safe proxies / singletons | Owner configuration verified via `getOwners`/`getThreshold` and the Safe Transaction Service |
| Data wallet `0xa722…` | n/a (EOA with EIP-7702 delegation) | Delegate `EIP7702StatelessDeleGator` is an exact Sourcify match (MetaMask framework) |
| Monitor-listed EOAs (Operations, Developer, Marketing, Investments, Support, vitruveo-treasury V2) | n/a | No code (plain EOAs) |

## 5. Differences between published source and deployed behaviour

1. **The current behaviour is not published.** Since 2026-03-02 the vault has run unverified code (v15, then v16). This review authenticated both by reconstruction. The only economic change in each is the interest rate (Reproducible technical finding).
2. **The published documentation diverges from the deployed code.** The 2026-04-22 whitepaper and FAQ still advertise "up to 0.50% daily" with tiered bands. Since 2026-03-26 the code pays a flat 0.05%/day (Verified fact). See WHITEPAPER_COMPLIANCE.md for the full comparison.
3. **`adminWithdraw` existed in deployed code** from 2025-08-20 06:44 to 19:37 UTC. A balance reconciliation for that window is reported in FINANCIAL_RECONCILIATION.md.
4. **Compiler settings:** all Yieldable implementations use solc 0.8.17+commit.8df45f5f, optimizer enabled with 200 runs, and default EVM version (london for 0.8.17). No linked libraries. The constructors take no arguments; initialisation is via proxy constructor calldata.

## 6. Other contracts deployed by the admin EOA (Verified fact)

The admin EOA `0x2B4f…A347` sent 145 transactions between 2025-05-20 and 2026-05-15, all traced by nonce bisection (`evidence/chain/eoa/AdminDeployer.json`):

- **55 contract creations.**
- **Upgrades and administration** of Vault, Splitter and YES: 15 vault `upgradeTo` calls, 6 `setMinimumDeposit` calls, 2 `migrate` calls, 4 `setOgNftParams` calls, Splitter distribution updates, and one `grantRole(YIELDABLE_ROLE → Vault)` on the Splitter (tx `0x2cfc4095…788e`).
- **Mainnet test deployments**, which Sourcify names `test_Yieldable` (`0x80e0…7e6c`) and `test_YieldableSplitter` (`0x95d1…68e5`, `0x0757…5748`).
- **Experimental and NFT contracts:** `YYYY` (`0x11d8…bb6a`) and `YieldableNFT` (`0x4d52…A6BC`, `0xe62d…8b3a`, `0xc349…b53f`). See CONTRACT_INVENTORY.csv rows T01–T07.

The test vault holds 3.63 USDT and is the source of the 19.26 USDT received by the Treasury Safe.

**The admin EOA never transferred USDT or any other token.** Its only value transfers were 0.004 BNB of dust. It was used solely to deploy and administer contracts.

## 7. Second pass: exact matches versus normalised matches

Each verified implementation was recompiled with the hash-verified solc 0.8.17. The **true immutable value** was then written into the compiled code: UUPS `__self`, which equals the implementation's own address in every case, checked byte by byte. Finally, the **entire** runtime was compared, metadata included (`scripts/exactness.py`, `evidence/pass2/bytecode_exactness.json`).

| Class | Contracts | Meaning |
|---|---|---|
| **Byte-exact** (whole runtime identical, including CBOR metadata, once the deterministic self-address immutable is inserted) | Vault v1 `0x05db…`, v2 `0x519a…`, v3 `0xd976…`, v4 `0xf7e2…`, v5 `0xa711…`; Splitter impl `0x82ad…`; YES impl `0xDede…`. (YES v1 `0x9e22…`: Sourcify exact match, not recompiled here) | Published source and settings reproduce the deployed code exactly |
| **Executable-identical; metadata hash differs** (normalisation of the CBOR tail required) | Vault v6 `0x6c2d…`, v7 `0x9c95…`, v8 `0xbdca…`, v9 `0xe9f3…`, v10 `0x630c…`, v11 `0x2848…`, v13 `0x691e…`, v14 `0x2a12…` | Every executable instruction matches; only the embedded metadata hash differs. Typical when the published file is a flattened copy whose bytes differ from the original (comments or whitespace). No behavioural difference |
| **Reconstructed; executable-identical; metadata not reproducible** | Vault v12 `0xf877…` (flat 2894), v15 `0x6950…` (halved tiers), v16 `0x336e…` (flat 579) | Source never published. This review's patched source reproduces every executable byte. The metadata cannot be reproduced without the developer's exact original file |
| Generic proxies | Vault, Splitter, YES proxies | Standard OZ ERC-1967 runtime; Sourcify partial match against a generic source |

**All 16 historical vault implementations are now authenticated.** No implementation is unverifiable and no mismatch was found.
