# header tuik 002 — the binary time machine


## objective

determine whether the current version of ibisPaint preserves older IPBZ container headers or automatically normalizes imported brushes when exporting them again.

this experiment follows `001-header-variant-discovery`.

## methodology

three externally distributed brushes were selected:

- Toothbrush
- butchpup lineart
- toe tickler 2000

each brush was imported into ibisPaint and reexported without intentionally modifying its name or parameters.

the original and reexported QR codes were decoded using python, pillow and pyzbar. their binary payloads were decompressed using raw DEFLATE through zlib.

## results

### container header normalization

| brush | original header | reexported header |
|---|---|---|
| Toothbrush | `4950425A0001FC35` | `4950425A00022344` |
| butchpup lineart | `4950425A000222E2` | `4950425A00022344` |
| toe tickler 2000 | `4950425A0001FBD0` | `4950425A00022344` |

all three brushes were reserialized using the same container header.

### payload sizes

| brush | original | reexported |
|---|---:|---:|
| Toothbrush | 145 bytes | 163 bytes |
| butchpup lineart | 157 bytes | 166 bytes |
| toe tickler 2000 | 216 bytes | 234 bytes |

sizes include the eight-byte IPBZ container header.

### decompressed structure sizes

| brush | original | reexported | difference |
|---|---:|---:|---:|
| Toothbrush | 316 | 392 | +76 |
| butchpup lineart | 366 | 398 | +32 |
| toe tickler 2000 | 322 | 398 | +76 |

all sizes are expressed in bytes.

two samples increased by exactly 76 bytes, while the remaining sample increased by 32 bytes.

this suggests that normalization involves structural changes rather than simply replacing the container header.

### internal identifier reassignment

| brush | original ID | new ID |
|---|---:|---:|
| Toothbrush | 10040 | 10006 |
| butchpup lineart | 10083 | 10005 |
| toe tickler 2000 | 10848 | 10007 |

the internal brush identifiers were reassigned during the import/export process.

## structural validation

all six binary payloads satisfy the following relationships:

- valid IPBZ magic signature
- successful raw DEFLATE decompression from offset `0x08`
- internal signature `01000202`
- internal field at `0x08`: `00020000`
- internal length equals decompressed size minus 12
- signed footer equals 4 minus decompressed size

## findings

the current ibisPaint installation successfully reserializes brushes containing different historical IPBZ headers into a common container representation.

the decompressed size changes indicate that the process is not limited to header replacement.

however, the precise location and meaning of the additional bytes remain unknown.

## implications for rigcraft

these observations provide a potential reference for implementing historical IPBZ compatibility.

by comparing original and normalized structures, we may identify:

- fields introduced in newer serialized layouts
- default values assigned during migration
- parameters preserved across different layouts
- version-dependent serialization behavior
- requirements for a unified internal brush representation

## limitations

- only three brush pairs were tested.
- the original ibisPaint versions are unknown.
- the exact semantics of the container header remain unresolved.
- visual equivalence between original and reexported brushes was not quantitatively tested.
- the additional bytes have not yet been mapped to individual parameters.
- normalization behavior should not be assumed to apply to every IPBZ variant.

## next experiment

`003-binary-archaeology`

compare the original and normalized binary structures to locate inserted, removed and modified regions.


## sample credits

special thanks to the original brush creators whose work made this experiment possible.

| brush | source |
|---|---|
| Toothbrush | [Pinterest post](https://id.pinterest.com/pin/1015843259741783353/) |
| butchpup lineart | [Pinterest post](https://mx.pinterest.com/pin/1086986060091159643/) |
| toe tickler 2000 | [Pinterest post](https://mx.pinterest.com/pin/1015702522220124117/) |

these brushes are used as research samples for binary format analysis and software interoperability.

all rights remain with their respective creators. WhatTheBrush does not claim ownership of these brushes or their accompanying artwork.

the project's MIT license does not extend to third-party brush samples or artwork.

original creator attribution is pending verification. the links above document where the research samples were obtained.

if you are one of the original creators and would like to correct an attribution or request removal, please open an issue.

thank you for indirectly contributing to IPBZ format research!

— the WhatTheBrush research team & princess kenny 👑
