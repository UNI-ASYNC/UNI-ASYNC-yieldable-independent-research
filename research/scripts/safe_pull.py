"""Pull public Safe Transaction Service data (read-only GET)."""
import json, sys, time, urllib.request, os
BASE = "https://api.safe.global/tx-service/bnb/api/v1"
H = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0)", "Accept": "application/json"}

def get(url):
    for i in range(5):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=60))
        except Exception as e:
            err = e; time.sleep(2 + 2 * i)
    raise err

def pages(url):
    out = []
    while url:
        d = get(url); out += d.get("results", []); url = d.get("next"); time.sleep(0.4)
    return out

if __name__ == "__main__":
    safe, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    res = {"info": get(f"{BASE}/safes/{safe}/")}
    try: res["creation"] = get(f"{BASE}/safes/{safe}/creation/")
    except Exception as e: res["creation"] = str(e)
    for ep in ["multisig-transactions", "transfers", "module-transactions"]:
        try: res[ep] = pages(f"{BASE}/safes/{safe}/{ep}/?limit=100")
        except Exception as e: res[ep] = str(e)
        print(ep, len(res[ep]) if isinstance(res[ep], list) else res[ep])
    json.dump(res, open(os.path.join(outdir, f"safe_{safe}.json"), "w"), indent=1)
