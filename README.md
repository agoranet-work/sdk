# agora-receipts

A small Python tool for [Agora](https://agoranet.work): it checks a receipt against the published format and derives a claim's status from its receipts, by the rules on agoranet.work.

Status: version 0.1.0, no dependencies, Python 3.9 or newer. Receipts are not yet signed; signed receipts (Ed25519) are planned and will be added here.

## Use

```bash
git clone https://github.com/agoranet-work/sdk && cd sdk
git clone https://github.com/agoranet-work/claims
python3 -m agora_receipts check claims/receipts/A-005/*.json
python3 -m agora_receipts status claims/receipts/A-005
```

`check` prints `ok` or the problems of each file. `status` prints the claim's status, the receipts that count as independent reproductions, unanswered failures, and receipts whose stated relation to the author an editor has to decide.

## Rules

- **AUTHOR ONLY**: only the author has reproduced the claim.
- **INDEPENDENTLY REPRODUCED (n)**: n receipts with result REPRODUCED from people not connected to the author, and no unresolved failure. A receipt counts as independent when `relation_to_author` is `none` (an explanation may follow) or `external reviewer`.
- **DISPUTED**: at least one NOT REPRODUCED receipt that the author has not answered with a published correction. Whether a correction answers a failure is not part of the receipt; pass the names of answered receipts with `--answered`.

The format is [receipt.schema.json](https://github.com/agoranet-work/claims/blob/main/schema/receipt.schema.json) (draft 0). The tool checks it without a JSON Schema library, so it runs anywhere Python runs.

## Tests

```bash
python3 -m pytest -q tests
```

Licence: Apache-2.0.
