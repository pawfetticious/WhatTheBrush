# header experiment- 005 — under pressure

> HOLY FRICK.

## objective

identify the purpose and serialization layout of extension A, discovered during H003 and H004, and validate its structure through controlled modification and synthetic QR generation.

## hypothesis

the repeated integers and floating-point values observed in extension A may represent pressure adjustment curves for brush thickness and opacity.

## methodology

the normalized `butchpup lineart` brush was used as the experimental template.

the following parameters were independently investigated through controlled exports:

- thickness pressure adjustment activation
- opacity pressure adjustment activation
- thickness curve coordinates
- opacity curve coordinates
- variable control point counts

all QR payloads were decoded and decompressed using the existing IPBZ research workflow.

## experimental samples

| sample | thickness points | opacity points | decoded size | flags |
|---|---:|---:|---:|---|
| base | 2 | 2 | 398 | `0x02` |
| thicknesson | 2 | 2 | 398 | `0x06` |
| thicknessmod | 2 | 2 | 398 | `0x06` |
| opacityon | 2 | 2 | 398 | `0x0A` |
| opacitymod | 2 | 2 | 398 | `0x0A` |
| thicknesstwo | 4 | 2 | 414 | `0x06` |
| opacitythre | 4 | 5 | 438 | `0x0E` |
| synthetic-pressure | 5 | 3 | 430 | `0x0E` |

all decoded sizes are expressed in bytes.

previously modified curve coordinates were retained in some subsequent exports, even when their corresponding pressure adjustment was disabled.

## H005.1 — activation flag discovery

a byte at offset `0x12C` in the experimental brush controls multiple settings.

the following masks were identified through controlled activation:

| mask | meaning |
|---|---|
| `0x04` | thickness pressure adjustment enabled |
| `0x08` | opacity pressure adjustment enabled |
| `0x02` | preexisting flag, unresolved |

both pressure adjustments can be enabled simultaneously.

other bits must be preserved when modifying this field.

the absolute offset is specific to the tested brush layout and should not be assumed to be universal.

## H005.2 — variable-length curve discovery

adding two intermediate control points to the thickness curve increased the decoded payload size from 398 to 414 bytes.

the corresponding point count increased from 2 to 4.

each additional point occupies exactly eight bytes.

this observation invalidates the earlier assumption that extension A always occupies 44 bytes.

## H005.3 — independent pressure curves

three intermediate points were subsequently added to the opacity curve while preserving the four-point thickness curve.

the decoded payload increased from 414 to 438 bytes, matching the predicted increase of 24 bytes.

both curves therefore contain independently serialized point counts and coordinate arrays.

## serialization layout

all identified numerical fields use big-endian byte order.

```text
PressurePoint:
    float32 x
    float32 y

PressureCurve:
    uint32 point_count
    PressurePoint points[point_count]

ExtensionA:
    PressureCurve thickness
    PressureCurve opacity
    byte unknown[4]
```

the final four bytes of extension A remain unidentified.

### coordinate representation

control point coordinates are normalized to the range of 0.0–1.0.

the serialized vertical coordinate is inverted relative to the displayed response:

```text
pressure = x
response = 1.0 - y
```

a default linear pressure curve is represented by:

```text
point_count = 2

point[0] = (0.0, 1.0)
point[1] = (1.0, 0.0)
```

### dynamic size calculation

```text
curve_size = 4 + 8 * point_count

extension_a_size =
    12 + 8 * (thickness_count + opacity_count)
```

the previously observed 44-byte extension corresponds to two curves containing two points each.

## H005.4 — synthetic pressure curve writeback

a synthetic IPBZ payload was constructed using the normalized brush as a template.

both pressure curves were replaced with custom control point arrays.

the corresponding activation flags were enabled, and the internal length and footer were updated.

the modified payload was compressed using raw DEFLATE and encoded into a QR image.

### synthetic thickness curve

| pressure | displayed response | serialized y |
|---:|---:|---:|
| 0.00 | 0.00 | 1.00 |
| 0.25 | 0.80 | 0.20 |
| 0.50 | 0.25 | 0.75 |
| 0.75 | 0.90 | 0.10 |
| 1.00 | 1.00 | 0.00 |

### synthetic opacity curve

| pressure | displayed response | serialized y |
|---:|---:|---:|
| 0.00 | 0.20 | 0.80 |
| 0.50 | 0.90 | 0.10 |
| 1.00 | 1.00 | 0.00 |

### generated payload

| property | value |
|---|---|
| container header | `4950425A00022344` |
| complete IPBZ size | 187 bytes |
| decoded size | 430 bytes |
| thickness point count | 5 |
| opacity point count | 3 |
| activation flags | `0x0E` |

### import verification

the generated QR was successfully imported into ibisPaint.

both synthetic curves appeared in the pressure adjustment interface with the expected control point counts and approximate coordinate positions.

this provides direct writeback validation of the proposed coordinate representation and variable-length curve structure.

## interpolation observation

ibisPaint displays smooth curves between control points rather than simple linear segments.

the exact interpolation algorithm has not yet been identified.

the visual appearance suggests a smooth interpolation method, but no specific mathematical implementation has been confirmed.

## implications for rigcraft

these findings provide the foundation for:

- importing IPBZ pressure curves
- independent thickness and opacity response curves
- variable-length control point arrays
- custom pressure curve editing
- compatible pressure curve serialization
- synthetic IPBZ export

an exact reproduction of ibisPaint's brush rendering behavior will require further investigation of its interpolation method.

## corrections to previous findings

extension A was initially described as a fixed 44-byte block in H003 and H004.

H005 demonstrates that its size depends on the number of serialized pressure curve control points.

the 44-byte representation remains valid for the tested default two-point curves, but it is not a universal fixed size.

## limitations

- testing was performed using one brush template.
- absolute offsets may vary with other brush layouts.
- the exact interpolation algorithm remains unresolved.
- the remaining four bytes of extension A are unidentified.
- extension B remains semantically unmapped.
- visual curve acceptance does not establish identical stroke rendering.
- maximum supported point counts have not been tested.

## sample credits

the experimental brush template is `butchpup lineart`.

[source on Pinterest](https://mx.pinterest.com/pin/1086986060091159643/)

original creator attribution is pending verification.

the original brush belongs to its respective creator and is not covered by the WhatTheBrush MIT license.

## status

completed — variable-length pressure curve serialization identified and successfully validated through synthetic QR writeback.

## next experiment

H006 — synthetic historical layout migration.

## research team

- **lead reverse engineer:** rory
- **historical compatibility department:** princess kenny
- **quality assurance:** craig
- **package management:** pip pirrip
- **corporate mascot:** tweek
- **chief nap officer:** pipsa
- **self-appointed CEO:** eric cartman

---

*we made a pressure curve outside ibisPaint.*

*ibisPaint accepted it.*

*Life is good.*
