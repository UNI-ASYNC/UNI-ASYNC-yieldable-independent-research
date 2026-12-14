"""Build EVIDENCE_MANIFEST.csv: SHA-256 of every evidence file, script and deliverable, with provenance."""
import csv, hashlib, os, datetime as dt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROV = [
    ("evidence/repos/yieldable-api-clean", "git clone https://github.com/CryptoFNK/yieldable-api-clean (commit 516bb43b)", "GitHub"),
    ("evidence/repos/yieldable-tokens", "git clone https://github.com/yieldable/yieldable-tokens (commit 8183bf2c)", "GitHub"),
    ("evidence/contracts/reconstructed", "Reconstructed by this review (see header in each file)", "Derived"),
    ("evidence/contracts", "Sourcify v2 API https://sourcify.dev/server/v2/contract/56/<address>?fields=all", "Sourcify"),
    ("evidence/chain/safe", "Safe Transaction Service https://api.safe.global/tx-service/bnb/api/v1/safes/<addr>/", "Safe Tx Service"),
    ("evidence/chain/events", "BSC JSON-RPC receipts/blocks (bsc-dataseed, thirdweb); tx hashes located via Safe service or vault ledger timestamps", "BSC RPC"),
    ("evidence/chain/eoa", "BSC archive JSON-RPC nonce bisection + receipts", "BSC RPC"),
    ("evidence/chain", "BSC JSON-RPC eth_getCode/eth_call/eth_getStorageAt (latest + archive)", "BSC RPC"),
    ("evidence/web/wayback", "Internet Archive Wayback Machine snapshots (id_ raw)", "Wayback"),
    ("evidence/web", "Direct HTTPS fetch / PDF text extraction", "Web"),
    ("scripts", "Analysis scripts written for this review (read-only)", "Derived"),
]
def prov(rel):
    for p, d, k in PROV:
        if rel.replace("\\", "/").startswith(p): return d, k
    return "Deliverable of this review", "Report"
rows = []
skip_dirs = {".git"}
for base in ["evidence", "scripts", "."]:
    top = os.path.join(ROOT, base)
    for dp, dn, fn in os.walk(top):
        dn[:] = [d for d in dn if d not in skip_dirs and not (base == "." and d in ("evidence", "scripts", "__pycache__"))]
        if "__pycache__" in dp: continue
        if base == "." and dp != top: continue
        for f in sorted(fn):
            if f == "EVIDENCE_MANIFEST.csv": continue
            p = os.path.join(dp, f); rel = os.path.relpath(p, ROOT).replace("\\", "/")
            h = hashlib.sha256(open(p, "rb").read()).hexdigest()
            d, k = prov(rel)
            rows.append({"path": rel, "bytes": os.path.getsize(p), "sha256": h, "source_type": k, "provenance": d,
                         "recorded_utc": dt.datetime.fromtimestamp(os.path.getmtime(p), dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")})
with open(os.path.join(ROOT, "EVIDENCE_MANIFEST.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(len(rows), "files")
