# Financial Reconciliation

> Public research edition. Earlier figures are superseded where specified in [third-pass corrections](FINAL_EVIDENCE_LIMITATIONS.md) and [publication notes](PUBLICATION_NOTES.md). Supporting evidence import is incomplete.

**Evidence cut-off:** block 138,971,702 (2026-12-12 19:40 UTC). Amounts are BSC-USD (`0x55d3…7955`, 18 decimals). Transaction-level detail is in `FINANCIAL_TRANSACTION_LEDGER.csv`, where every row carries the transaction hash, block, UTC date, amount, category and an `internal_transfer` flag.

**Basis.** Every figure below is an **on-chain fact**, taken from receipts, contract state or the Safe Transaction Service. The exceptions are marked *assumption*. The vault's own ledger (`userReport()` for each of the 71 user IDs) was reconciled independently against the transactions:

| Check | Contract ledger | Transactions | Result |
|---|---|---|---|
| Deposits | 424 entries, 157,589.88774 | 424 deposit txs | Exact |
| Claims | 184 entries, 37,164.485442 gross | 184 claim txs | Exact (net + fee = gross) |
| `stats()` | 71 users / 424 / 157,589.89 / 184 / 37,164.49 | — | Exact |
| Splitter `totalPaid` per bucket | sums to 130,799.6058 | — | Exact |

Address-poisoning spam (fake "BUSDT", "U5DT" and zero-width-name tokens from look-alike addresses) is excluded.

## 1. Vault lifetime cash flow (Verified fact)

| | USDT | Count | Evidence |
|---|---:|---:|---|
| **Inflows** | | | |
| User deposits | 157,589.887740 | 424 txs (343 `deposit`, 81 `depositReferred`) | ledger category "User deposit" |
| Treasury Safe top-ups | 10,000.000000 | 3 txs | 2026-02-27 `0x705d819b…6506` (100), 2026-02-27 `0x0946ba38…ffa8b` (6,900), 2026-03-24 `0x35b876e8…acf0` (3,000) |
| Direct transfer outside `deposit()` | 1.100000 | 1 | 2025-09-09, from user 6's address, tx `0x79a2bbf9…a72a` (block 60,554,046) |
| Unidentified residual inflow | 0.060995 | — | dust |
| **Outflows** | | | |
| Splitter allocations (83%) | 130,799.605800 | 8 recipients × 424 deposits (fewer for later-added buckets) | §2 |
| Referral payments | 72.000000 | 7 | to 4 referrer addresses |
| Interest claims paid (net) | 36,718.859706 | 184 | last 2026-08-07 `0xb7f4cb55…a251` |
| **Closing balance** | **0.582210** | | `balanceOf` at cut-off |

Stability fees: 445.625736 USDT were booked against users but not paid out. They stayed in the vault and were later paid to other claimants.

**Conclusion.** The initial reconciliation was within 0.061 USDT; the second pass reconciled exactly to the wei (see ADVERSARIAL_REVIEW.md). No other material movement of USDT into or out of the vault occurred. In particular, the balance rules out any withdrawal through the temporary `adminWithdraw` function (2025-08-20, about 13 hours) or any other privileged path (§6).

## 2. Where deposits went: allocation by recipient (Verified fact)

| Bucket (on-chain label) | Recipient | Received (USDT) | % of deposits | Type |
|---|---|---:|---:|---|
| vitruveo-treasury v2 | `0x1900…9093` | 27,425.243 | 17.40 | EOA |
| vitruveo-treasury v1 | Safe `0x33Ad…7037` | 5,115.918 | 3.25 | Safe |
| investment | `0xC43f…02cC` | 31,513.978 | 20.00* | EOA |
| yieldable-treasury | Safe `0x0Baf…DE0a4` | 28,366.180 | 18.00 | Safe 3-of-n |
| support | `0xE42F…4E24c` | 18,096.240 | 11.48* | EOA |
| operations | `0x903d…Cadce` | 7,879.494 | 5.00 | EOA |
| development (developer compensation) | `0xbacC…2a6E` | 7,879.494 | 5.00 | EOA |
| marketing | `0xDd0d…71f5` | 3,151.798 | 2.00 | EOA |
| data | `0xa722…FE5B` | 1,371.262 | 0.87 | EOA (+EIP-7702) |
| **Total** | | **130,799.606** | **83.00** | |

