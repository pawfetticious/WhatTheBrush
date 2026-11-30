# IPBZ format specification

> work in progress. this is an unofficial specification based on independent reverse engineering nd experimental observations.

## 1. general structure

ibisPaint brush QR payloads contain an external IPBZ header followed by a compressed binary structure.

```text
IPBZ payload
├── external header (8 bytes)
└── raw DEFLATE stream
    └── decompressed brush data
        ├── internal header
        ├── brush parameters
        ├── strings nd metadata
        ├── unknown fields
        └── footer
```

the complete internal layout remains under investigation.

## 2. external header

| offset | size | description |
|---|---:|---|
| `0x00` | 4 bytes | IPBZ signature |
| `0x04` | 4 bytes | unknown header fields |
| `0x08` | variable | raw DEFLATE stream |

observed header variants:

```text
49 50 42 5A 00 02 23 44
49 50 42 5A 00 01 FC 34
```

the meaning of the last four header bytes remains unknown.

experiment 012 demonstrated that the original external header can remain unchanged after modifying nd recompressing the initial opacity parameter in the tested brush.

## 3. compression

- algorithm: raw DEFLATE
- stream offset: `0x08`
- Python zlib window bits: `-15`
- tested compression level: `9`

### 3.1. decompression

```python
import zlib

data = zlib.decompress(payload[8:], wbits=-15)
```

### 3.2. recompression

```python
compressor = zlib.compressobj(level=9, wbits=-15)

compressed = compressor.compress(data)
compressed += compressor.flush()
```

experiment 012 reproduced the original IPBZ payload byte-for-byte using these compression settings for the tested sample.

### 3.3. integrity verification

raw DEFLATE does not contain a built-in checksum.

ibisPaint accepted an externally modified payload with an unchanged external header during experiment 012.

however, additional integrity verification mechanisms have not been ruled out.

## 4. internal header

all offsets below refer to the decompressed data.

| offset | size | type | description |
|---|---:|---|---|
| `0x00` | 4 | unknown | observed constant `01000202` |
| `0x04` | 4 | uint32 BE | internal length |
| `0x08` | 4 | unknown | observed constant `00020000` |
| `0x0C` | 4 | uint32 BE | candidate instance identifier |
| `0x10` | 4 | uint32 BE | candidate base brush identifier |
| `0x1C` | 4 | Float32 BE | Initial thickness | Percentage / 100 | Experiment 016 |
 | 0x14 | 4 | Float32 BE | Absolute brush thickness | Pixels | Confirmed through reimport (017) |
 | 0x18 | 4 | Float32 BE | Maximum brush thickness | Pixels | Confirmed through reimport (018) |
### 4.1. instance identifier

observations suggest that the field at `0x0C` identifies a brush instance.

its value can change when a brush is imported nd re-exported.

the exact allocation rules nd uniqueness guarantees remain unknown.

### 4.2. base brush identifier

observations from experiments 010 nd 011 suggest that the field at `0x10` identifies the underlying brush type or base brush.

its complete range nd semantics remain under investigation.

## 5. length fields

experiment 009 verified the following relationships across 36 samples:

```text
internal_length = decoded_size - 12
footer_value    = 4 - decoded_size
```

the footer is interpreted as a signed 32-bit big-endian integer located at the end of the decompressed data.

### validation

```python
import struct

internal_length = struct.unpack_from(">I", data, 4)[0]
footer_value = struct.unpack_from(">i", data, len(data) - 4)[0]

assert internal_length == len(data) - 12
assert footer_value == 4 - len(data)
```

these relationships are used by the current decoding nd encoding tools.

## 6. brush parameters

| offset | size | type | parameter | status |
|---|---:|---|---|---|
| `0x24` | 4 | float32 BE | initial opacity | externally validated |

### 6.1. initial opacity

initial opacity is represented as a normalized IEEE 754 single-precision floating-point value stored in big-endian byte order.

| ibisPaint value | stored value | hexadecimal |
|---|---:|---|
| 100% | 1.0 | `3F800000` |
| 73% | approximately 0.73 | `3F3AE148` |
| 50% | 0.5 | `3F000000` |
| 25% | 0.25 | `3E800000` |

the field was initially mapped in experiment 011.

experiment 012 confirmed its interpretation by externally modifying the value from 100% to 73% nd successfully importing the resulting QR into ibisPaint.

### 6.2. reading initial opacity

```python
import struct

opacity = struct.unpack_from(">f", data, 0x24)[0]
percentage = opacity * 100
```

### 6.3. modifying initial opacity

```python
import struct

data = bytearray(data)

struct.pack_into(">f", data, 0x24, 0.73)
```

this modification preserves the total length of the decompressed binary.

other brush parameter offsets remain under investigation.

### 6.4. boolean nd bit flags

experiment 014 identified multiple toggle-related bit changes within the same byte.

