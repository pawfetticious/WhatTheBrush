# experiment 019 — minimum thickness mapping

**status:** field identified

## objective

identify the serialized field responsible for minimum brush thickness.

## results

| sample | minimum thickness | hex at 0x98 |
|---|---:|---|
| MIN1 | 1 px | `3F800000` |
| MIN5 | 5 px | `40A00000` |
| MIN10 | 10 px | `41200000` |
| MIN15 | 15 px | `41700000` |

## identified field

- offset: `0x98`
- size: 4 bytes
- type: float32
- byte order: big-endian
- unit: pixels

all four samples contain 390 decompressed bytes.

## conclusion

the values at `0x98` correspond to the configured minimum brush thickness in all four samples.

write-back validation remains pending.

pip has successfully located the tiny brush. congratulations pip.