\* The very first deposit (20 USDT, tx `0xb3208fb2…f4cd`) sent its 20% "investment" share (4 USDT) to the Support wallet. That accounts for the 4 USDT difference against the Splitter's own `totalPaid` for investment.

Configuration periods:

| Period | Deposits | Split |
|---|---:|---|
| 2025-08-09 (1st deposit) | 1 | as initialised (investment → Support wallet) |
| 2025-08-09 to 2025-08-19 | 43 | 25% Vitruveo Safe, 8% support, no data |
| 2025-08-19 to 2026-04-03 | 380 | whitepaper split |

## 3. Treasury Safe `0x0Baf…DE0a4` (Verified fact)

| | USDT | Txs |
|---|---:|---|
| In: 18% allocation from vault | 28,366.180 | 424 |
| In: other | 19.260 | 1 from `0x80E0…7e6c` (purpose unknown) |
| Out: to vitruveo-treasury v2 `0x1900…` | **17,630.000** | Safe nonces 7, 8, 9, 12: 2025-10-30 (5,200), 2026-01-17 (10), 2026-01-17 (9,000), 2026-03-21 (3,420) |
| Out: back to vault (reinvestment) | 10,000.000 | nonces 10, 11, 13 |
| Out: to `0x2999A78a…d574` | 754.000 | nonce 16, 2026-10-21, executed by newly added signer `0xA454…43bc` |
| Balance at cut-off | 1.440 | |

Of the treasury's 28,385 USDT intake, **62%** went to the Vitruveo-labelled wallet, **35%** returned to the vault, and **3%** went to an unidentified address.

## 4. Vitruveo-labelled wallets (Verified fact)

| Flow into `0x1900…9093` (EOA) | USDT |
|---|---:|
| Direct 20% Splitter allocation | 27,425.243 |
| Forward of the v1 Safe's entire 25% receipts (2025-08-21, tx `0xad3b712e…ddd0`; single signer, threshold 1) | 5,115.918 |
| Treasury Safe transfers | 17,630.000 |
| **Total** | **50,171.161** |

Internal double-counting is avoided: the 5,115.918 USDT is counted once, as Splitter → Safe v1 → `0x1900…`.

Balance of `0x1900…` at cut-off: 0.0146 USDT. Where the money went next is in §5.

## 5. Onward flows from allocation wallets

Method: every outgoing transaction of each EOA was located by bisecting its historical nonce (archive `eth_getTransactionCount`), then decoded from its receipt. Inflows other than the Splitter and other listed wallets are derived as a residual (out + closing balance − known in).

### Investment `0xc43fa4f44e58c3e01e6148242ebdfdff920b02cc` (nonce 0→149, 149 txs traced)

- USDT out: **66,248.21** in 45 transfers (2025-08-18 → 2026-07-10); BNB out 7.3518; other-token transfers 29
- Known USDT in (Splitter + listed wallets): 48,208.00; closing balance 0.84; **unitemised other inflows (residual): 18,041.05**
- To other Yieldable wallets: Support 20,829.80; Operations 7,321.00; vitruveo-treasury v2 1,625.00
- To external addresses (7 distinct, 36,472.41): `0x8a3da22d0aecd1b17aabc94302159949d25eba4c` 12,698.00; `0x6e925095ad402ec155f0d5469b663da4f324e9f2` 8,310.00; `0x247f51881d1e3ae0f759afb801413a6c948ef442` 5,263.00; `0xb25aabd97f96cebeb6fd21a82cbe108ca7e29bb1` 5,169.10; `0x172fcd41e0913e95784454622d1c3724f546f849` 3,870.00; `0x990636ecb3ff04d33d92e970d3d588bf5cd8d086` 1,159.31; `0x502c7b0cb0b31e072a55ca7935717f5b5323daff` 3.00

### VitruveoTreasuryV2 `0x1900cf423cd5a69340a6482979dda0da29ce9093` (nonce 0→39, 39 txs traced)

