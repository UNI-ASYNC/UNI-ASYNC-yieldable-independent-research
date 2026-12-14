"""Build CONTRACT_CONTROL_HISTORY.csv: every administrative event on Vault, Splitter and YES (no network except receipts/tx input)."""
import csv, json, os, sys, datetime as dt
sys.path.insert(0, os.path.dirname(__file__))
from rpc import rpc
from abi import k256
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = "0x0d252f554cc011d89416414b815d7707bb23cf14"; SP = "0x740e381f4fe7947020511748f4ce6be97c735aa9"; Y = "0xbc4e6d1f42e4baae42c58e0f8c99c2fc88468e07"
NAME = {V: "Vault", SP: "Splitter", Y: "YES NFT"}
R = ["https://bsc-dataseed.bnbchain.org", "https://bsc-dataseed1.defibit.io"]
SIG = {"3659cfe6": "upgradeTo(address)", "4f1ef286": "upgradeToAndCall(address,bytes)", "2f2ff15d": "grantRole(bytes32,address)", "d547741f": "revokeRole(bytes32,address)",
       "36568abe": "renounceRole(bytes32,address)", "1068361f": "migrate(address,address)", "24ce87ec": "setTimeMultiplier(uint256)", "aaab0737": "setSplitterContract(address)",
       "ba28ffc8": "setOgNftParams(uint256,uint256)", "8456cb59": "pause()", "3f4ba83a": "unpause()", "e78ec42e": "setMinimumDeposit(uint256)",
       k256("updateDistribution(string,address,uint256)")[:8]: "updateDistribution(string,address,uint256)", k256("addDistribution(string,address,uint256)")[:8]: "addDistribution(string,address,uint256)",
       k256("toggleDistribution(string,bool)")[:8]: "toggleDistribution(string,bool)", k256("setReferralBasisPoints(uint256)")[:8]: "setReferralBasisPoints(uint256)",
       k256("setYieldableContract(address)")[:8]: "setYieldableContract(address)", "6a627842": "mint(address)", "e0737f7a": "initMint()", "d77496e8": "cleanupReferrals()"}
ROLE = {"0" * 64: "DEFAULT_ADMIN_ROLE", k256("UPGRADER_ROLE"): "UPGRADER_ROLE", k256("YIELDABLE_ROLE"): "YIELDABLE_ROLE",
        "0" * 63 + "1": "UPGRADER_ROLE(0x01, YES)", "0" * 63 + "2": "COMMERCE_ROLE(0x02, YES)"}
def iso(ts): return dt.datetime.fromtimestamp(ts, dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
rows = []
def add(contract, date, block, tx, actor, action, detail, effect, source):
    rows.append({"contract": contract, "date_utc": date, "block": block, "tx_hash": tx, "actor": actor, "action": action, "detail": detail, "control_effect": effect, "source": source})

A = "0x2b4fcc7a2b80ac4c0093c56f0bd3023e3078a347"; B = "0xe1b8dc9924f453c299d1a43bd8a574fb41461555"
# constructor-time grants (proxy constructors call initialize(); msg.sender = deployer)
for c, tx, blk, date, grants in [
    (V, "0x239a2a55c3e5f83c3c65b090687bb32cd8907d784b9090f871b7b42080f54620", 56974764, "2025-08-09T08:45:44Z",
     [("DEFAULT_ADMIN_ROLE", A), ("DEFAULT_ADMIN_ROLE", B), ("UPGRADER_ROLE", A)]),
    (SP, "0x1b76d400e67ca95ef76e2b429ac7659ee9dd86cca813b372f0baf62f9b426d94", 56974616, "2025-08-09T08:43:53Z",
     [("DEFAULT_ADMIN_ROLE", A), ("DEFAULT_ADMIN_ROLE", B), ("UPGRADER_ROLE", A)]),
    (Y, "0x55f551f65d54674d5bc917ef156a97ffa9cf76a2306db801bc0a09509c2952f0", 59844683, "2025-09-03T06:46:35Z",
     [("DEFAULT_ADMIN_ROLE", A), ("UPGRADER_ROLE(0x01, YES)", A), ("COMMERCE_ROLE(0x02, YES)", V)])]:
    for r, who in grants:
        add(NAME[c], date, blk, tx, A, "constructor initialize(): role granted", f"{r} -> {who}", f"{who} gains {r}" + (" (hard-coded address)" if who == B else ""), "RoleGranted event in proxy creation tx (logs read 2026-12-12)")
d = json.load(open(os.path.join(ROOT, "evidence/chain/eoa/AdminDeployer.json")))
for t in d["txs"]:
    to = (t["to"] or "").lower()
    if to not in NAME: continue
    tx = rpc("eth_getTransactionByHash", [t["tx"]], rpcs=R); inp = tx["input"]; s = inp[2:10]
    fn = SIG.get(s, "0x" + s); detail = ""; eff = ""
    if s in ("3659cfe6", "4f1ef286"): detail = "new implementation 0x" + inp[34:74]; eff = "logic replaced"
    elif s in ("2f2ff15d", "d547741f", "36568abe"): detail = f"{ROLE.get(inp[10:74], inp[10:74])} -> 0x{inp[98:138]}"; eff = "role change"
    elif s == "1068361f": detail = f"0x{inp[34:74]} -> 0x{inp[98:138]}"; eff = "user position reassigned"
    elif s in ("e78ec42e", "24ce87ec"): detail = str(int(inp[10:74], 16)); eff = "parameter"
    elif s == "aaab0737" or s == SIG and False: detail = "0x" + inp[34:74]; eff = "deposit routing pointer"
    elif "Distribution" in fn or "Referral" in fn:
        from abi import words, dec_string
        body = "0x" + inp[10:]; w = words(body)
        try: detail = str(int(w[0], 16)) + " bps" if "Referral" in fn else f"{dec_string(body, int(w[0], 16))} -> 0x{w[1][-40:]} @ {int(w[2], 16)} bps"
        except Exception: detail = "calldata " + inp[:74]
        eff = "allocation/destination change"
    else: eff = "parameter/administration"
    add(NAME[to], iso(t["ts"]), t["bn"], t["tx"], A, fn, detail, eff, "admin EOA tx (nonce-bisection trace, complete 0..145)")
rows.sort(key=lambda r: (r["date_utc"], r["block"]))
with open(os.path.join(ROOT, "CONTRACT_CONTROL_HISTORY.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
import collections
print(len(rows), collections.Counter((r["contract"], r["action"]) for r in rows).most_common())
