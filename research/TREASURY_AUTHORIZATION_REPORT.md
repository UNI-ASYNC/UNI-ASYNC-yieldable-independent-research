# Treasury Authorization Report — the 7,000,000 VTRU Transfer of 21 October 2026

> Public research edition. Read [third-pass corrections](FINAL_EVIDENCE_LIMITATIONS.md) and [publication notes](PUBLICATION_NOTES.md) for superseding findings and limitations. Supporting files are being imported; this release is not yet complete.

**Scope:** challenge items 1–3 (third pass).

**Sources:**
- Vitruveo chain (ID 1490) through the public Blockscout API `explorer.vitruveo.ai/api/v2` and RPC `rpc.vitruveo.ai`, read 2026-12-12/13;
- the verified `MutexWallet` implementation source;
- public web pages and the Snapshot governance API.

**Raw data:** `evidence/pass3/vtru_custody_chain.json`, `vtru_custody_context.json` and `corestake_50M_release_tx.json`. Every movement is itemised in `VTRU_DISTRIBUTION_LEDGER.csv`.

No individual is identified. Addresses are related only by recorded transactions and contract state.

## 1. The transfer (Verified fact)

| Field | Value |
|---|---|
| Transaction hash | `0x78e7af7493946a573e923cce42c7a719dab8c66e7e41dff7947d94a35f82cbf6` |
| Chain / block | Vitruveo (1490), block **5,067,081** |
| Timestamp | **2026-10-21 21:41:09 UTC** |
| Sender | `0x8D8258bd0aC3cb37e0F7e1c27B867475d4a9330D` (EOA) |
| Recipient | `0xb15d66B66a2ac9ff29762aDae4B80D4705CA406F` (EOA) |
| Amount | 7,000,000 VTRU (native coin) |
| Fee | 0.000021000000147 VTRU, paid by sender |
| Status | success |

Immediately afterwards:
1. **21:41:44, block 5,067,088:** `0xb15d…` called `WalletFactory.createWallet` (tx `0x8e634e21a50a0bc7abb4b8cd3c390e035998a4a41019b6771bd396d9b7193261`). This created MutexWallet `0x75c416c07823425200427b0e3Ff7E0413E7c75c4`, title **"Yieldable Multi-Sig"**, 3-of-4. Its signers are `0xb15d…406F`, `0xCB27Fc2162d72527bc069DC35CaFf5a99797Efbc`, `0xD5e04C0d7d496f8eE5A906A35D06adE04bfE341B` and `0x37119042c26966f2ce18b80f15c269bc9da0fc8a`.
2. **21:45:44, block 5,067,136:** `0xb15d…` sent 6,999,989.999999999068677425 VTRU to that multisig (tx `0xa77d45b0b78230310433e400bc5e57e1b87c2a71e3f201d20cd753d5461500b1`).

**Note on attribution.** `0xCB27…` and `0xD5e0…` are, on BNB Smart Chain, current signers of the Yieldable Treasury Safe `0x0Baf…DE0a4`. That is a relationship between addresses, not an identification of people.

## 2. The originating treasury wallet (Verified fact)

**`0xbd48BCc0f11d851448Ef99c2D8189934cE721BC3`** — MutexWallet, on-chain title **"Treasury"**, threshold **3-of-3**.

| Attribute | Evidence |
|---|---|
| Created | 2026-06-27 03:39:30 UTC, block 3,049,629, tx `0x5e6f02d9dbf2fa5a3f2e8d28a7600d36b927d5773e785aa93c339a33c38220bd`, by `0xFEE06aEC4D6B555eC1373cE29071c14F82863281` calling `WalletFactory.createWallet` with 20,000,000 VTRU attached |
| Factory | `WalletFactory` `0x352d…7fD`, created by `0xAC51c04C…6922`. That address also created PretrendMarkets, the VUSD proxy named on the Vertical Foundation news page, VIBE, VTRU, CoreStake, Vortex and HOST contracts |
| Creator `0xFEE06…` | Deployer of the VIP (Pretrend) contracts; funded with 191,536,000 VTRU by `0xFEE12…` on 2026-06-28 |
| Signers | `0xe635275ef4b9b27422a0ebe4a32c2bb5f50befd7`, `0xdd1c50f02a99c6de666f7909d1b40a6060318200`, `0x9771a40ae9c038961171659bafa189f301dd8851` |
| Signer funding | `0xdd1c…` and `0x9771…`: 5 VTRU each from `0xFEE12…` (2026-06-27 20:41). `0xe635…`: 5 VTRU from `0x8cc8329B64BEA229fd56eE2a123a2b0DDF5d0E0a` (20:36). `0x8cc8…` also holds admin functions on ecosystem contracts: it upgraded the VTRU lock contract (2026-07-01, 07-13), minted VIP as admin, and called `unstakeService` on CoreStakeV2 (2026-10-19). On BSC it deployed the bridged-VTRU token in 2024 |
| Sibling wallets (same three signers, 3-of-3) | **"Operations"** `0x30C8A936FA629e351a2AC85a0437814EC50e70c6` (2,249,740 VTRU) and **"Revenue-1"** `0x1B335f0dc56d3502d4eC54a1Af171004D0658657` |
| Funding history | +20,000,000 at creation (2026-06-27). **+50,000,000 on 2026-10-21 01:51:24** (block 5,052,804, tx `0x7f6e5073e8a32b789d3f7d08ccbce5a4ef07e65de4ba1bf8fdbadc74cd41d0d7`), when `0xAC51…` called `claim(account = Treasury)` on CoreStakeV2 staking proxy `0x24b0bb73c1d1a6EE11C48cDa1cE35be0F7811881` (balance about 396.7M VTRU) |
| Outflows | 3,800,000 → `0x221a…` (2026-06-27, forwarded the next day to the VIP proxy). To `0x8D82…`: **25,000,000** (2026-10-21 21:40), 300,000 (21:49), 1,700,000 (21:52), 200,000 (10-25) and 500,000 (10-28), totalling 27,700,000 |
| Balance (2026-12-12) | 38,500,000 VTRU (= 70,000,000 − 31,500,000; reconciles) |

