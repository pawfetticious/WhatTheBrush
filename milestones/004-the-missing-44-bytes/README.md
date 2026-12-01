# header tuik 004 — the missing 44 bytes

> i was right all along.

## objective

verify whether the intermediate IPBZ layout already contains the first 44 bytes of the 76-byte extension discovered in H003.

## methodology

the decompressed binary samples from H003 were inspected using exact byte sequence matching.

the 76-byte extension was divided into two candidate blocks:

- extension A: 44 bytes
- extension B: 32 bytes

each sample was inspected for these extensions immediately before its four-byte footer.

## results

| sample | decoded size | extension A offset | observed suffix |
|---|---:|---|---|
| Toothbrush original | 316 | absent | neither extension |
| Toothbrush normalized | 392 | `0x138` | A + B |
| butchpup original | 366 | `0x13E` | A |
| butchpup normalized | 398 | `0x13E` | A + B |
| toe tickler original | 322 | absent | neither extension |
| toe tickler normalized | 398 | `0x13E` | A + B |

## extension A — 44 bytes

```hex
00000002 00000000 3f800000 3f800000
00000000 00000002 00000000 3f800000
3f800000 00000000 00000000
```

## extension B — 32 bytes

```hex
3f800000 3f800000 00000000 00000000
00000000 3ecccccd 3ecccccd 00000000
```

## observed layouts

```text
legacy:
[base][footer]

intermediate:
[base][extension A][footer]

current:
[base][extension A][extension B][footer]
```

## findings

the intermediate sample already contains extension A before normalization.

all three normalized samples contain identical 76-byte suffixes.

these observations support an incremental serialization layout model and provide a foundation for historical IPBZ compatibility.

## reproducibility

see `header004-results.json` for the recorded offsets, binary suffixes and exact matching results.

## limitations

- only three brush pairs were examined.
- extension field semantics remain unknown.
- exact historical application versions remain unidentified.
- compatibility with additional header variants requires further testing.
- the extension values observed here may not represent every brush configuration.

## status

completed — exact byte sequence matching confirms the proposed extension layout for the tested samples.

## next experiment

H005 — default value investigation.

---

*the missing 44 bytes have been found.*

