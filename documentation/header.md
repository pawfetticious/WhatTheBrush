# IPBZ headers

## external header

the IPBZ payload begins with an 8-byte header in all currently tested samples.

| offset | size | description |
|---|---:|---|
| `0x00` | 4 bytes | ASCII signature `IPBZ` |
| `0x04` | 4 bytes | unknown header fields |
| `0x08` | variable | beginning of compressed data |

### observed variants

| header | occurrences |
|---|---:|
| `4950425A00022344` | 35 |
| `4950425A0001FC34` | 1 |

these counts correspond to the 36-sample dataset used during the initial investigation.

the meaning of the bytes following the IPBZ signature remains unknown.

## internal header

after decompression, the first 20 bytes contain the following fields:

| offset | size | interpretation | status |
|---|---:|---|---|
| `0x00` | 4 | constant `01000202` | observed |
| `0x04` | 4 | internal length | confirmed |
| `0x08` | 4 | constant `00020000` | observed |
| `0x0C` | 4 | instance identifier | candidate |
| `0x10` | 4 | base brush identifier | candidate |

the internal length is stored as a big-endian integer.

```text
internal_length = decoded_size - 12
```

## footer

the last 4 bytes of the decompressed data contain a signed big-endian integer.

```text
footer_value = 4 - decoded_size
```

both length relationships were verified across 36 samples.

## research references

- [experiment 008](../samples/experiments/008-header-compression/)
- [experiment 009](../samples/experiments/009-binary-structure/)
- [experiment 010](../samples/experiments/010-internal-header-mapping/)
- [experiment 011](../samples/experiments/011-base-brush-identifiers/)
