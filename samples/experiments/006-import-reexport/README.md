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

it might be an import counter or another metadata field, but further testing is required.

status: confirmed for the tested samples.

ibispaint version: TBD.
