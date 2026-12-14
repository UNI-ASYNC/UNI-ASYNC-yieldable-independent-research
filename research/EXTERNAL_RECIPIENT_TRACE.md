# External Recipient Trace — USDT Leaving the Yieldable Allocation Wallets

> Public research edition. Earlier figures are superseded where specified in [third-pass corrections](FINAL_EVIDENCE_LIMITATIONS.md) and [publication notes](PUBLICATION_NOTES.md). Supporting evidence import is incomplete.

**Scope.** Every USDT transfer from the seven traced allocation wallets (vitruveo-treasury v2, Operations, Investment, Support, Development, Marketing, plus the Treasury Safe's external payment) to an address outside the Yieldable wallet set. Data: `EXTERNAL_RECIPIENT_TRACE.csv` (one row per recipient), `evidence/pass2/external_recipients_classified.csv`, and second-hop traces in `evidence/pass2/hop2/`.

**Method.**
- **First hop:** recipients were taken from the complete outflow traces (nonce bisection plus receipts).
- **Classification:** each recipient was classed by bytecode and Sourcify name.
- **Second hop:** every EOA recipient with nonce ≤ 5, plus the largest higher-nonce EOA, had all its outgoing transactions traced from the block of first receipt.
- **Third hop:** traced where a second-hop destination was a fresh single-use address.

**Correction to the first pass:** the total is **136,394.93 USDT to 111 recipients**. The earlier ~125,700 figure predated the Development-wallet trace. The Treasury Safe's 754 USDT to `0x2999A78a…` is outside this total and covered in FINANCIAL_RECONCILIATION.md §3.

## 1. First hop: what kind of address received the money (Verified fact)

| Class | Recipients | USDT | Treatment |
|---|---:|---:|---|
| EOAs (incl. 4 with EIP-7702 delegation) | 99 | 102,665.28 | Traced at hop 2 (see §2) |
| Contracts, unverified or other | 4 | 14,227.69 | `0x8a3d…ba4c` 12,698 (from Investment; also received XRP, BTCB); `0x9906…d086` 1,159.31; `0xc590…f02b` 10; plus one other. **Not identifiable**; final destination unknown |
| **Cross-chain bridges** | 3 | 9,572.94 | Mayan forwarder `0x87a2…f56e` (5,112.06), Symbiosis MetaRouter `0x4448…25d5` (3,327.17), Bridgers `0xb685…895b` (1,133.70). **Destination is off-BSC**; the receiving chain and address are not traceable without the bridge's off-chain records or the destination chain's data |
| **DEX pools (swap legs)** | 3 | 9,159.01 | PancakeSwap V3 USDT/WBNB and USDT/BTCB pools: the input side of the Investment wallet's trades. The swapped tokens came back to Investment. **Not a final recipient**; counting it as one would double-count |
| Vault depositors (off-contract payments) | 2 | 770.02 | uid 2 (325.02), uid 42 (445.00). See CUSTOMER_BALANCE_RECONCILIATION.md |
| **Total** | **111** | **136,394.93** | |

## 2. Second and third hops for EOA recipients (Verified fact)

88 EOA recipients were traced. They received **99,200.31 USDT (96.6% of EOA-received value)**.

| Outcome | Recipients | USDT attributable | Detail |
|---|---:|---:|---|
| **Forwarded exactly the amount received to collection wallet `0xe647…3b10`** | 78 | **88,466.40** | Every one forwarded exactly its receipt, none more, usually in a single transaction (most have nonce 1) |
| Forwarded via an intermediate single-use address to the same collector | 1 (`0x6e92…e9f2`, nonce 44) | up to 8,310.00 | `0x6e92…` received 8,411 from Investment and Support, mixed with other funds, and sent 8,310 to `0xdb20…14ec` (nonce 1). That address sent 8,310 on to `0xe647…` (tx `0xae92ec66805b…`). Its remaining outflows went to `0x8cda…a795` (599, unverified proxy) and `0x767f…445e` (270) |
| To a MetaWallet smart-wallet contract `0x233c…b4cd` (verified `MetaWallet`; holds 161k USDT; a pooled wallet, purpose unknown) | 3 | 1,119.56 | |
| To `0xdc9a…c28b` (unverified contract; it is also a first-hop recipient, so **counted once** at hop 1) | 1 | 440.99 | |
| To vault depositor uid 6 `0xe51d…1092` | 1 | 400.00 | A Yieldable depositor (and referrer) received USDT at the second hop |
| No USDT outflow found, yet balance is 0 | 4 | 362.35 | Funds most likely left via `transferFrom` by an approved spender, which a nonce trace cannot see (limitation) |
| **Traced total** | **88** | **99,200.31** | |

The 11 untraced EOAs received 3,464.98 USDT. Each has nonce 11–243 (active wallets), so a full trace would be costly on free endpoints. They include `0xABBA…dc59` (2.39), the "DemoTest" co-signer (ADDRESS_RELATIONSHIPS.md).

### The collection wallet `0xe647b0db71985b26a1562be585bf270ea4023b10`
- EOA with **nonce 44,107** and about **676,000 USDT** at the cut-off. It receives one-time forwards from many single-use addresses, which is the standard behaviour of a custodial service's deposit system: per-customer deposit addresses swept to a central hot wallet.
- **No public label was found** (web search; Sourcify n/a). BscScan, which carries exchange labels, refuses automated access, and the Etherscan V2 API requires a paid plan for BSC.
- **Supported inference:** the 89 recipients that reached `0xe647…` are deposit addresses at a single custodial platform, most likely a centralised exchange. Public tracing ends there. Beneficial owners can be established only from the platform's own records, through lawful process.

## 3. Where the 136,394.93 USDT ended up (avoiding double-counting)

| Final category | USDT | Share |
|---|---:|---:|
| Custodial collection wallet 0xe647… (2–3 hops) | 96,081.11 | 70.4% |
| Unidentified contracts (0x8a3d…, 0x9906…, 0xc590…, 0xdc9a…, MetaWallet 0x233c…, 0x8cda…) | 16,337.12 | 12.0% |
| Cross-chain bridges (destination off-BSC) | 9,572.94 | 7.0% |
| DEX swap legs (value returned to Investment as tokens) | 9,159.01 | 6.7% |
| Untraced active EOAs (11) | 3,464.98 | 2.5% |
| Yieldable depositors (770.02 direct + 400.00 at hop 2) | 1,170.02 | 0.9% |
| Recipients emptied without a traceable outflow (likely transferFrom) | 362.35 | 0.3% |
| Other EOA (0x767f…) | 247.41 | 0.2% |
| **Total** | **136,394.94** | |

`0x6e92…` mixed 8,411 USDT of Yieldable funds with other money, then sent 9,179 out. Its Yieldable share is allocated **pro rata** across those outflows: 7,614.71 to the collector path, 548.88 to `0x8cda…`, 247.41 to `0x767f…`. On a last-in-first-out view, up to the full 8,310 could have reached the collector, which would make the collector figure up to 96,776.40. The total differs from 136,394.93 only by rounding of the amounts shown to two decimals.

## 4. Findings
1. **Verified fact.** About 70–71% of the USDT paid from Yieldable allocation wallets to outside addresses reached a single high-volume collection wallet. It got there through 79 deposit-style addresses that forwarded exactly what they received.
2. **Supported inference.** That wallet belongs to a custodial platform (most likely an exchange). The funds were therefore cashed out or held at that platform. On-chain records cannot identify whose accounts they were.
3. **Verified fact.** About 7% left BSC through bridges, about 7% was swap legs (not value leaving), and about 12% went to unidentified contracts.
4. **Verified fact.** No traced recipient is the admin EOA, a Treasury signer, a Vitruveo Safe owner, or a Vertical Foundation contract. One second-hop recipient is a Yieldable depositor (uid 6, 400 USDT).
5. **Evidence gaps.**
   - The identity of the collector and of the deposit-address holders.
   - Bridge destinations.
   - The 11 active EOAs not traced.
   - Outflows via `transferFrom` (the four zero-balance recipients).
