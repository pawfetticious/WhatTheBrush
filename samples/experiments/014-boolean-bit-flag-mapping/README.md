# experiment 014 — boolean nd bit flag mapping

## objective
identify packed toggle fields by comparing six TEST 014 brush QR exports.

## results
all six payloads decode to 390 bytes with header `4950425a00022344`. all internal length nd footer checks pass.

| sample | 0x3B | 0x125 |
|---|---|---|
| baseline | 1D | 00 |
| antialiasing | 1C | 00 |
| rotation | 1E | 00 |
| saturation | 1A | 00 |
| reduceopacity | 1A | 01 |
| combined | 1F | 01 |

## candidate mapping

| parameter | offset | XOR mask |
|---|---|---|
| antialiasing | 0x3B | 0x01 |
| rotation | 0x3B | 0x02 |
| saturation | 0x3B | 0x04 |
| reduce opacity | 0x125 | 0x01 |

these associations assume cumulative changes in the order indicated by the filenames. the actual UI states were not independently recorded. the combined sample also changes the float at 0x2C from zero to approximately 0.1, nd does not independently validate the expected combined mask. isolated tests nd external modification remain necessary. the earlier candidate offset 0x11F for reduce opacity is not supported by this sample; variable offsets remain a hypothesis.

see verification.txt for consecutive byte differences. the uploaded rotation filename was normalized to rotation.png.
