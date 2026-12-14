"""Minimal ABI helpers (read-only)."""
from Crypto.Hash import keccak

def k256(b):
    if isinstance(b, str): b = b.encode()
    h = keccak.new(digest_bits=256); h.update(b); return h.hexdigest()

def sel(sig): return k256(sig)[:8]
def word(x): return hex(x)[2:].rjust(64, "0") if isinstance(x, int) else x.lower().replace("0x", "").rjust(64, "0")
def words(h):
    h = h[2:] if h.startswith("0x") else h
    return [h[i:i + 64] for i in range(0, len(h), 64)]
def addr(w): return "0x" + w[-40:]

def dec_string(h, off):
    w = words(h); i = off // 32; n = int(w[i], 16)
    raw = bytes.fromhex("".join(w[i + 1:i + 1 + (n + 31) // 32]))[:n]
    return raw.decode(errors="replace")
