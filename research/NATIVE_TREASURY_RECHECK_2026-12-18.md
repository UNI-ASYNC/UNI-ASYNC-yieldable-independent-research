# Supplement — native treasury transaction rechecks, 18 December 2026

[Research overview](../README.md) · [Original treasury authorization report](TREASURY_AUTHORIZATION_REPORT.md) · [Acquisition reconciliation](ACQUISITION_CONSIDERATION_RECONCILIATION.md) · [Public transaction objects](evidence/2026-12-18/native-treasury-transaction-rechecks.json)

This supplement retains a fresh read-only check of four public Vitruveo transactions (chain ID 1490). It supplements the 12–13 December research without expanding the original financial cutoff or replacing the original custody ledger. The observations establish native transaction fields only; the transaction lookups do not themselves supply execution receipts, owner-state history, human identities or legal authorizations.

| Transaction | Block | Public fields directly rechecked |
|---|---:|---|
| [Deployer-funded signer](https://explorer.vitruveo.ai/tx/0x4327d06e3303d32aa24a9431ada8d2f8c945aa216aa0ae8d7764dd85167d6bfd) | 3,061,837 | 5 VTRU from `0x8cc8329b64bea229fd56ee2a123a2b0ddf5d0e0a` to `0xe635275ef4b9b27422a0ebe4a32c2bb5f50befd7`. |
| [Treasury proposal](https://explorer.vitruveo.ai/tx/0xc506114020fe657042bc36535fb3c4727d9e002a3bc031de00919b3bed6222a2) | 5,066,789 | Sender is the same funded signer; destination is native Treasury `0xbd48bcc0f11d851448ef99c2d8189934ce721bc3`; calldata contains the proposed recipient and amount of approximately 25,000,000 VTRU (encoded integer 25000000000000001191182336 wei, i.e. 25,000,000.000000001191182336 VTRU). |
| [Treasury sign call](https://explorer.vitruveo.ai/tx/0x3cf4751584e217a0b920c7041a071ebf95f1a932a495bcc2dfc84aeb38199a21) | 5,067,071 | Sender `0x9771a40ae9c038961171659bafa189f301dd8851` to native Treasury; method selector matches the signing call documented in the original report. |
| [7M transfer](https://explorer.vitruveo.ai/tx/0x78e7af7493946a573e923cce42c7a719dab8c66e7e41dff7947d94a35f82cbf6) | 5,067,081 | 7,000,000 VTRU from `0x8d8258bd0ac3cb37e0f7e1c27b867475d4a9330d` to `0xb15d66b66a2ac9ff29762adae4b80d4705ca406f`. |

The original treasury report documents the full signer set, the intermediate transfers, the later Yieldable multisig creation/funding, and the applicable approval thresholds. The selected four transactions are consistent with that native-chain account. They do not establish identity, intent, economic benefit, purpose or corporate authorization. The 25M proposal and 7M downstream transfer must not be added as independent flows. The proposal amount is nominally 25M; exact calldata exceeds that round figure by 1,191,182,336 wei (0.000000001191182336 VTRU). This is a calldata observation, not an independently verified amount executed.

## Cross-chain limitation

Historical BSC Safe configuration, underlying receipts and historical owner/threshold changes require a separate public-chain review. BSC explorer and Safe service lookups did not yield usable evidence in this intake. No new BSC wallet attribution, administrative-mint amount, individual holder identity or unverified private-source allegation is published here. Contract/address overlap alone cannot establish common personal ownership.

The original reconciliation remains unchanged: 701,450 VTRU distributed to 17 depositor addresses, plus 5 VTRU to one other address, with documented settlement acceptance not established. Do not infer a customer identity or entitlement from a count.

## Reproduction

The captured transaction responses include block number, transaction hash, block hash, sender, recipient, value in wei, calldata, chain ID and signatures, as provided by read-only transaction lookups. The [offline check](scripts/verify_native_treasury_rechecks.py) validates chain ID, exact hashes, paths, value and calldata. It does not cryptographically attest inclusion (no proof is supplied). Reproduce online using the public Vitruveo RPC's `eth_getTransactionByHash` and `eth_getTransactionReceipt`, then compare the recorded fields with the original treasury report. Avoid signing or sending transactions.
