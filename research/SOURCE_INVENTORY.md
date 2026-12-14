# Source Inventory — Yieldable

> Public research edition. Earlier figures are superseded where specified in [third-pass corrections](FINAL_EVIDENCE_LIMITATIONS.md) and [publication notes](PUBLICATION_NOTES.md). Supporting evidence import is incomplete.

Evidence cut-off: BNB Smart Chain block 138,971,702 (2026-12-12 19:40 UTC). All retrieval was read-only.

Classification key used throughout this review: **Verified fact** · **Reproducible technical finding** · **Supported inference** · **Unverified allegation** · **Contradicted allegation** · **Insufficient evidence**.

## 1. Summary

| Component | Public source located? | Licence | Relationship to deployed product |
|---|---|---|---|
| Vault (`Yieldable`, UUPS proxy `0x0d25…cF14`) | 13 of 16 historical implementations verified on Sourcify; **current implementation and the one before it unverified** | `SPDX-License-Identifier: MIT` header in the verified sources | Verified fact: same deployer, proxy and storage layout (see SOURCE_BYTECODE_VERIFICATION.md) |
| Splitter (`YieldableSplitter`, proxy `0x740e…5aa9`) | Yes: exact match, never upgraded | MIT header | Verified fact |
| YES NFT (`YieldableYES`, proxy `0xbc4e…8e07`) | Current implementation exact match; first implementation (live 9 blocks) also exact match | MIT header | Verified fact |
| Front end / web app (`yieldablewebsite`) | **No.** Referenced only as an unresolvable git submodule | Unknown | Insufficient evidence |
| Back end / API / database | **No** | Unknown | Insufficient evidence |
| Transaction monitor (`CryptoFNK/yieldable-api-clean`) | Yes | **None declared** | Third-party/community monitoring tool, **not** the financial application |
| `yieldable/yieldable-tokens` (`YLD.sol`, 2021–22) | Yes | **None declared** | Earlier, separate code lineage; no deployment of it was identified |

**Conclusion (Supported inference):** the complete product cannot be independently built or operated from public sources. The on-chain contracts are mostly reproducible, but the user interface, any back end, and the source of the two most recent vault implementations are not public.

## 2. GitHub repositories

### 2.1 `CryptoFNK/yieldable-api-clean`
- Created 2025-09-21 21:06 UTC. The owner account `CryptoFNK` was created the same day at 20:39 UTC. One commit, `516bb43bc2b648f8a9a23bdda47acab4483d00eb`, "Initial commit - Clean repository", author `Cryptofunkmaster (public upstream commit metadata)`. No branches other than `main`, no tags, no releases, no forks.
- **Nature: a monitor, not the product.** `yieldable_monitor.py` polls USDT `Transfer` events for nine addresses and posts Discord embeds. `prompt.txt` (in Dutch) is the specification the author gave for the monitor. It includes a sample deposit (`0xcfab2886…039c`) showing the 100 → 18/20/20/12/5/5/2/1 split. `yieldable_sentiment/` is a Discord sentiment bot and also holds two Yieldable PDFs (a whitepaper dated 2025-08-31 and a pitch deck).
- **The addresses it names are labels supplied by the monitor's author.** They were checked against the Splitter's on-chain `getAllDistributions()` output, which also gives each address its on-chain label:

  | Monitor label | On-chain Splitter label |
  |---|---|
  | "Finance Wallet (V2)" (README: "VGC Wallet (V2)") | `vitruveo-treasury` |
  | "Investments" | `investment` |
  | "Support" | `support` |

  The brief's "Finance V2" is therefore the `vitruveo-treasury` recipient.
- `vercel.json` routes all traffic to `yieldablewebsite/server.js`. That suggests the author once had a Node server in the submodule.
- **Missing submodule.** The tree holds a gitlink (`mode 160000`) `yieldablewebsite` → `3e7de51febd4a0afef0d3f1a809786bd8077c720`. There is **no `.gitmodules` file**, so the submodule's remote URL was never published.
  - The commit is absent from all three listed repositories (GitHub API returns 422 or 409).
  - GitHub commit search by that hash returns 0 results.
  - Repository and code searches for `yieldablewebsite`, `YieldableSplitter`, the vault address and the admin address return nothing relevant.
  - Classification: **Insufficient evidence.** The submodule probably sits in a private or deleted repository. Whether it is the official Yieldable front end or the monitor author's own site cannot be determined.
- The `.env.example` lists only Discord and BscScan placeholders. No secrets are committed.

### 2.2 `CryptoFNK/yieldableapi`
- Created 2025-09-21 21:00 UTC. **Empty repository** (GitHub returns HTTP 409, "Git Repository is empty"). It contains nothing to analyse.

### 2.3 `yieldable/yieldable-tokens`
- Owner account `yieldable` created 2021-11-12. Three commits by `Yieldable Tech (public upstream commit metadata)`:

  | Commit | Date (UTC) | Message |
  |---|---|---|
  | `0fa3d966` | 2021-11-14 | initial commit |
  | `b42463fa` | 2022-01-28 | more options in the token constructor |
  | `8183bf2c` | 2022-02-10 | file renamed |

