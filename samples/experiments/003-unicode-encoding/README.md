# experiment 003 — unicode encoding

well... turns out it isnt exactly standard UTF-8.

## results

| brush name | standard UTF-8 size | observed name size | decompressed size |
|---|---:|---:|---:|
| rory猫 | 7 | 7 | 389 |
| rory🎨 | 8 | 10 | 392 |

## hexadecimal evidence

```
rory猫:
00 07 72 6F 72 79 E7 8C AB

rory🎨:
00 0A 72 6F 72 79 ED A0 BC ED BE A8
```

the length field is located at 0xC4 and the name begins at 0xC6 in both tested samples.

characters outside the basic multilingual plane appear to be encoded as separate UTF-16 surrogate units, resulting in six bytes instead of the four bytes expected in standard UTF-8.

## conclusion

the observed encoding is consistent with CESU-8 or Java Modified UTF-8.

further experiments are required to distinguish between these two encodings.

## verification status

- raw DEFLATE decompression at offset 0x08: confirmed.
- byte-based name length: confirmed for tested samples.
- six-byte encoding of the tested supplementary Unicode character: confirmed.
- exact string encoding specification: hypothesis.

ibispaint version: TBD.
