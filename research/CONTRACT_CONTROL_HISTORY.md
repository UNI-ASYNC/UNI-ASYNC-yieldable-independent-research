# Ownership, Administration and Upgrade History — Vault, Splitter, YES NFT

> Public research edition. Earlier figures are superseded where specified in [third-pass corrections](FINAL_EVIDENCE_LIMITATIONS.md) and [publication notes](PUBLICATION_NOTES.md). Supporting evidence import is incomplete.

**Data.** `CONTRACT_CONTROL_HISTORY.csv` lists all 51 administrative events with date, block, transaction hash, actor, decoded function, arguments and effect.

## Why the history is complete (Reproducible technical finding)

1. **Who could act.** OpenZeppelin `AccessControl` lets a role change only through `grantRole`, `revokeRole` or `renounceRole`, called by a holder of the role's admin role. Upgrades need `UPGRADER_ROLE`, and parameter changes need `DEFAULT_ADMIN_ROLE`.
2. **Starting holders.** At deployment, the constructor-time `RoleGranted` events show these holders:

   | Contract | Role | Holders |
   |---|---|---|
   | Vault, Splitter | `DEFAULT_ADMIN_ROLE` | `0x2B4f…A347` and `0xE1B8…1555` |
   | Vault, Splitter | `UPGRADER_ROLE` | `0x2B4f…A347` |
   | YES NFT | `DEFAULT_ADMIN_ROLE`, `UPGRADER_ROLE` (0x01) | `0x2B4f…A347` |
   | YES NFT | `COMMERCE_ROLE` (0x02) | the Vault |

3. **`0xE1B8…` never acted on BSC.** Its BSC nonce is 0, so it has never sent a BSC transaction and has never exercised its role.
4. **Every action by `0x2B4f…` is enumerated.** Its 145 BSC transactions (nonce 0 → 145) were each located by nonce bisection and decoded.
5. **So every role change and administrative call that ever occurred is in the table.** Anything executed through an intermediary contract would also appear, because it would have to originate from one of `0x2B4f…`'s transactions. Every such transaction targets a known contract.

Independent cross-check: `hasRole` was sampled at 25 evenly spaced blocks per contract and agrees with the event history.

## Distinguishing the two administrators

| | Active administrator | Second, hard-coded administrator |
|---|---|---|
| Address | `0x2B4fCc7a2b80ac4C0093C56F0Bd3023E3078A347` | `0xE1B8dc9924f453c299d1a43Bd8A574FB41461555` |
| How it got its role | Deployer; `msg.sender` of `initialize()` in each proxy constructor | Literal address written into `initialize()` of Vault and Splitter (not YES) |
| Roles held, 2025-08-09 → present | Vault, Splitter, YES: `DEFAULT_ADMIN_ROLE` + `UPGRADER_ROLE` | Vault, Splitter: `DEFAULT_ADMIN_ROLE` only. Never upgrader; no role on YES |
| BSC activity | 145 txs (2025-05-20 → 2026-05-15): 55 contract creations, 16 upgrades, all parameter changes, 2 migrations | **None** (nonce 0) |
| Vitruveo activity | None | 4 txs (2026-01-16 → 01-27); signer of the "DemoTest" multisig (see ADDRESS_RELATIONSHIPS.md) |
| Powers if it acted | Everything | Could grant itself or others any role (including `UPGRADER_ROLE`) and so take full control, or revoke `0x2B4f…`'s roles |

## Dated history (summary; full rows in CSV)

| Date (UTC) | Contract | Event | Tx |
|---|---|---|---|
| 2025-08-09 08:43 | Splitter | Proxy created; roles granted to `0x2B4f` (admin, upgrader) and `0xE1B8` (admin); 7 distributions added | `0x1b76d400…` |
| 2025-08-09 08:45 | Vault | Proxy created; roles granted to `0x2B4f` (admin, upgrader) and `0xE1B8` (admin) | `0x239a2a55…` |
| 2025-08-09 08:49 | Splitter | `grantRole(YIELDABLE_ROLE → Vault)` | (CSV) |
| 2025-08-09 08:50 | Vault | `setSplitterContract(0x740e…)` | (CSV) |
| 2025-08-09 08:50 → 2025-11-01 | Vault | 6× `setMinimumDeposit` (200 → 2×10¹⁹ → 20 → 200 → 50 → 100 → 200) | (CSV) |
| 2025-08-09 20:47 | Splitter | `updateDistribution("investment" → 0xC43f…, 2000)` | `0x34810769…` |
| 2025-08-19 20:55:21 | Splitter | `updateDistribution("vitruveo-treasury" → 0x1900…, 2000)` (from Safe `0x33Ad…` @ 2500) | `0x5494622f…` |
| 2025-08-19 20:55:50 | Splitter | `updateDistribution("support", 1200)` | `0x31ae7366…` |
| 2025-08-19 21:00:10 | Splitter | `addDistribution("data" → 0xa722…, 100)` | `0x0cd34daf…` |
| 2025-08-20 06:44 | Vault | Upgrade v2 (adds `adminWithdraw`) | `0xd81a8c7b…` |
| 2025-08-20 19:37 | Vault | Upgrade v3 (removes `adminWithdraw`; never called, per balance reconciliation) | `0x66242435…` |
| 2025-08-26 → 2025-10-29 | Vault | Upgrades v4–v9; `setOgNftParams` ×4; `cleanupReferrals()` (2025-09-23) | (CSV) |
| 2025-09-03 06:46–06:52 | YES | Proxy created; upgraded once 9 blocks later; `initMint()`; 5 admin `mint` calls | `0x55f551f6…`, `0x52bba124…` |
| 2025-09-23 02:29 | Splitter | `setReferralBasisPoints(500)` (from 1000) | `0xe1a3b137…` |
| 2026-01-07 | Vault | Upgrades v10, v11 | (CSV) |
| 2026-02-06 17:31 | Vault | Upgrade v12: **flat 0.25%/day** (unverified; reconstructed) | `0x7ff83136…` |
| 2026-02-06 19:01 | Vault | Upgrade v13: reverts to v11 logic | `0x355c3340…` |
| 2026-02-26 06:15 | Vault | Upgrade v14 (adds `migrate`) | `0xaceb8f41…` |
| 2026-02-26 06:29–06:30 | Vault | `migrate` uid 28 and uid 29 | `0x7a58961f…`, `0x94581c6b…` |
| 2026-03-02 20:29 | Vault | Upgrade v15: rates halved (unverified; reconstructed) | `0xa3c1e208…` |
| 2026-03-26 18:06 | Vault | Upgrade v16 (current): **flat 0.05%/day** (unverified; reconstructed) | `0x08d571d4…` |
| 2026-05-15 | — | Last transaction ever sent by `0x2B4f…` | — |

**No ownership transfer, role revocation, renunciation, or grant to any new party has ever occurred on any of the three contracts** (Verified fact). The only grants after deployment were `YIELDABLE_ROLE` to the Vault on the Splitter (expected wiring) and `COMMERCE_ROLE` to the Vault on YES at construction.
