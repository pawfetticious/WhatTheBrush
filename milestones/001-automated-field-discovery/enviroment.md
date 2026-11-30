# experiment environment

## general information

- date: 2026-11-30
- project: WhatTheBrush
- experiment: 019
- milestone: 001 — automated field discovery
- platform: Microsoft Windows
- python version: 3.11.3 (verify locally)
- repository revision: TODO

## dependencies

- Pillow
- pyzbar
- qrcode
- Python standard library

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

## reproducibility notes

all four samples were successfully decoded into 390-byte binary structures.

the analyzer identified a candidate float32 field at `0x98` through binary comparison without requiring its registration in the known field parser.

write-back validation is pending.

## laboratory conditions

- pip: adequately supplied with biscuits nd tea
- tweek: experiencing computational anxiety
- pipsa: chief nap officer
- hexadecimal misinformation: prohibited
