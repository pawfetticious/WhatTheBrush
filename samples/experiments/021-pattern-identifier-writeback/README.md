# experiment 021 — WE TURNED A CORAL INTO A BLOCK.

**date:** november 30, 2026  
**status:** successful  
**previous experiment:** experiment 020 — pattern identifier mapping

## objective

determine whether the numerical pattern identifier discovered in experiment 020 can be modified directly within the decompressed IPBZ data to change a brush's pattern.

## hypothesis

if the field at `0x126` controls pattern selection, replacing the coral identifier with the block identifier should cause ibispaint to select block upon importing the modified QR.

## methodology

1. decode the original coral brush QR.
2. decompress the IPBZ payload.
3. replace the 32-bit big-endian pattern identifier at `0x126`.
4. preserve the remaining decompressed data.
5. recompress the modified payload and generate a new QR.
6. import the modified QR into ibispaint.
7. inspect the selected pattern.

## binary modification

| property | original | modified |
|---|---|---|
| pattern | coral | block |
| identifier | 5340265 | 3416171 |
| hex | `00 51 7C 69` | `00 34 20 6B` |

the intended modification affects three individual bytes:

| offset | original | modified |
|---|---|---|
| `0x127` | `51` | `34` |
| `0x128` | `7C` | `20` |
| `0x129` | `69` | `6B` |

## results

- QR import: successful.
- expected pattern: block.
- observed pattern: block.
- hypothesis: supported by the import test.

IT ACTUALLY WORKED.

## conclusion

the successful reimport provides experimental evidence that the numerical pattern identifier participates directly in brush pattern selection.

this experiment extends the findings of milestone 002 by demonstrating practical write-back rather than numerical correlation alone.

## limitations

- only one pattern conversion has been tested.
- the offset may vary depending on preceding variable-length fields.
- the behavior of unknown or unavailable identifiers remains untested.
- other resource-related fields require further investigation.
- visual rendering equivalence has not yet been established.

## samples

- `CORAL.webp` — original brush QR.
- `coral-to-block.png` — modified brush QR.
.
- cartman: claiming ownership of the discovery despite contributing absolutely nothing to the iced tea budget.

**three bytes. one successful conversion. another victorious experiment.**