- USDT out: **51,963.15** in 39 transfers (2025-08-20 → 2026-04-22); BNB out 0.0000; other-token transfers 0
- Known USDT in (Splitter + listed wallets): 51,961.16; closing balance 0.01; **unitemised other inflows (residual): 2.00**
- To other Yieldable wallets: Investment 16,694.02; Operations 6,270.00; Development 2,250.00; Data 206.00
- To external addresses (19 distinct, 26,543.13): `0xa220b242544805ed1b64c6864a8d679661ff3a3e` 6,796.60; `0xd162766da12d11e2e2b737feae80fd6d881bf503` 4,615.00; `0xf2bbc1a9db07a18dac7b9c77229932b8512f2512` 3,463.00; `0x62cecaa49a90d0d7ef621bda0a96a3de6d17f622` 1,220.10; `0x3ba56657fe59b9d5d7cfcc78511f38c5550f6aa4` 1,205.00; `0xcebdd36a2ae9f14ed649a87a5b6cb5cb0cce8647` 1,135.00; `0xdca22ead026b8772159643981b10c022b276305d` 1,070.00; `0x155b3ea25747fd414674872dfcba732a5cd19657` 1,040.00 …

### Support `0xe42f3a5c4e0b73a026e70e65a17daf78f0e4e24c` (nonce 0→58, 58 txs traced)

- USDT out: **40,778.83** in 52 transfers (2025-08-20 → 2026-07-10); BNB out 0.0022; other-token transfers 0
- Known USDT in (Splitter + listed wallets): 40,747.87; closing balance 0.82; **unitemised other inflows (residual): 31.78**
- To other Yieldable wallets: Marketing 3,584.93; Operations 2,790.00; Data 747.00
- To external addresses (39 distinct, 33,656.90): `0x6e22bbe403f2494846b2c26ca33ee9559ffbc0c7` 4,075.00; `0x88df5de741208d07da297ff48968922403e554d0` 2,809.20; `0xc155b0bb67ef0720cb6349649ef57d2ce84354d5` 1,654.00; `0x99be6ff45385c99a190497943b79a98879d91521` 1,647.00; `0x9c038d799b50bf595e5a3e8484a49ff415c0fe0c` 1,600.00; `0xaf956f0ab9da9877a88523d163e18013d210e6fb` 1,363.00; `0xe72cfaa25787c7f791c294202e14b4a7067dbb6f` 1,203.50; `0xb685760ebd368a891f27ae547391f4e2a289895b` 1,117.70 …

### Operations `0x903df903cd3faffc32beaf78127ca5193dfcadce` (nonce 0→40, 40 txs traced)

- USDT out: **29,285.56** in 36 transfers (2025-08-19 → 2026-08-25); BNB out 0.0011; other-token transfers 0
- Known USDT in (Splitter + listed wallets): 29,279.49; closing balance 0.00; **unitemised other inflows (residual): 6.07**
- To other Yieldable wallets: vitruveo-treasury v2 165.00; Support 102.00
- To external addresses (33 distinct, 29,018.56): `0x23268f9d76aa429c639696fad59e189eff74c708` 5,220.00; `0xfdc7fb7ea74a21adede6d66edd9f649d3260f9e8` 2,628.50; `0xdd0b0208671cc103c10284526b32a93cbcad0078` 2,486.50; `0xbe337a80bc00640bce4e9e42c45f3cef43a6acb9` 2,386.90; `0xbcdf61433887d750cc839abe012d3693fe0c0b03` 1,783.00; `0x0c7d95f06951901b50c026dd2fad393a158db10b` 1,456.70; `0x6f8ccd94830bfdb32e4e64f243f407a3640e96ea` 1,451.00; `0x753375b329d0423bc63b1f8571e816e465c64c43` 1,372.20 …

### Development `0xbaccda0dd59d5121ed13c85c802dd03d12382a6e` (nonce 0→106, 106 txs traced)

- USDT out: **10,703.93** in 57 transfers (2025-08-25 → 2026-04-03); BNB out 0.0171; other-token transfers 2
- Known USDT in (Splitter + listed wallets): 10,129.49; closing balance 0.00; **unitemised other inflows (residual): 574.44**
- To external addresses (17 distinct, 10,703.93): `0x87a26566dbb3bf206634c1792a96ff4989e3f56e` 5,112.06; `0x44487a445a7595446309464a82244b4bd4e325d5` 3,327.17; `0x835b0f61c62902beb956629c1f6a4aade07710a7` 500.00; `0x1aceec66c5ae6114787a7bce38b1e2c6b4160ec0` 440.99; `0xface3325fe827f1a356cd8ea3caa5f06d414b6cc` 432.95; `0xdc9a3a73bb728cd540a0e16accfa20c88e69c28b` 360.38; `0xaee23491e020ba3b759638753753b6d982c9048a` 294.35; `0xea01597fbf27f452574c78657c5b8492064f2a3a` 63.30 …

