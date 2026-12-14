# Final Evidence Limitations, Reconciliations and Corrections

> Public research edition. Read [third-pass corrections](FINAL_EVIDENCE_LIMITATIONS.md) and [publication notes](PUBLICATION_NOTES.md) for superseding findings and limitations. Supporting files are being imported; this release is not yet complete.

**Third pass, 2026-12-13.** Prior passes are preserved unaltered in `archive/v1_2026-12-12_first_pass/` and `archive/v2_2026-12-12_second_pass/`. Each has SHA-256 lists for its reports and for the evidence that existed when it was frozen. Third-pass evidence is in `evidence/pass3/`.

## 1. Source-verification counts, reconciled implementation by implementation (challenge item 11)

The second pass reported "7 exact, 8 metadata-normalised, 3 reconstructed" next to "16 historical implementations". **Those figures cover different sets.** The 16 are *vault* implementations only. The "7 exact" also included the Splitter implementation and the current YES implementation. Correctly partitioned:

| # | Contract | Implementation | Live from (UTC) | Category | Basis |
|---|---|---|---|---|---|
| V1 | Vault | `0x05db092f0f543a6638455d3180bd481f44cee942` | 2025-08-09 | **Byte-exact** | Local recompilation incl. metadata; Sourcify exact |
| V2 | Vault | `0x519acfb502f3c6f2617cd945247de0aa7d9045e5` | 2025-08-20 06:44 | **Byte-exact** | same |
| V3 | Vault | `0xd976ad71ff8012fba854c872fcec03f0b4d4c759` | 2025-08-20 19:37 | **Byte-exact** | same |
| V4 | Vault | `0xf7e26ebff43049dd48b0529904dbd099ec9ae2b0` | 2025-08-26 | **Byte-exact** | same |
| V5 | Vault | `0xa7112c51e51355f10ce759c4cf0aab34981145be` | 2025-09-03 | **Byte-exact** | same |
| V6 | Vault | `0x6c2d376fadda3d83da1ed9ad4d4c70670f776721` | 2025-09-23 02:30 | **Metadata-normalised** | Executable identical; CBOR hash differs; Sourcify partial |
| V7 | Vault | `0x9c95ab736785c17fddefec9b913e0db7dd6ec001` | 2025-09-23 06:26 | **Metadata-normalised** | same |
| V8 | Vault | `0xbdca0d314eceda76756e5c50a7b3cc850e358acd` | 2025-10-01 | **Metadata-normalised** | same |
| V9 | Vault | `0xe9f39a3d9946eb14bda1bc9d57c9c17510770588` | 2025-10-29 | **Metadata-normalised** | same |
| V10 | Vault | `0x630cb31d3d09ce481b6b385d70cc343da19c4196` | 2026-01-07 00:41 | **Metadata-normalised** | same |
| V11 | Vault | `0x2848025a3f5cade304899d1e63f52b42093d991b` | 2026-01-07 00:49 | **Metadata-normalised** | same |
| V12 | Vault | `0xf8777fe5aca8aabf433d089ad07c775df5907494` | 2026-02-06 17:31 | **Reconstructed** | V11 source + flat `return 2894;`; executable identical; never published |
| V13 | Vault | `0x691eaafc324ac655af158b617109d9222a6268f9` | 2026-02-06 19:01 | **Metadata-normalised** | same source as V11 |
| V14 | Vault | `0x2a12ef96e2283c7114a7a43f5bc56637f40cce8c` | 2026-02-26 | **Metadata-normalised** | Executable identical; Sourcify partial |
| V15 | Vault | `0x6950a9a43d8c62076d3676907bff6886b031777c` | 2026-03-02 | **Reconstructed** | V14 source with six rate tiers halved |
| V16 | Vault | `0x336e45fee7e3c4cf2943545f42599cc872fad886` | 2026-03-26 (current) | **Reconstructed** | V14 source + flat `return 579;` |
| S1 | Splitter | `0x82adDDB761F775750F9e9b95F7779F3D6fcD7ed5` | 2025-08-09 (only) | **Byte-exact** | Local recompilation incl. metadata; Sourcify exact |
| Y1 | YES NFT | `0x9e22918fb57a951d4b79c529d3ca6fdc1244e7d7` | 2025-09-03 06:46 (≈ 6 min) | **Exact per Sourcify** | Not recompiled locally (no local source folder); Sourcify exact match |
| Y2 | YES NFT | `0xDedeC5E7609dBe626065B3cF3861eC5B7DdAe066` | 2025-09-03 06:52 (current) | **Byte-exact** | Local recompilation incl. metadata; Sourcify exact |

