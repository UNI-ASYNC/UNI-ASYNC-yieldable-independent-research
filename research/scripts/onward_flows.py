"""Summarise onward USDT flows of traced allocation EOAs (no network). Prints a markdown section."""
import sys; sys.stdout.reconfigure(encoding="utf-8")
import json, glob, os, collections, datetime as dt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
U = "0x55d398326f99059ff775485246999027b3197955"
SPLIT_IN = {"0x1900cf423cd5a69340a6482979dda0da29ce9093": 27425.2431695, "0xc43fa4f44e58c3e01e6148242ebdfdff920b02cc": 31513.977548,
            "0xe42f3a5c4e0b73a026e70e65a17daf78f0e4e24c": 18096.2396316, "0x903df903cd3faffc32beaf78127ca5193dfcadce": 7879.494387,
            "0xbaccda0dd59d5121ed13c85c802dd03d12382a6e": 7879.494387, "0xdd0de6583e49e2a9890a0da010ec1036965f71f5": 3151.7977548,
            "0x2b4fcc7a2b80ac4c0093c56f0bd3023e3078a347": 0.0}
EXTRA_KNOWN_IN = {"0x1900cf423cd5a69340a6482979dda0da29ce9093": 5115.9181075 + 17630.0}  # Safe v1 forward + Treasury Safe
LAB = {"0x0d252f554cc011d89416414b815d7707bb23cf14": "Vault", "0x0baf38dc7fca07a58c64f657ffccb471da1de0a4": "Treasury Safe", "0x1900cf423cd5a69340a6482979dda0da29ce9093": "vitruveo-treasury v2",
       "0xc43fa4f44e58c3e01e6148242ebdfdff920b02cc": "Investment", "0xe42f3a5c4e0b73a026e70e65a17daf78f0e4e24c": "Support", "0x903df903cd3faffc32beaf78127ca5193dfcadce": "Operations",
       "0xbaccda0dd59d5121ed13c85c802dd03d12382a6e": "Development", "0xdd0de6583e49e2a9890a0da010ec1036965f71f5": "Marketing", "0xa722cdbec2be4ce92b83f403e3924beb344afe5b": "Data",
       "0x2b4fcc7a2b80ac4c0093c56f0bd3023e3078a347": "Admin EOA"}
users = {u["account"].lower(): u["uid"] for u in json.load(open(os.path.join(ROOT, "evidence/chain/vault_user_reports_latest.json")))["users"]}
snap = {v["address"].lower(): v for v in json.load(open(os.path.join(ROOT, "evidence/chain/address_snapshot.json")))["addrs"].values()}
traces = {}
for f in glob.glob(os.path.join(ROOT, "evidence/chain/eoa/*.json")):
    d = json.load(open(f)); traces[d["address"].lower()] = d
internal_in = collections.Counter()
summary = []
for a, d in traces.items():
    out_int = collections.Counter(); out_ext = collections.Counter(); first = last = None; n = 0; bnb_out = 0; other_tokens = collections.Counter()
    for t in d["txs"]:
        bnb_out += t["value_bnb"]
        for x in t["erc20"]:
            if x["from"].lower() != a: continue
            v = int(x["value"]) / 1e18
            if x["token"] != U: other_tokens[x["token"]] += 1; continue
            n += 1; first = first or t["ts"]; last = t["ts"]
            to = x["to"].lower()
            if to in LAB: out_int[to] += v; internal_in[to] += v
            else: out_ext[to] += v
    summary.append((a, d, out_int, out_ext, n, first, last, bnb_out, other_tokens))
print("## 5. Onward flows from allocation wallets\n")
print("Method: every outgoing transaction of each EOA was located by bisecting its historical nonce (archive `eth_getTransactionCount`), then decoded from its receipt. "
      "Inflows other than the Splitter and other listed wallets are derived as a residual (out + closing balance − known in).\n")
for a, d, oi, oe, n, first, last, bnb, ot in sorted(summary, key=lambda s: -(sum(s[2].values()) + sum(s[3].values()))):
    known_in = SPLIT_IN.get(a, 0) + EXTRA_KNOWN_IN.get(a, 0) + internal_in.get(a, 0)
    tot_out = sum(oi.values()) + sum(oe.values()); bal = snap.get(a, {}).get("usdt", 0.0)
    resid = tot_out + bal - known_in
    print(f"### {d['label']} `{a}` (nonce {d['nonce_at_start']}→{d['nonce_now']}, {len(d['txs'])} txs traced)\n")
    rng = f"{dt.datetime.fromtimestamp(first, dt.UTC):%Y-%m-%d} → {dt.datetime.fromtimestamp(last, dt.UTC):%Y-%m-%d}" if first else "n/a"
    print(f"- USDT out: **{tot_out:,.2f}** in {n} transfers ({rng}); BNB out {bnb:.4f}; other-token transfers {sum(ot.values())}")
    print(f"- Known USDT in (Splitter + listed wallets): {known_in:,.2f}; closing balance {bal:,.2f}; **unitemised other inflows (residual): {resid:,.2f}**")
    if oi:
        print("- To other Yieldable wallets: " + "; ".join(f"{LAB[k]} {v:,.2f}" for k, v in oi.most_common()))
    if oe:
        tops = oe.most_common(8)
        print(f"- To external addresses ({len(oe)} distinct, {sum(oe.values()):,.2f}): " + "; ".join(f"`{k}` {v:,.2f}" + (f" (vault user uid{users[k]})" if k in users else "") for k, v in tops) + (" …" if len(oe) > 8 else ""))
    print()