### Marketing `0xdd0de6583e49e2a9890a0da010ec1036965f71f5` (nonce 0→7, 7 txs traced)

- USDT out: **6,738.83** in 7 transfers (2025-09-15 → 2026-03-13); BNB out 0.0000; other-token transfers 0
- Known USDT in (Splitter + listed wallets): 6,736.72; closing balance 8.40; **unitemised other inflows (residual): 10.50**
- To other Yieldable wallets: Operations 5,019.00; Support 1,719.83

### AdminDeployer `0x2b4fcc7a2b80ac4c0093c56f0bd3023e3078a347` (nonce 0→145, 145 txs traced)

- USDT out: **0.00** in 0 transfers (n/a); BNB out 0.0040; other-token transfers 0
- Known USDT in (Splitter + listed wallets): 0.00; closing balance 0.00; **unitemised other inflows (residual): 0.00**

### Interpretation (on-chain facts unless stated)

The traces below are listed in descending order of outflow.

- **The allocation wallets form one interconnected operating pool, not segregated buckets.** Material sums moved between them:

  | From | To | USDT |
  |---|---|---:|
  | vitruveo-treasury v2 | Investment | 16,694 |
  | Investment | Support | 20,830 |
  | Marketing | Operations | 5,019 |

  The whitepaper's category separation is not reflected in how funds were handled after allocation (Supported inference).
- **`vitruveo-treasury` v2 (`0x1900…`) works as a hub.** About half of its outflows went back into Yieldable buckets. Treasury Safe inflows were forwarded the same day, for example 5,200 USDT received and sent to Operations on 2025-10-30.
  - The evidence does not show that its funds went to Vitruveo.
  - Nor does it show the opposite: who controls the external recipients is unknown (Insufficient evidence).
- **`investment` (`0xC43f…`) traded spot on a DEX aggregator.** Swaps ran between USDT, BTCB, WBNB, USDC, ETH and XRP via `0x709d…3dba`, which exposes `SwapExactTokenForToken` / `SwapExactETHForToken` / `SwapExactTokenForETH`, plus 1inch. About 14,315 USDT came back from swaps.
  - No RWA, lending or yield-bearing protocol position was identified.
  - Nothing was returned to the vault.
- **`development` (`0xbacC…2a6E`, disclosed 5% developer compensation) bridged most of its USDT to other chains.**

  | Bridge | Contract | USDT |
  |---|---|---:|
  | Mayan (`MayanForwarderWithReferrer`) | `0x87a2…f56e` | 5,112.06 |
  | Symbiosis `MetaRouter` | `0x4448…25d5` | 3,327.17 |
  | MetaMask `MetaBridge` | `0xaec2…4b59` | (7 bridge calls) |

  It made **no transfer to the admin EOA `0x2B4f…`**, so there is no direct on-chain link between the developer-compensation wallet and the admin key. Funds are untraceable past the bridges within this review's scope.
- **About 770 USDT was paid from allocation wallets directly to two vault depositors**, outside the vault contract. Purpose unknown; possibly off-contract settlements (Insufficient evidence).
- **External recipients:** 94 distinct addresses received 125,691 USDT. 89 are EOAs. The 5 contracts are:
  - PancakeSwap V3 USDT/WBNB `0x172f…f849` (3,870) and USDT/BTCB `0x247f…f442` (5,263) pools. These are swap legs of the investment wallet's trades, not value leaving.
  - The **Bridgers cross-chain bridge** `0xb685…895b` (1,133.70 from Support). This is a cross-chain transfer, traceable no further here.
  - Two unverified contracts: `0x8a3d…ba4c` (12,698 USDT plus XRP and BTCB from Investment) and `0x9906…d086` (1,159.31).
- **Most value left the traced wallets to external EOAs** (Operations 33, Support 39, vitruveo-treasury 19, Investment several distinct addresses). They are typical of operating payments or exchange deposits, but no counterparty is identified. No recipient matched the admin EOA, the dormant admin, any Treasury Safe signer, any Vitruveo Safe owner, or the Vertical Foundation bridge or VUSD contracts.
- **Closing balances** of all traced wallets are under 10 USDT each. Funds were spent, not held.
- **Residuals:** unitemised inflows are large for Investment and Operations. They are consistent with DEX swap proceeds and transfers from the untraced Data wallet.

