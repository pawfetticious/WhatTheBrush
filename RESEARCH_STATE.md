# research state — 2026-11-30

Offsets are in decompressed data, not QR bytes. Tested external header is 4950425a00022344; raw DEFLATE begins at 8. Internal length at 4 equals decoded length minus 12; signed footer equals 4 minus decoded length for tested samples.

| offset | type | interpretation | evidence |
|---|---|---|---|
| 0x14 | float32 BE | absolute thickness px | 017, user reported successful 17.5 px import and drawing |
| 0x18 | float32 BE | maximum thickness px | 018, 30/60/120 samples independently decoded; 200 px import pending |
| 0x1C | float32 BE | initial thickness ratio | 016, prior mapping; revisit evidence |
| 0x24 | float32 BE | initial opacity ratio | 011–012, user reported 73% import |

Next: import 018 modified QR, check maximum 200 and actual 25; then investigate minimum thickness with controlled samples. Do not assume offsets apply to every variant. Candidate fields and earlier experiments need independent verification where evidence is incomplete. Current thickness also changed in MAX60, so 018 was not strictly single-variable.
