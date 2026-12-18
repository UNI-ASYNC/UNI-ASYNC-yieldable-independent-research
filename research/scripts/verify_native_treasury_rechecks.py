"""Verify the four captured native transaction fields offline; no network."""
import json
from pathlib import Path
p = Path(__file__).resolve().parents[1] / "evidence/2026-12-18/native-treasury-transaction-rechecks.json"
x = json.loads(p.read_text())
tx = x["transactions"]
assert x["chain_id"] == 1490
expected = ["0x4327d06e3303d32aa24a9431ada8d2f8c945aa216aa0ae8d7764dd85167d6bfd","0xc506114020fe657042bc36535fb3c4727d9e002a3bc031de00919b3bed6222a2","0x3cf4751584e217a0b920c7041a071ebf95f1a932a495bcc2dfc84aeb38199a21","0x78e7af7493946a573e923cce42c7a719dab8c66e7e41dff7947d94a35f82cbf6"]
assert [t["hash"] for t in tx] == expected
assert [int(t["blockNumber"]) for t in tx] == [3061837, 5066789, 5067071, 5067081]
assert all(t["chainId"] == 1490 for t in tx)
assert tx[0]["from"] == "0x8cc8329b64bea229fd56ee2a123a2b0ddf5d0e0a"
assert tx[0]["to"] == tx[1]["from"] == "0xe635275ef4b9b27422a0ebe4a32c2bb5f50befd7"
assert int(tx[0]["value"]) == 5*10**18
assert tx[1]["to"] == tx[2]["to"] == "0xbd48bcc0f11d851448ef99c2d8189934ce721bc3"
data=tx[1]["input"][10:]
assert data[:64][-40:] == tx[3]["from"][2:]
assert int(data[64:128], 16) == 25000000000000001191182336
assert int(data[64:128],16) - 25_000_000*10**18 == 1191182336
assert tx[2]["input"] == "0x67b142fc"
assert tx[2]["from"] == "0x9771a40ae9c038961171659bafa189f301dd8851"
assert tx[3]["to"] == "0xb15d66b66a2ac9ff29762adae4b80d4705ca406f"
assert int(tx[3]["value"]) == 7_000_000*10**18
print("PASS — four native output records; fields only, not inclusion or receipt proof.")
