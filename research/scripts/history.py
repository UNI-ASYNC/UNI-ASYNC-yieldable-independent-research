"""Historical state change-point detection via archive eth_call / eth_getStorageAt / eth_getCode (read-only)."""
import json, os, sys, hashlib
sys.path.insert(0, os.path.dirname(__file__))
from rpc import rpc
from abi import word, k256

R = ["https://bscrpc.pancakeswap.finance", "https://bsc-mainnet.public.blastapi.io", "https://56.rpc.thirdweb.com"]
V = "0x0d252f554cC011D89416414b815d7707bB23cF14"
SP = "0x740e381f4fe7947020511748f4ce6be97c735aa9"
Y = "0xbc4e6d1f42e4baae42c58e0f8c99c2fc88468e07"
IMPL = "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc"

def at(method, params, b):
    try: return rpc(method, params + [hex(b)], rpcs=R)
    except Exception as e:
        s = str(e)
        if "revert" in s: return "REVERT"
        raise

def changes(f, lo, hi, cache=None):
    """Return list of (block, old, new) where f changes in (lo, hi]. Assumes monotone segments between samples."""
    cache = {} if cache is None else cache
    def g(b):
        if b not in cache: cache[b] = f(b)
        return cache[b]
    out = []
    def rec(a, b):
        if g(a) == g(b): return
        if b - a == 1: out.append((b, g(a), g(b))); return
        m = (a + b) // 2
        rec(a, m); rec(m, b)
    rec(lo, hi)
    return out

def first_code_block(addr, lo, hi):
    while hi - lo > 1:
        m = (lo + hi) // 2
        if len(at("eth_getCode", [addr], m)) > 2: hi = m
        else: lo = m
    return hi

if __name__ == "__main__":
    out = {}
    latest = int(rpc("eth_blockNumber", [], rpcs=R), 16)
    vc = first_code_block(V, 56_900_000, 56_975_850); out["vault_creation_block"] = vc
    sc = first_code_block(SP, 56_900_000, 56_975_850); out["splitter_proxy_creation_block"] = sc
    yc = first_code_block(Y, 59_800_000, latest); out["yes_proxy_creation_block"] = yc
    print(out, flush=True)
    for name, addr, start in [("vault", V, vc), ("splitter", SP, sc), ("yes", Y, yc)]:
        f = lambda b, a=addr: at("eth_getStorageAt", [a, IMPL], b)
        out[f"{name}_impl_changes"] = changes(f, start, latest)
        print(name, out[f"{name}_impl_changes"], flush=True)
    # vault accrual rate, minimum deposit (selector-based getters), splitter table hash
    rate = lambda b: at("eth_call", [{"to": V, "data": "0x8e4b01f6" + word(1)}], b)
    out["vault_rate_changes"] = changes(rate, vc + 1, latest); print("rate", out["vault_rate_changes"], flush=True)
    cfg = lambda b: at("eth_call", [{"to": V, "data": "0x79502c55"}], b)
    out["vault_config_changes"] = changes(cfg, vc + 1, latest); print("config", out["vault_config_changes"], flush=True)
    spl = lambda b: at("eth_call", [{"to": V, "data": "0xd9d2d058"}], b)
    out["vault_splitter_ptr_changes"] = changes(spl, vc + 1, latest); print("splitterptr", out["vault_splitter_ptr_changes"], flush=True)
    pz = lambda b: at("eth_call", [{"to": V, "data": "0x5c975abb"}], b)
    out["vault_paused_changes"] = changes(pz, vc + 1, latest); print("paused", out["vault_paused_changes"], flush=True)
    dist = lambda b: hashlib.sha256(at("eth_call", [{"to": SP, "data": "0x" + k256("getAllDistributions()")[:8]}], b).encode()).hexdigest()[:16]
    ch = changes(dist, sc + 1, latest); out["splitter_table_changes"] = ch; print("splitter table", ch, flush=True)
    refbp = lambda b: at("eth_call", [{"to": SP, "data": "0x" + k256("referralBasisPoints()")[:8]}], b)
    out["splitter_refbp_changes"] = changes(refbp, sc + 1, latest); print("refbp", out["splitter_refbp_changes"], flush=True)
    json.dump(out, open(sys.argv[1], "w"), indent=1)
