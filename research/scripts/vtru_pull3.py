"""Third pass: complete Vitruveo-chain records for the VTRU custody chain (read-only, public Blockscout API)."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from vtru_probe import get, pages
A = {
 "treasury_ms_bd48": "0xbd48BCc0f11d851448Ef99c2D8189934cE721BC3",
 "hop_8D82": "0x8D8258bd0aC3cb37e0F7e1c27B867475d4a9330D",
 "creator_b15d": "0xb15d66B66a2ac9ff29762aDae4B80D4705CA406F",
 "yieldable_ms_75c4": "0x75c416c07823425200427b0e3Ff7E0413E7c75c4",
 "disburser_965e": "0x965e0F3bd11548dB93ac5E8d2Cc41D5C84038F22",
 "ts_signer_dd1c": "0xdd1c50f02a99c6de666f7909d1b40a6060318200",
 "ts_signer_9771": "0x9771a40ae9c038961171659bafa189f301dd8851",
 "ts_signer_e635": "0xe635275ef4b9b27422a0ebe4a32c2bb5f50befd7",
 "yms_signer_3711": "0x37119042c26966f2ce18b80f15c269bc9da0fc8a",
 "funder_FEE12": "0xFEE12cDd564E6feB0e5BdE4Caa5B1FD769d40Fb3",
}
if __name__ == "__main__":
    out = {}
    for k, a in A.items():
        info = get(f"/addresses/{a}") or {}
        out[k] = {"address": a, "info": info, "counters": get(f"/addresses/{a}/counters"),
                  "txs": pages(f"/addresses/{a}/transactions", maxp=40), "internal": pages(f"/addresses/{a}/internal-transactions", maxp=40),
                  "logs": pages(f"/addresses/{a}/logs", maxp=20), "token_transfers": pages(f"/addresses/{a}/token-transfers", maxp=20)}
        o = out[k]; print(k, "txs", len(o["txs"]), "int", len(o["internal"]), "logs", len(o["logs"]), "tt", len(o["token_transfers"]), "bal", int(info.get("coin_balance") or 0) / 1e18, flush=True)
        time.sleep(0.5)
    json.dump(out, open(sys.argv[1], "w"), indent=1)
