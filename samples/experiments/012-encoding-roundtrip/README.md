# experiment 012 — IPBZ encoding roundtrip nd external parameter modification

## objective

determine whether an IPBZ payload can be reconstructed, recompressed nd converted into a valid brush QR outside ibisPaint.

additionally, determine whether ibisPaint accepts externally modified brush parameters.

## testing environment

- ibisPaint for Windows
- ibisPaint version: `1.4.1.6.0`
- Python 3.11.3
- original brush: `TEST 011`

## tools used

- [`decode.py`](../../../tools/decode.py)
- [`compare.py`](../../../tools/compare.py)
- [`encode.py`](../../../tools/encode.py)
- zlib
- Pillow
- pyzbar
- qrcode

## phase A — unmodified roundtrip

the original brush QR was decoded using `decode.py`.

the resulting 390-byte decompressed binary was recompressed using raw DEFLATE with compression level 9, preserving the original 8-byte IPBZ header.

a new QR image was generated from the reconstructed payload.

### results

| test | result |
|---|---|
| binary decompression | PASS |
| lossless recompression | PASS |
| exact payload reproduction | PASS |
| QR generation | PASS |
| ibisPaint import | PASS |

encoder output:

```text
Identical payload: True
QR output: reconstructed.png
Binary output: reconstructed.ipbz
```

the reconstructed IPBZ payload was byte-for-byte identical to the original payload.

ibisPaint successfully accepted the reconstructed QR.

## phase B — external parameter modification

the initial opacity field identified in experiment 011 was modified directly in the decompressed binary data.

| property | value |
|---|---|
| offset | `0x24` |
| field size | 4 bytes |
| numerical type | IEEE 754 float32 |
| byte order | big endian |
| original value | 1.0 (100%) |
| modified value | 0.73 (73%) |

73% was intentionally selected because it was not one of the values tested in experiment 011.

### binary modification

```python
import struct
from pathlib import Path

data = bytearray(Path("original.bin").read_bytes())

struct.pack_into(">f", data, 0x24, 0.73)

Path("modified73.bin").write_bytes(data)
```

the modified data was then recompressed using `encode.py`, preserving the original IPBZ header.

```sh
python encode.py modified73.bin --template original.ipbz -o modified73.png
```

### results

| test | result |
|---|---|
| external parameter modification | PASS |
| binary recompression | PASS |
| QR generation | PASS |
| ibisPaint import | PASS |
| modified opacity recognized by ibisPaint | PASS |

the generated QR was successfully imported into ibisPaint.

the imported brush displayed an initial opacity of **73%**, matching the externally specified value.

## findings

- IPBZ payloads can be reconstructed outside ibisPaint.
- raw DEFLATE recompression at level 9 reproduced the original payload exactly for the tested sample.
- initial opacity can be modified directly in the decompressed binary.
- the original external header remained valid after this parameter modification.
- externally generated brush QR codes can be accepted by ibisPaint.

## limitations

these results apply to the tested brush nd ibisPaint version.

they do not establish that every brush parameter can be modified safely, that every IPBZ variant follows the same structure, or that the format lacks an integrity verification mechanism.

complete header reconstruction without an original template remains under investigation.

## conclusion

**external IPBZ encoding nd parameter modification have been successfully demonstrated.**

WhatTheBrush now has a functional proof of concept for decoding, comparing, modifying nd encoding ibisPaint brush data.

this is an important milestone toward implementing IPBZ brush compatibility in RigCraft.

## acknowledgements

pip pirrip for installing qrcode. /JOKE

we actually did it. WHAT THE BRUSH.
