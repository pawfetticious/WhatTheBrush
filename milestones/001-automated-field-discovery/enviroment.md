# experiment environment

## general information

- date: 2026-11-30
- project: WhatTheBrush
- experiment: 019
- milestone: 001 — automated field discovery
- operating system: Windows 10
- OS build: `10.0.19045.7846`
- Python: `3.11.3`
- repository revision: pending identification

## verified dependency versions

| dependency | version |
|---|---|
| Pillow | 13.0.0 |
| pyzbar | 0.1.9 |
| qrcode | 8.2 |

dependency versions were obtained directly from the local python environment using `pip show`.

## execution

the experiment was executed locally using Windows Command Prompt from the repository root.

```cmd
py -X utf8 tools/experiment.py 019 -o output019
```

## input samples

- MIN1.png
- MIN5.png
- MIN10.png
- MIN15.png

all samples used the same brush, named `TEST 016`, with minimum thickness as the intended independent variable.

## controlled parameters

- current thickness: 25 px
- maximum thickness: 200 px
- initial thickness: 100%
- initial opacity: 100%

## generated output

- `output019/decoded/`
- `output019/results.json`

## observed results

- successfully decoded samples: 4/4
- decompressed size: 390 bytes per sample
- changed offsets: `0x98` nd `0x99`
- candidate field: big-endian float32 at `0x98`
- recovered values: 1.0, 5.0, 10.0 nd 15.0
- unchanged bytes: 388/390

## reproducibility notes

the analyzer successfully identified a previously unmapped candidate field through automated binary comparison.

write-back validation remains pending.

## laboratory conditions

| component | status |
|---|---|
| pip | adequately supplied with biscuits nd tea |
| tweek | computational anxiety |
| pipsa | sleep mode |
| cartman | questionable corporate management |
| hexadecimal misinformation | prohibited |

