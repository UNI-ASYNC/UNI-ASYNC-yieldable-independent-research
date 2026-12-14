"""Recompile a Sourcify-verified contract with a local solc and compare to on-chain runtime bytecode.
Usage: compile_compare.py <solc.exe> <sourcify_full.json> <onchain_runtime_hex_file> [patch_from=patch_to ...]
Patches are literal source substitutions applied to the main contract file (used to test hypotheses about unverified versions)."""
import json, subprocess, sys, hashlib

def strip_meta(b):
    n = int.from_bytes(b[-2:], "big")
    return b[:-(n + 2)] if 0 < n < 200 else b

def main():
    solc, sf, onchain = sys.argv[1], sys.argv[2], sys.argv[3]
    patches = [p.split("=>", 1) for p in sys.argv[4:]]
    r = json.load(open(sf))
    meta = r["metadata"] if isinstance(r["metadata"], dict) else json.loads(r["metadata"])
    target_file, target_name = list(meta["settings"]["compilationTarget"].items())[0]
    settings = {k: v for k, v in meta["settings"].items() if k != "compilationTarget"}
    settings["outputSelection"] = {target_file: {target_name: ["evm.deployedBytecode.object", "evm.deployedBytecode.immutableReferences"]}}
    sources = {p: {"content": s["content"]} for p, s in r["sources"].items()}
    main_path = target_file
    for a, b in patches:
        c = sources[main_path]["content"]
        assert c.count(a) >= 1, f"patch text not found: {a}"
        sources[main_path]["content"] = c.replace(a, b)
    inp = {"language": meta["language"], "sources": sources, "settings": settings}
    out = subprocess.run([solc, "--standard-json"], input=json.dumps(inp).encode(), capture_output=True).stdout
    o = json.loads(out)
    errs = [e for e in o.get("errors", []) if e["severity"] == "error"]
    if errs: print("COMPILE ERRORS", errs[:3]); sys.exit(1)
    ev = o["contracts"][target_file][target_name]["evm"]["deployedBytecode"]
    comp = bytes.fromhex(ev["object"])
    chain = bytes.fromhex(open(onchain).read().strip()[2:])
    # mask immutables in both
    comp_m, chain_m = bytearray(comp), bytearray(chain)
    for refs in (ev.get("immutableReferences") or {}).values():
        for ref in refs:
            s, l = ref["start"], ref["length"]
            comp_m[s:s + l] = b"\0" * l
            if len(chain_m) >= s + l: chain_m[s:s + l] = b"\0" * l
    a, b = strip_meta(bytes(comp_m)), strip_meta(bytes(chain_m))
    res = {"target": f"{target_file}:{target_name}", "compiled_len": len(comp), "onchain_len": len(chain),
           "exact_full": comp == chain, "match_excl_metadata_and_immutables": a == b,
           "compiled_sha256": hashlib.sha256(comp).hexdigest(), "onchain_sha256": hashlib.sha256(chain).hexdigest(),
           "patches": [f"{x} => {y}" for x, y in patches]}
    if a != b:
        diff = [i for i in range(min(len(a), len(b))) if a[i] != b[i]]
        res["first_diff_offset"] = diff[0] if diff else None
        res["n_diff_bytes"] = len(diff) + abs(len(a) - len(b))
    print(json.dumps(res))

if __name__ == "__main__":
    main()