- Content is a single file, `YLD.sol` (solc 0.8.0). It is an ERC-20 with an owner and manager, a global `lockToken`, per-address `lockAddress` (blacklist), and manager-controlled `stakeOnAddress` / `removeStake`.
- **No licence and no copyright notice.**
- Relationship to the 2025 product: same brand and domain (`yieldable.io`), but different code, compiler and era. No deployment of this token was identified in this review (Insufficient evidence). It has no bearing on the 2025 vault's financial behaviour.

## 3. Verified on-chain source (Sourcify, chain 56)

| Contract | Address | Sourcify | Compiler | Contract name |
|---|---|---|---|---|
| Splitter implementation | `0x82adDDB761F775750F9e9b95F7779F3D6fcD7ed5` | exact (creation + runtime) | 0.8.17, opt 200 | `contracts/YieldableSplitter.sol:YieldableSplitter` |
| YES implementation (current) | `0xDedeC5E7609dBe626065B3cF3861eC5B7DdAe066` | exact | 0.8.17, opt 200 | `YieldableYES` |
| YES implementation (initial) | `0x9e22918fb57a951d4b79c529d3ca6fdc1244e7d7` | exact | 0.8.17 | `YieldableYES` |
| Vault implementations 1–5 | see SOURCE_BYTECODE_VERIFICATION.md | exact | 0.8.17, opt 200 | `contracts/Yieldable.sol:Yieldable` |
| Vault implementations 6–11, 13–14 | " | partial ("match", metadata hash differs) | 0.8.17, opt 200 | `Yieldable.sol:Yieldable` (hardhat-flattened, OpenZeppelin upgradeable v4.9.4) |
| Vault implementations 12, 15, 16 (16 is current) | `0xf8777fe5…`, `0x6950a9a4…`, `0x336e45fe…` | **not verified** | metadata shows solc 0.8.17 | — |
| Proxies (vault, splitter, YES) | 170-byte ERC-1967 proxies | runtime "match" against a generic `ERC1155CollectionProxy` | — | Generic proxy. Explainable: identical minimal proxy runtime |
| Treasury | `0x0Baf38dC…DE0a4` | match: `GnosisSafeProxy` → `SafeL2` 1.4.1 | — | Standard Safe |
| Data wallet delegate | `0x63c0c19a282a1b52b07dd5a65b58948a07dae32b` | exact: `EIP7702StatelessDeleGator` | 0.8.23 | MetaMask delegation framework (standard) |

Downloaded sources are stored under `evidence/contracts/` together with Sourcify's full JSON (compiler settings, ABI, creation and runtime bytecode, metadata).

## 4. Licensing and copyright
- **Verified fact:** the verified contract sources carry `SPDX-License-Identifier: MIT` headers. An SPDX header is a declaration inside the source file. It is not a signed licence grant, and nothing names the copyright holder. In practice, publishing verified code under an MIT header lets third parties reuse *those contract sources* under MIT terms, so far as the publisher had the right to grant them.
- The archived website footers say "© 2025 Yieldable. All rights reserved." No legal entity is named anywhere in the public materials reviewed.
- Neither GitHub repository declares a licence (GitHub `license: null`). Their contents are therefore all rights reserved by default. They must not be treated as open source.
- The front end, back end, brand and domain carry no public licence.

## 5. Unavailable or proprietary dependencies
- **Front end and web app:** unavailable. `yieldable.finance` returns Vercel "DEPLOYMENT_DISABLED / Payment required" (captured 2026-12-12).
- **Domain:** `yieldable.io` no longer resolves (NXDOMAIN, 2026-12-12). Archived copies of the whitepaper, FAQ, disclaimer and homepage were recovered from the Wayback Machine (snapshots of 2026-04-22).
- **Unverified source:** current vault implementation `0x336e…d886` and its predecessor `0x6950…777c`.
- **Off-chain data:** any off-chain accounting, KYC, or "manual approval" workflow for Full Exit (described in the FAQ and disclaimer) is not public.
- **Third-party monitor:** depends on Discord and BscScan API keys and was never part of the product.

## 6. SHA-256 of recovered source (selected; full list in EVIDENCE_MANIFEST.csv)

| File | SHA-256 |
|---|---|
| yieldable-api-clean/yieldable_monitor.py | `0c1e527c928cee08bcdfd24ca2819c1ee39619810b349b840a85166b6fcec301` |
| yieldable-api-clean/prompt.txt | `033f04a383e2f34a09d221ccc85361dd5e1d12d7c3a2b5b24c8d1ff85dea6e05` |
| yieldable-api-clean/monitor_state.json | `e750a2f6fd28baebdccbb8f64912d3239eb4e7365d5f7d3a5c459ca390026a47` |
| yieldable-tokens/YLD.sol | `bf2c0f39b1a71492dda5bf52187b351c1ce99951e9407728a199775d6f261c1b` |
| YieldableSplitter.sol (verified) | `e4b7be19531ae4698117142f5a7f522bebfeebd5466272205aefabd72c05ca91` |
| YieldableYES.sol (verified) | `20ca5c9fa5cc11cc6a67abfa0cb23a4c733742fe4144b56b9ad51f48b9f9dd34` |
