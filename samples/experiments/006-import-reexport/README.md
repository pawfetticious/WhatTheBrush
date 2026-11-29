# experiment 006 — import nd re-export

the original hb brush was imported back into ibispaint and exported again without manually modifying its parameters.

## results

| property | original | re-exported |
|---|---:|---:|
| PNG size | 23165 bytes | 23097 bytes |
| QR payload size | 209 bytes | 209 bytes |
| decompressed size | 384 bytes | 384 bytes |
| value at offset 0x0F | 0x13 | 0x14 |

both samples share the same external IPBZ header:

```
49 50 42 5A 00 02 23 44
```

only one byte differs in the decompressed data:

```
offset:   0x0F
original: 13
modified: 14
```

## conclusion

importing and re-exporting the tested brush changes its binary representation despite preserving 383 out of 384 decompressed bytes.

the purpose of the field at offset 0x0F is currently unknown.

## experiment 006-B — investigating the incremental field

the previously re-exported brush was imported and exported once again.

the four bytes starting at offset 0x0C were compared across all three samples:

| sample | hexadecimal | big-endian integer |
|---|---|---:|
| original | 00 00 27 13 | 10003 |
| first import | 00 00 27 14 | 10004 |
| second import | 00 00 27 15 | 10005 |

all three decompressed samples are 384 bytes long.

only the byte at offset 0x0F changes between consecutive samples.

the observed values increase by one after each import.

this field might represent an incremental brush identifier rather than an import counter.

status: incremental behavior confirmed for tested samples. exact field purpose remains a hypothesis.
it might be an import counter or another metadata field, but further testing is required.

status: confirmed for the tested samples.

## experiment 006-C — reimporting the original brush

the original QR containing the value 10003 was imported again instead of importing the latest export.

### results

| sample | offset 0x0C–0x0F | decimal value |
|---|---|---:|
| original | 00 00 27 13 | 10003 |
| first import | 00 00 27 14 | 10004 |
| second import | 00 00 27 15 | 10005 |
| original reimported | 00 00 27 16 | 10006 |

all decompressed samples contain 384 bytes.

only offset 0x0F differs between the original and the latest sample.

### conclusion

the value appears to be assigned by ibispaint during import rather than incremented directly from the imported QR's existing value.

this supports the hypothesis that the field represents an incremental brush identifier.

the exact purpose and full width of the field remain under investigation.

ibispaint version: TBD.