| offset | mask | bit | candidate parameter |
|---|---|---:|---|
| `0x3B` | `0x01` | 0 | antialiasing |
| `0x3B` | `0x02` | 1 | rotation following |
| `0x3B` | `0x04` | 2 | saturation |
| `0x125` | `0x01` | 0 | opacity reduction |

the associations are based on consecutive comparisons of apparently cumulative parameter changes.

the combined sample contained an additional numerical change at `0x2C`.

independent toggle validation nd external modification remain pending.

offsets located after variable-length fields may depend on the brush name length.

## 7. strings nd metadata

preliminary experiments suggest:

- a 16-bit big-endian brush name byte length.
- a variable-length brush name field.
- CESU-8 or modified UTF-8-like encoding for supplementary Unicode characters.

these observations require further verification before being considered definitive.

variable-length strings may shift the offsets of subsequent fields.

## 8. shapes, patterns nd textures

not yet mapped.

the representation of brush shapes, built-in patterns, custom textures nd internal resource references remains unknown.

## 9. encoding nd compatibility

external IPBZ encoding nd parameter modification were successfully demonstrated in experiment 012.

### 9.1. validated encoding procedure

```text
original brush QR
    |
    v
extract IPBZ payload
    |
    v
preserve external header
    |
    v
decompress raw DEFLATE stream
    |
    v
modify known brush parameter
    |
    v
recompress binary data
    |
    v
prepend preserved header
    |
    v
generate new QR
    |
    v
import into ibisPaint
```

### 9.2. payload reconstruction

the currently tested reconstruction procedure consists of concatenating the original 8-byte header with the recompressed binary data.

```python
import zlib

header = original_payload[:8]

compressor = zlib.compressobj(level=9, wbits=-15)

compressed = compressor.compress(data)
compressed += compressor.flush()

payload = header + compressed
```

the resulting payload can be encoded into a binary QR code.

### 9.3. experimental validation

| test | result |
|---|---|
| original payload reconstruction | PASS |
| lossless recompression | PASS |
| exact payload reproduction | PASS (recorded during testing) |
| external QR generation | PASS |
| unmodified QR import | PASS |
| external initial opacity modification | PASS |
| modified QR import | PASS |
| modified parameter recognized by ibisPaint | PASS |

the externally modified brush displayed an initial opacity of 73%, matching the intended value.

### 9.4. tested environment

- ibisPaint for Windows
- ibisPaint version `1.4.1.6.0`
- Python 3.11.3
- tested brush: `TEST 011`

### 9.5. limitations

- compatibility has been demonstrated for one controlled parameter modification.
- complete external header reconstruction remains unknown.
- compatibility with other brush types nd header variants requires additional testing.
- modifying the binary length has not yet been validated.
- additional integrity verification mechanisms have not been ruled out.
- original payload equality was recorded during testing, but the original input files were not retained separately for experiment 012.

## 10. implementation tools

WhatTheBrush currently provides three experimental Python tools.

| tool | purpose | status |
|---|---|---|
| [`decode.py`](tools/decode.py) | QR extraction, IPBZ decompression nd field inspection | tested |
| [`compare.py`](tools/compare.py) | binary comparison nd numerical interpretation | tested |
| [`encode.py`](tools/encode.py) | IPBZ recompression nd QR generation | tested |

all three tools have passed initial local tests.

they remain experimental nd should not be considered complete implementations of the IPBZ format.

## 11. detailed documentation

- [headers nd length fields](documentation/header.md)
- [compression](documentation/compression.md)
- [brush parameters](documentation/parameters.md)
- [shapes, patterns nd textures](documentation/textures.md)
- [strings nd metadata](documentation/strings.md)
- [unknown fields](documentation/unknown_fields.md)

## 12. research evidence

- [experiment 008 — header nd compression](samples/experiments/008-header-compression/)
- [experiment 009 — binary structure](samples/experiments/009-binary-structure/)
- [experiment 010 — internal header mapping](samples/experiments/010-internal-header-mapping/)
- [experiment 011 — base brush identifiers](samples/experiments/011-base-brush-identifiers/)
- [experiment 012 — encoding roundtrip nd external parameter modification](samples/experiments/012-encoding-roundtrip/)

## disclaimer

this specification is incomplete nd subject to change as new experiments are conducted.

unknown fields should not be assumed to be padding, unused data or safe to modify.

successful encoding of one brush does not guarantee compatibility with every IPBZ payload.

WhatTheBrush is an independent research project nd is not affiliated with ibis inc.

the bytes will eventually confess.

## Automated binary inference

Experiment 015 introduces `tools/infer.py`, a statistical analysis tool designed to identify potential structures within decoded IPBZ samples.

The tool provides:

- SHA-256-based sample deduplication.
- Structural validation.
- Candidate numerical fields.
- Constant byte regions.
- Potential bit flags.
- Candidate length-prefixed strings.

Generated reports are available in `samples/experiments/015-predictive-binary-mapping/`.

Inferred fields are considered experimental hypotheses until validated through controlled parameter changes and successful import tests.