### Approval mechanism (Reproducible technical finding: verified source)
`MutexWallet` holds one pending transaction at a time:
1. `createTransaction(to, amount, validUntil)` by a signer counts as that signer's first signature.
2. Further signers call `signTransaction()`.
3. When the count reaches the threshold, the transfer executes inside the last signer's transaction.

There is **no memo, purpose or reference field**. Events record only initiator, recipient, amount, expiry and signer counts.

### Approval of the 25,000,000 VTRU that funded the 7,000,000

| Step | Signer | UTC | Tx |
|---|---|---|---|
| createTransaction (to `0x8D82…`, 25,000,000) | `0xe635…` | 2026-10-21 21:16:49 | `0xc506114020fe657042bc36535fb3c4727d9e002a3bc031de00919b3bed6222a2` |
| signTransaction | `0xdd1c…` | 21:21:14 | `0x4bf56b172bb06d15f1811a52c87977b017f6f9cb4df9370f993ea635ca9c80c8` |
| signTransaction (3/3, **executes**) | `0x9771…` | 21:40:19, block 5,067,071 | `0x3cf4751584e217a0b920c7041a071ebf95f1a932a495bcc2dfc84aeb38199a21` |

Ten seconds before execution (21:39:29), `0xFEE12…` sent 1,000 VTRU to `0x8D82…` for gas. Fifty seconds after execution, `0x8D82…` sent the 7,000,000.

**`0x8D82…` itself** received 27,701,000 VTRU and sent 7,000,000 to `0xb15d…` and 500,000 to `0x826A…` (an active Pretrend participant). It also made smaller transfers and holds 20,190,978 VTRU. It is a single-key EOA, so its onward transfer of 7M needed only that one key.

## 3. Release from the "Yieldable Multi-Sig" (Verified fact)

| Step | Signer | UTC | Tx |
|---|---|---|---|
| createTransaction (to `0x965e…`, 2,500,000) | `0xb15d…` | 2026-11-04 04:48:44 | `0x55ba293a1f1daed21ca20df9ad6f98cd464501ab779bfcce1fdd3315ae515f7a` |
| signTransaction | `0xCB27…` | 04:51:24 | `0xec2c7e80f24a414543306d48da8cb4f2e1a7c1f929652e6606e2532c06b9e286` |
| signTransaction (3/4, **executes**) | `0xD5e0…` | 05:50:59, block 5,297,599 | `0xc443e1c789e79f81ca4d517a59bb56ded21c44c87a06ef97f357e5575b93b092` |

Gas for these signatures:
- `0xCB27…` received 200 VTRU from `0x984C…9237` at 04:51:04, 20 seconds before signing. `0x984C…` is a co-signer, with Yieldable's dormant BSC admin key `0xE1B8…`, of the "DemoTest" multisig.
- `0xD5e0…` received 10 VTRU from `0xde1f…79Dc` at 05:48:19. **`0xde1f…` is the address of Yieldable depositor uid 21.**
- Signer `0x3711…` has never transacted.

## 4. Authority: what is and is not documented

| Possible authority | Search performed | Result |
|---|---|---|
| On-chain approval | MutexWallet signatures | **Present.** All three "Treasury" signers approved every outflow, and three of the four "Yieldable Multi-Sig" signers approved the release (Verified fact) |
| Purpose recorded on-chain | MutexWallet events/source | **None possible.** The contract has no memo field |
| Governance proposal or vote | Snapshot hub (spaces and proposal titles for vitruveo / vertical / yieldable / vtru); web search; Vertical Foundation site (live and 2026-08-09 archive) | **None found** |
| Board or foundation resolution | Vertical Foundation news and pages | **None found.** The Foundation said on 2026-07-01 it "intends to formally incorporate"; no incorporation record was found |
| Acquisition agreement | Web search; Vertical Foundation pages; Yieldable archive | **None found.** The only text is the announcement ("is set to acquire … an agreed-upon allocation of VTRU") |
| Who designated "Treasury" as the source | Wallet title set at creation by `0xFEE06…`; the funding claim was made by `0xAC51…` | Ecosystem-deployer keys created and funded it; the three signers approved |

## 5. Conclusions
1. **Verified fact.** The 7,000,000 VTRU originated in a Vitruveo-ecosystem multisig titled "Treasury". That wallet was created and funded by ecosystem deployer keys, topped up the same morning by a staking `claim` that the ecosystem's main deployer triggered, and released the funds with the unanimous signatures of its three signers.
2. **Verified fact.** The value passed through a single-key intermediary (`0x8D82…`) to `0xb15d…`, which created the "Yieldable Multi-Sig" and funded it within four minutes. That multisig is co-controlled by two Yieldable Treasury signers.
3. **Insufficient evidence** of *who* the signers are, of any governance vote, resolution or agreement authorising the transfer, or of its stated purpose. None was found in the public records searched, and the wallet design cannot record one.
4. **Not inferred:** no impropriety is inferred from the absence of public documentation. Private foundations commonly keep such records off-chain.
