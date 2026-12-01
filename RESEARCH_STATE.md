# research state — H005 checkpoint

| decoded offset | type | interpretation | evidence |
|---|---|---|---|
| `0x14` | float32 BE | absolute thickness (px) | 017, manual 17.5 px import |
| `0x18` | float32 BE | maximum thickness (px) | 018, reported 200 px import |
| `0x1C` | float32 BE | initial thickness ratio | 016, candidate; revisit |
| `0x24` | float32 BE | initial opacity ratio | 012, manual 73% import |
| `0x98` | float32 BE | minimum thickness (px) | 019, controlled 1/5/10/15 samples; writeback pending |

these offsets apply to tested layouts only. experiment 018 included a confounding current-thickness change in MAX60.

## historical layouts

H001 examined 11 original QR payloads; H002 examined three additional reexports. all three reexports used `00022344`. these counts are separate from the original 36-sample dataset.

H003–H005 support the following layouts for the tested brush pairs (not a universal version dispatch table):

```text
legacy:       [base][footer]
intermediate: [base][A][footer]
current:      [base][A][B][footer]
```

Toothbrush grew from 316 to 392 bytes, butchpup from 366 to 398, nd toe tickler from 322 to 398. the default A block was 44 bytes nd B was 32 bytes. H005 established that A is variable-length. exact historical application versions nd header semantics remain unknown.

source posts: [Toothbrush](https://id.pinterest.com/pin/1015843259741783353/), [butchpup](https://mx.pinterest.com/pin/1086986060091159643/), [toe tickler](https://mx.pinterest.com/pin/1015702522220124117/). original creator attribution remains pending; these links identify sample sources, not verified authors.

## pressure curves (H005)

```text
curve = uint32_be count + count * (float32_be x, float32_be y)
A = thickness_curve + opacity_curve + unknown[4]
A_size = 12 + 8 * (thickness_count + opacity_count)
pressure = x
response = 1 - y
```

in butchpup, A begins at `0x13E`. the activation byte is at `0x12C`; masks `0x04` nd `0x08` enable thickness nd opacity respectively. preserve other bits. neither absolute offset is established as universal.

| sample | thickness points | opacity points | decoded bytes |
|---|---:|---:|---:|
| base | 2 | 2 | 398 |
| thicknesstwo | 4 | 2 | 414 |
| opacitythre | 4 | 5 | 438 |
| synthetic | 5 | 3 | 430 |

H005.4 manual import screenshot shows the intended five-point thickness nd three-point opacity curves. the intended thickness points (display coordinates) are `(0,0), (.25,.8), (.5,.25), (.75,.9), (1,1)`; opacity points are `(0,.2), (.5,.9), (1,1)`. the displayed interpolation is smooth; its exact algorithm nd stroke behavior remain unresolved. binary figures are recorded experimental results, not a new independent audit.

parse counts with bounds checks before allocating or reading points. do not assume a fixed 44-byte A block. preserve the four unknown bytes nd B.

## pattern identifiers nd resource references

experiments 020–024 investigated built-in patterns. for the tested layout, the pattern ID is a uint32 BE at `0x11E + L`, where L is the encoded brush name length.

| pattern | ID |
|---|---:|
| Block | 3416171 |
| Brushstroke | 4317053 |
| Coral | 5340265 |
| Grunge Texture | 6106466 |

candidate 16-byte resource references begin at `0xA0` nd `0xB4`, with length prefixes at `0x9C` nd `0xB0`. their hash algorithm is unknown. ID-only Coral-to-Block writeback changed the displayed pattern label; reference-only writeback reportedly retained Coral in the UI while producing a Block-like stroke. this supports distinct metadata nd rendering roles, but requires further controlled visual testing.

ibisPaint also exposes a separate texture selector under Tipo. its serialization is not yet mapped. embedded custom textures remain unresolved.

static analysis of the Windows executable identified 389 candidate preset records with a 0x200-byte stride, nd candidate resource pointers at offsets 0x60, 0x98 nd 0x158 within those records. these are native record offsets, NOT serialized IPBZ offsets. resource resolution nd runtime behavior remain pending. do not redistribute proprietary assets.

## unresolved fields

- external header suffix semantics nd historical version mapping.
- internal constants `01000202` nd `00020000`.
- candidate instance ID at `0x0C` nd base brush ID at `0x10`: allocation nd complete semantics.
- pressure activation byte: remaining bits, including `0x02`.
- four bytes following the two pressure curves.
- extension B: 32 bytes in tested samples, field meanings unknown.
- texture selector, resource reference algorithm nd native-to-serialized field correlation.
- exact pressure interpolation, point limits nd historical migration writeback.
- Unicode encoding, optional fields nd integrity mechanisms.

candidate flags from 014 (`0x3B` masks 1/2/4, `0x125` mask 1) remain provisional. unknown bytes are not necessarily padding. preserve them.

next: H006 controlled synthetic historical migration; retain original samples, verify import nd reexport. static preset catalog documentation remains pending. pip is buried in paperwork.