**Totals:**
- **Vault:** 5 byte-exact + 8 metadata-normalised + 3 reconstructed = **16**.
- **All Yieldable implementations:** 16 vault + 1 Splitter + 2 YES = **19**. Of these, 7 are byte-exact by local recompilation, 1 is exact by Sourcify only, 8 are metadata-normalised and 3 are reconstructed.

The second pass's "7 exact" = V1–V5 + S1 + Y2. Its "8 normalised" and "3 reconstructed" are vault-only. The categories do not overlap. The apparent mismatch came from mixing contract sets in one sentence.

Proxies (Vault, Splitter, YES) are standard 170-byte ERC-1967 proxies, matched against a generic source, and are not counted above.

## 2. Continued tracing (challenge item 12)

| Target | Finding | Classification |
|---|---|---|
| Bridge destinations: Development → Mayan (14 calls, 5,112.06 USDT) | Calldata always encodes the same address `0x9b2a…6d09` (EOA on BSC, nonce 56). It may be the destination wallet or a Mayan relayer; the destination chain is not decodable without Mayan's off-chain records | Insufficient evidence |
| Development → MetaMask Bridge (LiFi/Across, Rango; 7 calls, 360.38 USDT) | Calldata names destination tokens USDC on Ethereum (`0xa0b8…eb48`) and Polygon (`0x3c49…3359`), and a fee Safe `0x3f3b…38be`. One Bridgers route names the **Development wallet's own address** as recipient | Supported inference: bridged to the same owner's address on Ethereum/Polygon in at least one case |
| Development → Symbiosis (19 calls, 3,327.17 USDT) | Calldata contains a base58-style fragment ("DHzDZu…"), suggesting a non-EVM (possibly Solana) destination; not decoded | Insufficient evidence |
| Support → Bridgers (2 calls, 758 USDT) | The destination address string is the **Support wallet's own address** | Verified fact (calldata): bridged to the same address on another chain |
| Recipients "emptied without traceable outflow" | **Correction:** 3 of the 4 are EIP-7702 accounts delegated to `Simple7702Account` (`0xe6ca…555b`, standard ERC-4337 reference account). Their funds moved through sponsored or bundled transactions sent by third parties, which nonce tracing of the account cannot see. The 4th, `0x502c…`, **still holds its 3 USDT**. Corrected amount moved this way: 359.35 USDT, not 362.35 | Verified fact |
| Treasury signer `0xdd1c…` ↔ BSC recipient `0x6e92…e9f2` | On Vitruveo, the Vitruveo "Treasury" signer `0xdd1c…` sent 1.5 VTRU to `0x6e92…` (2026-07-03). On BSC, `0x6e92…` received 8,411 USDT from Yieldable's Investment and Support wallets and forwarded most of it, via `0xdb20…`, to the collection wallet `0xe647…` | Verified fact (address link); no identity inferred |
| Collection wallet `0xe647…3b10` | No public label obtainable with free tools. BscScan blocks automated access; the Etherscan API requires a paid plan for BSC (not used without authorisation) | Insufficient evidence |
| Unidentified contracts (`0x8a3d…`, `0x9906…`, `0xc590…`, `0xdc9a…`, `0x8cda…`) | Unverified on Sourcify; no further public identification | Insufficient evidence |
| Remaining 11 active EOAs (3,464.98 USDT) | Not traced (nonce 11–243; free endpoints rate-limit heavily) | Gap |

