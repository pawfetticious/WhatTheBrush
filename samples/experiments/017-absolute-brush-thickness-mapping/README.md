# experiment 017 — absolute brush thickness mapping

## objective

identify the binary field responsible for the absolute brush thickness (px) in ibisPaint's IPBZ format and validate whether modifying this field produces a functional brush.

## methodology

five QR samples were exported with different absolute brush thickness values while keeping the remaining brush settings unchanged.

the QR payloads were decoded, decompressed using raw DEFLATE, and compared at the binary level.

## results

| sample | thickness (px) | hexadecimal representation |
|---|---:|---|
| 3.png | 3.0 | 40400000 |
| 5.png | 5.0 | 40A00000 |
| 12.png | 12.5 | 41480000 |
| 20.png | 20.0 | 41A00000 |
| 30.png | 30.0 | 41F00000 |

### identified field

- offset: `0x14`
- size: 4 bytes
- type: IEEE 754 Float32
- byte order: big-endian
- unit: pixels

the observed values correspond to the absolute brush thickness rather than the normalized initial thickness investigated in experiment 016.

## binary modification test

the 20 px sample was selected as a template.

the field at `0x14` was modified from `41A00000` (20.0) to `418C0000` (17.5).

the modified binary was recompressed and encoded into a new QR code.

### manual import validation

- QR accepted by ibisPaint: PASS
- displayed thickness: 17.5 px
- brush functionality: PASS
- drawing functionality: PASS

the modified brush was successfully imported and used for drawing.

## remaining observations

the adjacent field at `0x18` appears to contain a thickness-related value, potentially the maximum brush thickness. its purpose has not been experimentally confirmed.

## conclusion

the field at `0x14` represents absolute brush thickness in pixels for the tested IPBZ structure.

both reading and modification were successfully demonstrated.

compatibility with other IPBZ variants remains untested.

## important scientific announcement

the tuik has successfully acquired a thickness of 17.5 pixels.

we are NOT spreading hexadecimal misinformation here.
