"""Second pass: upgrade tx details + remaining parameter histories (read-only, rate-limited)."""
import json, os, sys, time, hashlib, datetime as dt, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from rpc import rpc
from abi import k256, word
from history import changes, at, V, SP, Y

R = ["https://bscrpc.pancakeswap.finance", "https://bsc-mainnet.public.blastapi.io", "https://bsc-dataseed.bnbchain.org"]
UPG = "0xbc7cd75a20ee27fd9adebab32041f755214dbc6bffa90cc0225b39da2e5c2d3b"
out_path = sys.argv[1]
out = json.load(open(out_path)) if os.path.exists(out_path) else {}
def save(): json.dump(out, open(out_path, "w"), indent=1)

def blkdate(b):
    return dt.datetime.fromtimestamp(int(rpc("eth_getBlockByNumber", [hex(b), False], rpcs=R)["timestamp"], 16), dt.UTC).isoformat()

log = open(os.path.join(os.path.dirname(out_path), "history.log")).read().splitlines()
vault_changes = eval(log[1][len("vault "):]); yes_changes = eval(log[3][len("yes "):])
rate_changes = eval(log[4][len("rate "):])
creation = {V: 56974764, SP: 56974616, Y: 59844683}

if "upgrades" not in out:
    rows = []
    targets = [(a, b, "creation") for a, b in creation.items()] + [(V, b, "upgrade") for b, _, _ in vault_changes] + [(Y, b, "upgrade") for b, _, _ in yes_changes]
    for addr, b, kind in targets:
        ls = rpc("eth_getLogs", [{"address": addr, "fromBlock": hex(b), "toBlock": hex(b)}], rpcs=R[:1])
        for l in ls:
            if l["topics"][0] != UPG: continue
            h = l["transactionHash"]; tx = rpc("eth_getTransactionByHash", [h], rpcs=R)
            impl = "0x" + l["topics"][1][-40:]
            code = rpc("eth_getCode", [impl, "latest"], rpcs=R)
            try:
                s = json.load(urllib.request.urlopen(urllib.request.Request(f"https://sourcify.dev/server/v2/contract/56/{impl}?fields=compilation,deployment", headers={"User-Agent": "reader"}), timeout=30))
                src = [s.get("match"), (s.get("compilation") or {}).get("fullyQualifiedName"), (s.get("deployment") or {}).get("deployer")]
            except Exception as e: src = ["ERR", str(e)[:60], None]
            rows.append({"contract": addr, "kind": kind, "block": b, "date": blkdate(b), "tx": h, "from": tx["from"], "to": tx["to"], "selector": tx["input"][:10],
                         "new_impl": impl, "impl_code_bytes": len(code) // 2 - 1, "impl_code_sha256": hashlib.sha256(bytes.fromhex(code[2:])).hexdigest(), "sourcify": src})
            print(rows[-1], flush=True); time.sleep(0.3)
    out["upgrades"] = rows; save()

if "rate_changes" not in out:
    out["rate_changes"] = [{"block": b, "date": blkdate(b), "old_rate_per_sec_e11": int(o, 16), "new_rate_per_sec_e11": int(n, 16)} for b, o, n in rate_changes]; save()

latest = int(rpc("eth_blockNumber", [], rpcs=R), 16)
def hist(key, f, lo):
    if key in out: return
    print("start", key, flush=True)
    ch = changes(f, lo, latest)
    out[key] = [{"block": b, "date": blkdate(b), "old": o, "new": n} for b, o, n in ch]; save(); print(key, out[key], flush=True)

GAD = "0x" + k256("getAllDistributions()")[:8]
from abi import words, addr, dec_string
def table(b):
    r = at("eth_call", [{"to": SP, "data": GAD}], b)
    w = words(r); base = int(w[0], 16) // 32; n = int(w[base], 16); B = base + 1; out = []
    for i in range(n):
        off = int(w[B + i], 16) // 32 + B
        out.append((dec_string(r, off * 32 + int(w[off], 16)), addr(w[off + 1]), int(w[off + 2], 16), int(w[off + 3], 16)))
    return json.dumps(out)
hist("splitter_table_changes", table, creation[SP] + 1)
hist("splitter_refbp_changes", lambda b: at("eth_call", [{"to": SP, "data": "0x" + k256("referralBasisPoints()")[:8]}], b), creation[SP] + 1)
hist("vault_splitter_ptr_changes", lambda b: at("eth_call", [{"to": V, "data": "0xd9d2d058"}], b), creation[V] + 1)
hist("vault_paused_changes", lambda b: at("eth_call", [{"to": V, "data": "0x5c975abb"}], b), creation[V] + 1)
hist("vault_config_min_and_timemult_changes", lambda b: (lambda r: "REVERT" if r == "REVERT" else "min=%d,timeMult=%d" % (int(words(r)[2], 16), int(words(r)[3], 16)))(at("eth_call", [{"to": V, "data": "0x79502c55"}], b)), creation[V] + 1)
hist("vault_mindeposit_changes", lambda b: at("eth_call", [{"to": V, "data": "0xfcab2e14" + word("0x000000000000000000000000000000000000dEaD")}], b), creation[V] + 1)
# role holders over time for the known admin/upgrader addresses
for cn, ca, lo in [("vault", V, creation[V]), ("splitter", SP, creation[SP]), ("yes", Y, creation[Y])]:
    for rn, rv in [("admin", "0" * 64), ("upgrader", k256("UPGRADER_ROLE") if cn != "yes" else word(1))]:
        for who in ["0x2B4fCc7a2b80ac4C0093C56F0Bd3023E3078A347", "0xE1B8dc9924f453c299d1a43Bd8A574FB41461555"]:
            hist(f"role_{cn}_{rn}_{who[:8]}", lambda b, ca=ca, rv=rv, who=who: at("eth_call", [{"to": ca, "data": "0x91d14854" + rv + word(who)}], b), lo + 1)
print("done", flush=True)
