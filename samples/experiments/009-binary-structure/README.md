# experiment 009 — binary structure

## objective

identify structural differences between two IPBZ header variants nd investigate internal length fields.

## methodology

36 decompressed brush samples were analyzed.

the original hb brush was compared against a re-exported hb sample from the current ibisPaint installation.

## results

| property | original hb | re-exported hb |
|---|---:|---:|
| decoded size | 308 bytes | 384 bytes |
| internal length field | 296 | 372 |
| signed footer value | -304 | -380 |

### internal length field

offset `0x04–0x07` contains a 32-bit big-endian integer satisfying the following relationship:

```python
internal_size == len(data) - 12
```

36/36 samples passed this test.

### footer field

the last four bytes contain a signed 32-bit big-endian integer satisfying:

```python
footer_value == 4 - len(data)
```

36/36 samples passed this test.

### shared binary structure

the original hb nd re-exported hb share an identical 212-byte region between offsets `0x3C` and `0x10F`, inclusive.

the re-exported sample is 76 bytes larger overall. differences also exist within the remaining binary structure.

## reproducibility

run the following command from this experiment's directory:

```bash
python verify.py
```

## evidence

- `decoded/` — 36 decompressed binary samples
- `verify.py` — internal length nd footer verification script

## limitations

- the exact purpose of both length-related fields remains unknown.
- the additional 76 bytes have not been fully mapped.
- controlled import testing was blocked by authentication requirements.
- the relationship between header variants nd serialization versions remains unconfirmed.

## conclusion

two consistent length-related fields were identified across all 36 tested samples.

both hb samples share a substantial portion of their binary structure despite their different sizes.

status: length relationships verified; structural mapping incomplete.