All seven listed EOAs were traced in full. The Data wallet (877 transactions) was not traced.

## 6. Parameter and control history affecting accounting

All values below come from archive `eth_call` / `eth_getStorageAt`. Each change point was located to the exact block by bisection after dense sampling (20,000-block spacing for the minimum-deposit series, 200,000 for the others). Unless noted, every change was made by the admin EOA `0x2B4f…A347`.

| Date (UTC) | Block | Change | Effect on accounting |
|---|---|---|---|
| 2025-08-09 08:50 | 56,975,113 | Vault Splitter pointer set to `0x740e…` (never changed since) | Activates the 83% routing |
| 2025-08-09 08:50 → 09:15 | 56,975,151 → 56,977,172 | Minimum deposit 200 → 2×10¹⁹ (mis-scaled) → **20** → 200 → **50** | First deposit (20 USDT) accepted at 08:59:18 |
| 2025-08-09 20:47 | 57,032,517 | Splitter "investment" recipient `0xE42F…` (Support) → `0xC43f…` | 1st deposit's investment share had gone to the Support wallet |
| 2025-08-10 22:38 | 57,156,579 | Minimum deposit 50 → 100 | |
| 2025-08-19 20:55:21 | 58,185,010 | `vitruveo-treasury` Safe `0x33Ad…` @25% → EOA `0x1900…` @20% | 20% routed to a single-key wallet thereafter |
| 2025-08-19 20:55:50 | 58,185,048 | Support 8% → 12% | |
| 2025-08-19 21:00:10 | 58,185,395 | `data` 1% bucket added (`addDistribution`, tx `0x0cd34daf…`) | Split now equals the whitepaper |
| 2025-08-20 06:44 → 19:37 | 58,232,149 → 58,293,944 | Implementation containing `adminWithdraw` live | **Not used.** The archive vault balance equals the ledger-derived balance to ±0.000001 USDT immediately before (3,497.871777) and after (3,548.871777) the window |
| 2025-09-23 02:29 | 62,127,555 | Splitter referral 10% → 5% | |
| 2025-10-29 04:03 | 66,279,679 | Upgrade v9: week-1 fee 30% → 40%; rate bands re-cut | Applies to existing balances |
| 2025-11-01 00:33 | 66,608,395 | Minimum deposit 100 → 200 | Advertised minimum first enforced |
| 2026-01-07 | 74,325,567 / 74,326,264 | Minimum becomes balance-scaled function (v10: returned 0 for existing users under $25k for about 9 minutes; fixed in v11) | |
| 2026-02-26 06:29–06:30 | 83,425,541 / 83,425,649 | `migrate` uid 28 and uid 29 to new addresses | Positions (and future claims) re-pointed |
| 2026-02-27, 2026-03-24 | — | Treasury Safe top-ups 7,000 + 3,000 USDT | Only non-deposit funding of the vault |
| 2026-03-02 20:29 | 84,305,077 | Unpublished upgrade v15: all rate tiers halved | Tier-1 0.50% → 0.25%/day |
| 2026-03-26 18:06 | 88,887,818 | Unpublished upgrade v16: flat 579×10⁻¹¹/s | 0.05%/day for every balance |

Never changed:
- `config.timeMultiplier` stayed at 1.
- `paused` stayed false.
- The Splitter implementation was never upgraded.

**Role holders over time.** `hasRole` was sampled at 25 evenly spaced blocks from each contract's creation to the cut-off (`evidence/chain/role_samples.json`):

- `0x2B4f…` held admin and upgrader roles on all three contracts at every sample.
- `0xE1B8…` held admin on Vault and Splitter at every sample, and never held upgrader.
- The Treasury Safe held no role at any sample.

Limitations:
- Without event logs, grants to *other* addresses cannot be enumerated.
- A grant-and-revoke between two samples would be missed.

The initial grants are in the proxy-constructor transactions (three `RoleGranted` events each).

## 7. Recorded user obligations versus assets (Verified fact)

At block 138,971,702, summed from `userReport()` across all 71 users:

| Item | USDT |
|---|---:|
| Investment balances (last ledger entry) | 221,992.74 |
| Accrued, unclaimed interest at the current 0.05%/day | 30,145.20 |
| **Total recorded** | **252,137.94** |
| Net cash contributed by users (deposits − net claims) | 120,871.03 |
| Vault assets | 0.58 |

