# experiment 013 — numerical parameter mapping

7 QR samples decoded successfully. All have header `4950425a00022344` nd 390-byte decoded data.

| offset | type | parameter | observed values |
|---|---|---|---|
| `0x2C` | float32 BE | angle | 0, 80, 180 degrees |
| `0x30` | float32 BE | spacing | 0.22, 0.50, 0.75 |
| `0x34` | float32 BE | pattern opacity | 1.0, 0.50, 0.75 |

changes were cumulative, so consecutive samples were compared. Parameter labels are based on sample filenames nd the experimental plan. External modification of these three fields has not yet been tested. Findings are limited to this brush.

see `verification.txt` for observed values nd changed byte offsets. Original QR images are preserved in `samples/`, extracted payloads in `raw/`, nd decompressed data in `decoded/`.
