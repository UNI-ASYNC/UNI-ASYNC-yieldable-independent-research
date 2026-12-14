"""Classify each verified implementation: byte-exact (after inserting the true immutable value) vs requires metadata normalisation."""
import json, subprocess, sys, os, glob, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOLC = sys.argv[1]
def compile_(sf, patches=()):
    r = json.load(open(sf)); meta = r["metadata"] if isinstance(r["metadata"], dict) else json.loads(r["metadata"])
    tf, tn = list(meta["settings"]["compilationTarget"].items())[0]
    st = {k: v for k, v in meta["settings"].items() if k != "compilationTarget"}
    st["outputSelection"] = {tf: {tn: ["evm.deployedBytecode.object", "evm.deployedBytecode.immutableReferences"]}}
    src = {p: {"content": s["content"]} for p, s in r["sources"].items()}
    for a, b in patches: src[tf]["content"] = src[tf]["content"].replace(a, b)
    o = json.loads(subprocess.run([SOLC, "--standard-json"], input=json.dumps({"language": meta["language"], "sources": src, "settings": st}).encode(), capture_output=True).stdout)
    ev = o["contracts"][tf][tn]["evm"]["deployedBytecode"]
    return bytearray(bytes.fromhex(ev["object"])), ev.get("immutableReferences") or {}
def tail(b): n = int.from_bytes(b[-2:], "big"); return n + 2
rows = []
for d in sorted(glob.glob(os.path.join(ROOT, "evidence/contracts/*_0x*"))):
    sf = os.path.join(d, "sourcify_full.json"); addr = d.rsplit("_", 1)[1].lower()
    if not os.path.exists(sf) or "VaultProxy" in d or "VaultImpl_0x336" in d: continue
    hx = os.path.join(ROOT, "evidence/chain", f"{addr}.runtime.hex")
    cand = [f for f in glob.glob(os.path.join(ROOT, "evidence/chain/*.runtime.hex")) if os.path.basename(f).lower().startswith(addr)]
    if not cand: continue
    chain = bytes.fromhex(open(cand[0]).read().strip()[2:])
    comp, imm = compile_(sf)
    for refs in imm.values():
        for ref in refs: comp[ref["start"]:ref["start"] + ref["length"]] = chain[ref["start"]:ref["start"] + ref["length"]]
    imm_vals = sorted({chain[ref["start"]:ref["start"] + ref["length"]].hex()[-40:] for refs in imm.values() for ref in refs})
    exact = bytes(comp) == chain
    code_eq = bytes(comp)[:-tail(comp)] == chain[:-tail(chain)]
    rows.append({"contract_dir": os.path.basename(d), "address": addr, "byte_exact_with_immutables": exact, "executable_identical_metadata_differs": (not exact) and code_eq,
                 "immutable_values_equal_own_address": all(v == addr[2:] for v in imm_vals) if imm_vals else "n/a (no immutables)",
                 "sourcify": json.load(open(sf)).get("match")})
    print(rows[-1], flush=True)
json.dump(rows, open(os.path.join(ROOT, "evidence/pass2/bytecode_exactness.json"), "w"), indent=1)