## 3. Corrections to earlier passes recorded in this pass
1. **Recipient count in EXTERNAL_RECIPIENT_TRACE.md §2:** "4 recipients emptied without a traceable outflow, 362.35 USDT". Correct: 3 recipients emptied via EIP-7702 smart-account transactions (359.35); 1 recipient (`0x502c…`) still holds 3.00 USDT.
2. **"18 depositors received VTRU":** confirmed. It is 17 from the Yieldable Multi-Sig's disbursement wallet plus uid 5 from the DemoTest multisig. Three further depositors received VTRU from an *ecosystem-wide* distributor, now classified as not Yieldable-specific.
3. **Source-verification counts:** see §1. The second-pass categories mixed vault and non-vault implementations.
4. **Treasury signer gas funding:** shows `0x984C…` (DemoTest co-signer) and **depositor uid 21's address `0xde1f…`** funding the two Yieldable Treasury signers minutes before they signed the 2.5M release. This is new in this pass.

## 4. Contradictory findings preserved
- **The Vitruveo allocation was disclosed and also undisclosed.** It is absent from the whitepaper (Verified fact), but reportedly announced by a community recap on 2025-07-25 (unverified excerpt).
- **The VTRU looks like consideration, but not in the way announced.** The recipient wallet is titled for Yieldable and co-signed by Yieldable signers. Its creator and a fourth signer are not Yieldable-linked; no agreement is public; validator nodes are absent; and no asset or control transfer was observed.
- **Depositors received VTRU; settlement acceptance was not established.** 18 depositors received VTRU, but in flat amounts worth about 0.65% of their recorded claims, with no evidence of acceptance and an unchanged vault ledger.
- **`vitruveo-treasury` behaved like an operating hub.** It received 20–25% of deposits plus treasury transfers, yet about half its outflows returned to Yieldable's own buckets. Most of the rest went to exchange-style deposit addresses whose owners are unknown.
- **The dormant admin key is active elsewhere.** It never acted on BSC but is active on Vitruveo. Its co-signer funded a Treasury signer's gas, and a recorded transaction chain links it to the Development wallet. None of this establishes common ownership.

## 5. Remaining evidence gaps
| Gap | Why it remains | What would close it |
|---|---|---|
| Identity of any key holder (admin, signers, `0xb15d…`, `0x8D82…`, `0x965e…`, collection wallet) | Public chains do not record identity; this review does not attribute without reliable evidence | Records from the parties or the custodial platform, obtained lawfully |
| Acquisition agreement, consideration terms, purpose of each VTRU tranche | Not public; MutexWallet cannot record purpose | Disclosure by Vertical Foundation and Yieldable operators |
| Depositor acceptance of VTRU | No public mechanism or statement | Communications or terms offered to depositors |
| Validator-node entitlement | Slot data not publicly tied to a contract | Foundation slot registry or records |
| Realisable VTRU value | Only BSC bridged-pool data available; Vitruveo-native and OTC markets not observed | Native DEX data and exchange order books |
| July 2025 post text | X requires authenticated access; no archive capture; mirror services not used | Authenticated retrieval by an account holder, or the broadcast recording |
| Bridge destinations; 11 active EOAs; Data wallet's 877 BSC transactions | Off-BSC destinations; free-endpoint rate limits | Destination-chain explorers; a paid indexer (not used without authorisation) |
| Exchange collection wallet `0xe647…` owner | No public label via free tools | Explorer labels (paid or interactive) or exchange disclosure |

## 6. Method statement
- **Read-only throughout.** No transaction was signed or broadcast, no wallet connected, nothing published, no repository modified.
- **No paid API used.** One automated request to third-party X mirror services was blocked by policy as an access-control workaround and was **not** pursued by other means.
- **All new evidence** is in `evidence/pass3/`, and all scripts are in `scripts/`. Both are listed with SHA-256 in `EVIDENCE_MANIFEST.csv`.
