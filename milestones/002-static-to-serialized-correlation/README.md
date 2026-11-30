# milestone 002 — THE THEORY ACTUALLY WORKED.

**date:** november 30, 2026  
**experiment:** tuik 020 (inner joke)  
**status:** experimentally verified (4/4 samples)

## what happened?

we successfully established a direct correlation between identifiers discovered through static analysis of `IbisPaint.exe`, localization resources, and the serialized IPBZ brush format.

yes. the theory worked.

## methodology

1. extracted brush pattern identifiers from localization resources.
2. located their little-endian representations inside the executable.
3. examined their usage through x86-64 disassembly.
4. exported four brushes with different patterns.
5. decoded their QR payloads and decompressed the IPBZ data.
6. searched for the previously discovered identifiers.

## results

all four identifiers were found at offset `0x126` in their respective decompressed samples.

| pattern | decimal ID | serialized hex |
|---|---:|---|
| brushstroke | 4317053 | `00 41 DF 7D` |
| grunge texture | 6106466 | `00 5D 2D 62` |
| block | 3416171 | `00 34 20 6B` |
| coral | 5340265 | `00 51 7C 69` |

### identified field

- offset: `0x126`
- size: 4 bytes
- representation: unsigned 32-bit integer
- byte order: big-endian
- purpose: brush pattern identifier
- successful matches: 4/4

the executable uses little-endian representations, while the corresponding IPBZ field uses big-endian serialization.

## additional observations

- all four decompressed samples contain 390 bytes.
- all samples share the header `4950425A00022344`.
- 367 byte positions remain identical.
- 23 byte positions differ.
- a 16-byte candidate resource reference changes at `0xA0–0xAF`.
- another unidentified field changes at `0x132–0x135`.

## limitations

all samples retain the internal brush name `TEST 016`.

brush thickness was not completely controlled: two samples use 23 px, while the remaining two use 25 px.

the identified offset may depend on the length of preceding variable-length fields.

the relationship between the numerical identifier and the candidate resource reference remains unknown. modification and reimport testing are still pending.

## why this matters

this demonstrates that static analysis can guide the discovery of serialized IPBZ fields.

instead of relying exclusively on controlled QR comparisons, WhatTheBrush can now combine multiple independent sources of evidence to investigate the format.

this does not mean that the entire format has been reverse-engineered. however, it establishes a reproducible connection between internal application identifiers and exported brush data.


the laboratory remains operational.

**WE GOT THE HEXAS.**
