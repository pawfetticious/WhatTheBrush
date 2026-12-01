# brush parameters

| decoded offset | type | interpretation | evidence |
|---|---|---|---|
| `0x14` | float32 BE | absolute thickness (px) | 017, manual 17.5 px import |
| `0x18` | float32 BE | maximum thickness (px) | 018, reported 200 px import |
| `0x1C` | float32 BE | initial thickness ratio | 016, candidate; revisit |
| `0x24` | float32 BE | initial opacity ratio | 012, manual 73% import |
| `0x98` | float32 BE | minimum thickness (px) | 019, controlled 1/5/10/15 samples; writeback pending |

these offsets apply to tested layouts only. experiment 018 included a confounding current-thickness change in MAX60.

## pressure curves (H005)

```text
curve = uint32_be count + count * (float32_be x, float32_be y)
A = thickness_curve + opacity_curve + unknown[4]
A_size = 12 + 8 * (thickness_count + opacity_count)
pressure = x
response = 1 - y
```

in butchpup, A begins at `0x13E`. the activation byte is at `0x12C`; masks `0x04` nd `0x08` enable thickness nd opacity respectively. preserve other bits. neither absolute offset is established as universal.

| sample | thickness points | opacity points | decoded bytes |
|---|---:|---:|---:|
| base | 2 | 2 | 398 |
| thicknesstwo | 4 | 2 | 414 |
| opacitythre | 4 | 5 | 438 |
| synthetic | 5 | 3 | 430 |

H005.4 manual import screenshot shows the intended five-point thickness nd three-point opacity curves. the intended thickness points (display coordinates) are `(0,0), (.25,.8), (.5,.25), (.75,.9), (1,1)`; opacity points are `(0,.2), (.5,.9), (1,1)`. the displayed interpolation is smooth; its exact algorithm nd stroke behavior remain unresolved. binary figures are recorded experimental results, not a new independent audit.

parse counts with bounds checks before allocating or reading points. do not assume a fixed 44-byte A block. preserve the four unknown bytes nd B.

## methodology

change one setting at a time, compare decoded bytes, then verify through manual import. earlier candidate angle, spacing nd pattern opacity fields require reverification.
