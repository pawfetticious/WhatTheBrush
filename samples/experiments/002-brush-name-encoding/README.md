# experiment 002 — brush name encoding

four exports of the same brush were analyzed while changing only its name.

## results

| brush name | characters | UTF-8 bytes | decompressed size |
|---|---:|---:|---:|
| hb | 2 | 2 | 384 |
| ha | 2 | 2 | 384 |
| helloimrory | 11 | 11 | 393 |
| roryñ | 5 | 6 | 388 |

## identified fields

| offset | size | description |
|---|---|---|
| 0xC4 | 2 bytes | apparent big-endian name length |
| 0xC6 | variable | UTF-8 brush name |

## hexadecimal evidence

```text
hb:
00 02 68 62

ha:
00 02 68 61

helloimrory:
00 0B 68 65 6C 6C 6F 69 6D 72 6F 72 79

roryñ:
00 06 72 6F 72 79 C3 B1
```

the name length counts encoded bytes rather than characters.

changing the name length shifts subsequent fields within the decompressed data.

## additional observations

the apparent big-endian integer at offset 0x04 equals the decompressed data size minus 12 in all four samples.

the final byte also changes when the name length changes. its purpose is currently unknown.

## verification status

- name location: confirmed for tested samples.
- UTF-8 encoding: supported by experimental evidence.
- byte-based name length: confirmed for tested samples.
- 16-bit length field: hypothesis pending further testing.
- internal size field: hypothesis.
- final byte: unknown.

ibispaint version: TBD.
