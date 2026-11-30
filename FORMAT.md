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

## 3. compression

- algorithm: raw DEFLATE
- stream offset: `0x08`
- Python zlib window bits: `-15`

## 4. internal header

all offsets below refer to the decompressed data.

| offset | size | type | description |
|---|---:|---|---|
| `0x00` | 4 | unknown | observed constant `01000202` |
| `0x04` | 4 | uint32 BE | internal length |
| `0x08` | 4 | unknown | observed constant `00020000` |
| `0x0C` | 4 | uint32 BE | candidate instance identifier |
| `0x10` | 4 | uint32 BE | candidate base brush identifier |

## 5. length fields

experiment 009 verified the following relationships across 36 samples:

```text
internal_length = decoded_size - 12
footer_value    = 4 - decoded_size
```

the footer is interpreted as a signed 32-bit big-endian integer located at the end of the decompressed data.

## 6. brush parameters

| offset | size | type | parameter | status |
|---|---:|---|---|---|
| `0x24` | 4 | float32 BE | initial opacity | confirmed in
