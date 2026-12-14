"""Insert the generated onward-flow section (§5) into FINANCIAL_RECONCILIATION.md (idempotent)."""
import os, re, subprocess, sys, json, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
gen = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "scripts", "onward_flows.py")], capture_output=True, text=True, encoding="utf-8").stdout
traced = sorted(json.load(open(f))["label"] for f in glob.glob(os.path.join(ROOT, "evidence/chain/eoa/*.json")))
pending = [x for x in ["VitruveoTreasuryV2", "Operations", "Investment", "Support", "Development", "Marketing", "AdminDeployer"] if x not in traced]
notes = f"""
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

Traces pending at the time of writing: {', '.join(pending) if pending else 'none'}. The Data wallet (877 transactions) was not traced.
"""
p = os.path.join(ROOT, "FINANCIAL_RECONCILIATION.md")
s = open(p, encoding="utf-8").read()
start = s.index("## 5. Onward flows from allocation wallets"); end = s.index("## 6. Parameter and control history")
s = s[:start] + gen.strip() + "\n" + notes + "\n" + s[end:]
open(p, "w", encoding="utf-8").write(s)
print("inserted; pending:", pending)
