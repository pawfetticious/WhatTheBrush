# header experiment 001 — the IPBZ multiverse

> yeah,,, i realized my brushes qrs may have different headers to the predefault brushes, so i decided to create this new folder

## objective

investigate variations in the eight-byte IPBZ container header using publicly shared ibisPaint brush QR codes obtained from pinterest.

previous experiments primarily focused on brushes exported from our local ibisPaint installation. this experiment expands the sample population to externally distributed brushes that may have been created using different versions of the application.

## samples

10 images containing 11 primary brush QR codes were collected.

| sample | brush name |
|---|---|
| 001 | Toothbrush |
| 002 | butchpup lineart |
| 003 | Color Splatter |
| 004 | Skin Detail |
| 005 | o((*^▽^*))o |
| 006 | Stranger pen |
| 007 | Musical Salad |
| 008 | REALLY COOL BRUSH |
| 009 | i like this brush |
| 010 | toe tickler 2000 |
| 011 | chinese-named brush |

an additional miniature QR code appears inside one of the reference images and is excluded from the primary sample set.

yes, toe tickler 2000 is an actual research sample. no, we are not changing its name.

## methodology

1. collect the original QR images.
2. decode each QR into its binary payload.
3. validate the `IPBZ` magic signature.
4. record the complete eight-byte container header.
5. attempt raw DEFLATE decompression beginning at offset `0x08`.
6. record compressed and decompressed sizes.
7. validate previously discovered internal length and footer relationships.
8. group samples by their complete container headers.

## provisional container layout

| offset | size | description |
|---|---|---|
| `0x00` | 4 bytes | IPBZ magic signature |
| `0x04` | 2 bytes | unknown field A |
| `0x06` | 2 bytes | unknown field B |
| `0x08` | variable | candidate raw DEFLATE stream |

the separation of the unknown header bytes into two fields is provisional.

## validation rules

the following relationships were established during earlier experiments and will be tested against the external samples:

- magic signature: `49 50 42 5A`
- raw DEFLATE compression
- internal length: decompressed size minus 12
- signed footer: 4 minus decompressed size

## preliminary findings

earlier observations suggest that externally distributed brushes may contain different container headers and serialized structure sizes.

however, the exact header inventory, sample sizes and compatibility statistics require reproducible binary verification before being considered confirmed results.

different headers do not necessarily indicate different format versions.

## relevance to rigcraft

a compatible IPBZ importer should not assume that every brush uses the same container header or serialized structure.

understanding these variations will help develop:

- support for older brush exports
- version-aware parsing
- structural validation
- normalization into a common brush representation
- graceful handling of unsupported variants

## limitations

- the sample population is relatively small.
- original ibisPaint versions are unknown.
- pinterest may recompress or resize QR images.
- the meaning of the unknown header fields remains unresolved.
- no claim of exhaustive format coverage is made.

## next experiment

`002-import-export-normalization`

selected external brushes will be imported into the current ibisPaint installation and reexported without intentionally modifying their settings.

the original and reexported binary payloads will then be compared to investigate possible serialization migration.


## research environment

- python
- pillow
- pyzbar
- zlib
- windows
- ibisPaint

## status

sample collection complete. binary verification pending.

---
