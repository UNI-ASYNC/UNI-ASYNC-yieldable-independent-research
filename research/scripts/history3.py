"""Dense-sampling change detection (fixes the A->B->A blind spot of endpoint bisection). Read-only archive calls."""
import json, os, sys, time, datetime as dt
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(__file__))
from rpc import rpc
from abi import k256, word, words, addr, dec_string

R = ["https://bscrpc.pancakeswap.finance", "https://bsc-mainnet.public.blastapi.io"]
V = "0x0d252f554cC011D89416414b815d7707bB23cF14"; SP = "0x740e381f4fe7947020511748f4ce6be97c735aa9"; Y = "0xbc4e6d1f42e4baae42c58e0f8c99c2fc88468e07"
A = "0x2B4fCc7a2b80ac4C0093C56F0Bd3023E3078A347"; B = "0xE1B8dc9924f453c299d1a43Bd8A574FB41461555"; SAFE = "0x0Baf38dC7FcA07A58c64F657ffCcB471da1DE0a4"
IMPL = "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc"
GAD = "0x" + k256("getAllDistributions()")[:8]

def call(to, data, b):
    try: return rpc("eth_call", [{"to": to, "data": data}, hex(b)], rpcs=R)
    except Exception as e:
        if "revert" in str(e).lower(): return "REVERT"
        raise
def cfg(b):
    r = call(V, "0x79502c55", b)
    if r == "REVERT": return r
    w = words(r); return f"min={int(w[2],16)/1e18:g},timeMult={int(w[3],16)}"
def table(b):
    r = call(SP, GAD, b)
    w = words(r); base = int(w[0], 16) // 32; n = int(w[base], 16); Bq = base + 1; out = []
    for i in range(n):
        off = int(w[Bq + i], 16) // 32 + Bq
        out.append((dec_string(r, off * 32 + int(w[off], 16)), addr(w[off + 1]), int(w[off + 2], 16), int(w[off + 3], 16)))
    return json.dumps(out)
def roles(c, upg):
    def f(b):
        out = []
        for rn, rv in [("admin", "0" * 64), ("upgrader", upg)]:
            for who in (A, B, SAFE):
                r = call(c, "0x91d14854" + rv + word(who), b)
                out.append(f"{rn}:{who[:6]}={'REV' if r=='REVERT' else int(r,16)}")
        return ",".join(out)
    return f
def impl(c): return lambda b: rpc("eth_getStorageAt", [c, IMPL, hex(b)], rpcs=R)[-40:]

SERIES = {
    "vault_min_timemult": (cfg, 56974765, 74325566, 20000),
    "vault_roles": (roles(V, k256("UPGRADER_ROLE")), 56974765, None, 200000),
    "splitter_table": (table, 56974617, None, 200000),
    "splitter_refbp": (lambda b: call(SP, "0x" + k256("referralBasisPoints()")[:8], b), 56974617, None, 200000),
    "splitter_roles": (roles(SP, k256("UPGRADER_ROLE")), 56974617, None, 200000),
    "yes_roles": (roles(Y, word(1)), 59844684, None, 200000),
    "vault_paused": (lambda b: call(V, "0x5c975abb", b), 56974765, None, 200000),
}

def run(name, f, lo, hi, step):
    cache = {}
    def g(b):
        if b not in cache:
            for i in range(5):
                try: cache[b] = f(b); break
                except Exception as e:
                    if i == 4: raise
                    time.sleep(3 * (i + 1))
        return cache[b]
    pts = list(range(lo, hi, step)) + [hi]
    with ThreadPoolExecutor(3) as ex: list(ex.map(g, pts))
    changes = []
    def rec(a, b):
        if g(a) == g(b): return
        if b - a == 1: changes.append((b, g(a), g(b))); return
        m = (a + b) // 2; rec(a, m); rec(m, b)
    for a, b in zip(pts, pts[1:]): rec(a, b)
    return changes

if __name__ == "__main__":
    out_path = sys.argv[1]
    out = json.load(open(out_path)) if os.path.exists(out_path) else {}
    latest = int(rpc("eth_blockNumber", [], rpcs=R), 16)
    for name, (f, lo, hi, step) in SERIES.items():
        if name in out: continue
        print("start", name, flush=True)
        ch = run(name, f, lo, hi or latest, step)
        res = []
        for b, o, n in ch:
            ts = int(rpc("eth_getBlockByNumber", [hex(b), False], rpcs=R + ["https://bsc-dataseed.bnbchain.org"])["timestamp"], 16)
            res.append({"block": b, "date": dt.datetime.fromtimestamp(ts, dt.UTC).isoformat(), "old": o, "new": n})
        out[name] = {"sample_step": step, "range": [lo, hi or latest], "initial": None, "changes": res}
        json.dump(out, open(out_path, "w"), indent=1)
        print(name, len(res), "changes", flush=True)
    print("done", flush=True)
