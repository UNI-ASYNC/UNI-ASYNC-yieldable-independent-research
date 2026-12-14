"""Read-only queries to the public Vitruveo Blockscout API (explorer.vitruveo.ai) for address relationships."""
import json, os, sys, time, urllib.request, urllib.parse
B = "https://explorer.vitruveo.ai/api/v2"
H = {"User-Agent": "Mozilla/5.0 (research; read-only)", "Accept": "application/json"}
def get(path, params=None):
    url = B + path + (("?" + urllib.parse.urlencode(params)) if params else "")
    for i in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=40))
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            time.sleep(2 + 2 * i)
        except Exception: time.sleep(2 + 2 * i)
    return {"error": url}
def pages(path, params=None, maxp=20):
    out, p = [], dict(params or {})
    for _ in range(maxp):
        d = get(path, p)
        if not d or "items" not in d: break
        out += d["items"]
        if not d.get("next_page_params"): break
        p.update(d["next_page_params"]); time.sleep(0.3)
    return out

ADDR = {
 "admin_2B4f": "0x2B4fCc7a2b80ac4C0093C56F0Bd3023E3078A347", "admin2_E1B8": "0xE1B8dc9924f453c299d1a43Bd8A574FB41461555",
 "vitruveo_treasury_v2_1900": "0x1900cf423cD5a69340A6482979DdA0da29Ce9093", "vitruveo_safe_v1_33Ad": "0x33Ad01C7ea2878933391C1192Ba108dc15867037",
 "treasury_safe_0Baf": "0x0Baf38dC7FcA07A58c64F657ffCcB471da1DE0a4", "investment_C43f": "0xC43fA4F44E58C3e01e6148242eBdFDff920B02cC",
 "support_E42F": "0xE42F3A5c4e0b73a026e70e65A17Daf78F0e4E24c", "operations_903d": "0x903dF903CD3fafFC32beAf78127ca5193DFCadce",
 "development_bacC": "0xbacCDa0DD59D5121ed13c85c802dD03D12382a6E", "marketing_Dd0d": "0xDd0dE6583E49e2a9890a0da010Ec1036965f71f5",
 "data_a722": "0xa722cDBEC2be4ce92B83f403e3924bEb344AFe5B",
 "tsafe_owner_A454": "0xA454912C1C780E14Ab8459B81BA770f33faa43bc", "tsafe_owner_13FA": "0x13FA21FA21DFE8d1f6D24b674C841902937A02D9",
 "tsafe_owner_CB27": "0xCB27Fc2162d72527bc069DC35CaFf5a99797Efbc", "tsafe_owner_D5e0": "0xD5e04C0d7d496f8eE5A906A35D06adE04bfE341B",
 "tsafe_exowner_F67b": "0xF67b0C99c839d1A8f01874ED4063dB829664Cd57", "tsafe_exowner_6b2C": "0x6b2C6cfCf1b82688494e77FeaA26c8b275cC7544",
 "tsafe_exowner_1585": "0x158570Bc5d52096a60C7898c5E36A07f97BF761f", "tsafe_exowner_6e98": "0x6e98C48c9a37CcE9B5F21E56A76AC8f5DfD55e5c",
 "vsafe_owner_6624": "0x6624A3a9A3Ef54a029353540b92116ae43B36882", "vsafe_owner_1891": "0x189172B6b0023cc5a209695CCBcbf14b1119C2E6",
 "vsafe_owner_1C57": "0x1C57d762D1DeB8DBf8d662F42F1Dd8b2A5e00FC4", "vsafe_owner_9BeE": "0x9BeE574789f4652286B0301278902e9a7871bBB4",
 "vsafe_owner_D722": "0xD722640e39994D82146FE43A8D93869f57545707", "vsafe_owner_d162": "0xd162B388218303282F80c2575de533A88878e2d8",
 "vsafe_owner_123b": "0x123b39A6BEAf2569ABeE3b2354fC3a615eB89BdE", "treasury_754_recipient_2999": "0x2999A78aabfD84673653961c227e0176c737d574",
}
if __name__ == "__main__":
    out_dir = sys.argv[1]; os.makedirs(out_dir, exist_ok=True)
    res = {}
    for k, a in ADDR.items():
        info = get(f"/addresses/{a}")
        cnt = get(f"/addresses/{a}/counters")
        txs = pages(f"/addresses/{a}/transactions", maxp=10) if info and not (isinstance(info, dict) and info.get("error")) else []
        tt = pages(f"/addresses/{a}/token-transfers", maxp=10) if info else []
        res[k] = {"address": a, "info": info, "counters": cnt, "transactions": txs, "token_transfers": tt}
        print(k, "exists" if info else "none", (cnt or {}).get("transactions_count"), "txs", len(txs), "tt", len(tt), "is_contract", (info or {}).get("is_contract"),
              "coin_balance", (info or {}).get("coin_balance"), flush=True)
        time.sleep(0.3)
    json.dump(res, open(os.path.join(out_dir, "vitruveo_address_probe.json"), "w"), indent=1)
