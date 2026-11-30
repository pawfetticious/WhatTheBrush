# experiment 020 — THE THEORY WORKED.

**status:** successful

## objective

establish a correlation between brush pattern identifiers discovered through static analysis and serialized IPBZ data.

## results

| pattern | decimal ID | serialized hex |
|---|---:|---|
| coral | 5340265 | `00517C69` |
| block | 3416171 | `0034206B` |
| brushstroke | 4317053 | `0041DF7D` |
| grunge texture | 6106466 | `005D2D62` |

all four identifiers appear at offset `0x126` in their respective 390-byte decompressed samples.

## field properties

- size: 4 bytes
- type: uint32
- byte order: big-endian

## conclusion

the identifiers extracted from localization resources and executable analysis correspond directly to values stored in IPBZ.

this experiment establishes a connection between static analysis and serialized brush data.

## limitations

the samples retain the internal name `TEST 016`. other parameters were not necessarily held constant.

the offset was subsequently investigated in tuik 022, and the field's behavior was investigated in tuiks 021 and 024.

powered by nestea and camel by camel.

WE GOT THE HEXAS.
