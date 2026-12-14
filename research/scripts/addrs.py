import hashlib, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from rpc import rpc, erc20_balance, USDT

ADDRS = {
    "Main vault": "0x0d252f554cC011D89416414b815d7707bB23cF14",
    "Operations": "0x903dF903CD3fafFC32beAf78127ca5193DFCadce",
    "Developer": "0xbacCDa0DD59D5121ed13c85c802dD03D12382a6E",
    "Marketing": "0xDd0dE6583E49e2a9890a0da010Ec1036965f71f5",
    "Investments": "0xC43fA4F44E58C3e01e6148242eBdFDff920B02cC",
    "Treasury": "0x0Baf38dC7FcA07A58c64F657ffCcB471da1DE0a4",
    "Support": "0xE42F3A5c4e0b73a026e70e65A17Daf78F0e4E24c",
    "Finance V2": "0x1900cf423cD5a69340A6482979DdA0da29Ce9093",
    "Data": "0xa722cDBEC2be4ce92B83f403e3924bEb344AFe5B",
}
out_dir = sys.argv[1]
bn = int(rpc("eth_blockNumber", []), 16)
res = {"block": bn, "chainId": int(rpc("eth_chainId", []), 16), "addrs": {}}
for k, a in ADDRS.items():
    code = rpc("eth_getCode", [a, hex(bn)])
    nonce = int(rpc("eth_getTransactionCount", [a, hex(bn)]), 16)
    bnb = int(rpc("eth_getBalance", [a, hex(bn)]), 16) / 1e18
    usdt = erc20_balance(USDT, a, hex(bn)) / 1e18
    entry = {"address": a, "code_bytes": (len(code) - 2) // 2, "nonce": nonce, "bnb": bnb, "usdt": usdt}
    if len(code) > 2:
        b = bytes.fromhex(code[2:])
        entry["code_sha256"] = hashlib.sha256(b).hexdigest()
        open(os.path.join(out_dir, f"{a}.runtime.hex"), "w").write(code)
        # EIP-1967 implementation / admin slots, EIP-1167 minimal proxy, EIP-7702 delegation
        impl = rpc("eth_getStorageAt", [a, "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc", hex(bn)])
        adm = rpc("eth_getStorageAt", [a, "0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103", hex(bn)])
        entry["eip1967_impl"] = "0x" + impl[-40:]
        entry["eip1967_admin"] = "0x" + adm[-40:]
        entry["code_prefix"] = code[:60]
    res["addrs"][k] = entry
print(json.dumps(res, indent=1))
