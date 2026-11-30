# experiment 010 — internal header mapping

## objective

investigate the first 20 bytes of the decompressed IPBZ data nd identify the purpose of each field.

## methodology

36 decoded brush samples were analyzed using `verify010.py`.

the first 20 bytes of each sample were divided into five 4-byte fields. their values were compared across different brushes, names, imports nd exports.

## results

| offset | size | observed value | interpretation |
|---|---:|---|---|
| `0x00` | 4 bytes | `01000202` | unknown constant |
| `0x04` | 4 bytes | variable | internal length field |
| `0x08` | 4 bytes | `00020000` | unknown constant |
| `0x0C` | 4 bytes | variable | candidate brush instance identifier |
| `0x10` | 4 bytes | variable | candidate base brush identifier |

### constant fields

the fields at `0x00` nd `0x08` remained identical across all 36 samples.

their actual purpose remains unknown.

### internal length field

the field at `0x04` follows the relationship previously verified in experiment 009:

```text
internal_length = decoded_size - 12
```

### candidate identifiers

the field at `0x0C` changes across certain brush imports nd instances.

the field at `0x10` contained three distinct values across the analyzed samples:

| hexadecimal | decimal | occurrences |
|---|---:|---:|
| `0000000F` | 15 | 32 |
| `000000A9` | 169 | 3 |
| `00000139` | 313 | 1 |

these observations suggest that the two fields serve different purposes.

their exact semantics require further controlled testing.

## reproduction

run the following command from the experiment directory, with the decoded samples available in `decoded/`:

```sh
python verify010.py
```

the recorded output is available in `verification010.txt`.

## conclusion

the first 20 bytes of the decompressed data contain five identifiable 4-byte fields.

two remain constant across the tested samples, one represents an internal length, nd two are candidate identifiers.

further investigation of the identifier fields continues in experiment 011.

we r slowly figuring out what these silly little bytes actually mean.
