# Experiment 016 — Initial thickness mapping

## Objective

Identify the binary field responsible for the initial thickness parameter in ibisPaint brushes.

## Hypothesis

The original hypothesis suggested that offsets `0x14` and `0x18` were related to brush thickness.

However, this experiment investigated the initial thickness percentage instead of the absolute brush thickness in pixels.

## Methodology

- Base brush: Dip Pen (Hard).
- Brush name: TEST 016.
- Modified parameter: Initial thickness (Grosor del inicio).
- All other brush parameters were kept unchanged.
- Five brush QR codes were exported, decoded and compared.

## Results

| Initial thickness | Offset 0x1C–0x1F | Float32 value |
|---|---|---|
| 3% | `3C F5 C2 8F` | 0.03 |
| 10% | `3D CC CC CD` | 0.10 |
| 25% | `3E 80 00 00` | 0.25 |
| 50% | `3F 00 00 00` | 0.50 |
| 100% | `3F 80 00 00` | 1.00 |

## Identified field

| Property | Value |
|---|---|
| Offset | `0x1C` |
| Size | 4 bytes |
| Data type | IEEE 754 float32 |
| Byte order | Big-endian |
| Parameter | Initial thickness |
| Representation | Percentage / 100 |
| Status | Experimentally identified |

## Conclusion

The observed values support the identification of offset `0x1C` as the initial thickness parameter, stored as a normalized big-endian float32.

Offsets `0x14` and `0x18` remained unchanged during this experiment.

The absolute brush thickness in pixels will be investigated separately in experiment 017.

## Limitations

External modification and successful reimport of this specific parameter have not yet been tested.

Compatibility across different brush types and ibisPaint versions remains unverified.

## Additional notes

this experiment was originally supposed to investigate absolute brush thickness but i accidentally modified the initial thickness instead.

task failed successfully.

also known internally as espermito 016. dont ask.
