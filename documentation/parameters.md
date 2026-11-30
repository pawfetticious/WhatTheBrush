# brush parameters

## numerical representation

brush parameters may use IEEE 754 single-precision floating-point values stored in big-endian byte order.

this representation has been confirmed for initial opacity.

## parameter map

all offsets refer to the decompressed binary data.

| offset | size | type | parameter | status |
|---|---:|---|---|---|
| `0x24` | 4 bytes | float32 BE | initial opacity | confirmed |

## initial opacity

initial opacity is represented as a normalized floating-point value.

| ibisPaint value | stored value | hexadecimal |
|---|---:|---|
| 100% | 1.0 | `3F800000` |
| 50% | 0.5 | `3F000000` |
| 25% | 0.25 | `3E800000` |

### reading the parameter

```python
import struct

def read_initial_opacity(data: bytes) -> float:
    return struct.unpack_from(">f", data, 0x24)[0]
```

multiply the returned value by 100 to obtain the corresponding percentage.

## parameters awaiting investigation

- final opacity
- initial thickness
- final thickness
- brush spacing
- brush angle
- pattern opacity
- antialiasing
- pressure sensitivity
- brush dynamics
- packed boolean flags

## experimental methodology

when mapping a parameter, modify only one brush setting at a time.

export the modified brush, decode its QR payload nd compare the decompressed data against the original sample.

observed differences should be reproduced using multiple parameter values before assigning a definitive interpretation.

## research references

- [experiment 011](../samples/experiments/011-base-brush-identifiers/)