- The largest single account (uid 15) records 85,550.18 USDT balance plus 11,891.60 USDT interest. The single largest account holds 38.5% and the ten largest hold 72.7% of recorded balances.
- No user has withdrawn more than they deposited: Σclaims ≤ Σdeposits for every one of the 71.
- **Assumption caveat.** "Recorded" is the contract's own figure. It includes interest credited at rates later cut, and principal that the published terms say is exitable only with manual approval and a 50% fee. A legally enforceable amount is a question outside this review. On any basis, the vault cannot pay: every `claim()` reverts with "Insufficient payout funds".

## 8. Monthly vault cash flow (Verified fact)

| Month | Deposits (n) | To Splitter | Claims paid (n) | Treasury top-ups | Vault balance at month end |
|---|---:|---:|---:|---:|---:|
| 2025-08 | 55,242.83 (67) | 45,871.55 | 34.13 (6) | — | 9,337.15 |
| 2025-09 | 31,837.29 (108) | 26,424.95 | 189.46 (5) | — | 14,560.02 |
| 2025-10 | 28,343.10 (125) | 23,576.77 | 305.29 (11) | — | 19,021.06 |
| 2025-11 | 15,269.67 (41) | 12,673.83 | 4,166.54 (19) | — | 17,450.37 |
| 2025-12 | 10,382.00 (25) | 8,617.06 | 7,115.34 (28) | — | 12,099.97 |
| 2026-01 | 6,522.00 (23) | 5,413.26 | 4,647.01 (27) | — | 8,561.70 |
| 2026-02 | 6,248.00 (22) | 5,185.84 | 13,111.32 (25) | 7,000 | 3,512.54 |
| 2026-03 | 3,535.00 (12) | 2,934.05 | 5,836.69 (24) | 3,000 | 1,276.81 |
| 2026-04 | 210.00 (1) | 174.30 | 724.83 (9) | — | 587.68 |
| 2026-05 → 08 | 0 | 0 | 588.25 (30) | — | ≈0 |

The month-end balances use only the categorised flows. The 1.16 USDT of direct and unidentified inflows (§1) is excluded, which is why August 2026 computes to −0.58 rather than +0.58.

**Reading (Supported inference):**
- Claims were funded by the 17% retention of new deposits plus 10,000 USDT of treasury top-ups.
- No inflow attributable to RWA or DeFi income reached the vault. The only non-deposit inflows were the treasury top-ups and 1.16 USDT of unidentified dust.
- Rate cuts (2026-03-02, 2026-03-26) coincided with the reserve running out. New deposits stopped after 2026-04-03, and the vault was exhausted by 2026-08-07.

## 9. Comparison with the whitepaper allocation

| Category (whitepaper) | Promised | Actual share of deposits | Notes |
|---|---:|---:|---|
| Treasury / Liquidity / Stability Reserve | 18% | 18.00% | 62% of it was later sent to the Vitruveo-labelled wallet, 35% returned to the vault |
| Short-Term Financing & Operational Float | 20% | 20.65% (vitruveo v1 + v2) | 25% during the first 44 deposits; labelled `vitruveo-treasury` on-chain |
| RWA Income & DeFi Venues | 20% | 20.00% | Onward use in §5 |
| Risk Coverage & Infrastructure | 12% | 11.48% | 8% during the first 44 deposits |
| Operations & Support | 5% | 5.00% | |
| Development | 5% | 5.00% | |
| Marketing | 2% | 2.00% | |
| Data & Attestations | 1% | 0.87% | 0% during the first 44 deposits |
| Rewards Pool | 17% | 16.95% retained, minus 0.05% referrals | Only the vault's 17% was available to pay interest |

## 10. Limits of this reconciliation
- Cross-chain movement (for example via the Vitruveo USDT bridge `0xB5D7…E6AE`), centralised-exchange deposits, and assets other than BSC-USD are traced only where they appear as BSC-USD transfers from the listed wallets.
- Onward-flow tracing (§5) covers outgoing transactions of the listed EOAs, found by nonce bisection. Inflows to those EOAs from sources other than the Splitter or other listed wallets are derived as residuals, not itemised.
- The Data wallet (877 transactions, delegated smart account) was not traced transaction by transaction. Its total allocation was 1,371.26 USDT.
