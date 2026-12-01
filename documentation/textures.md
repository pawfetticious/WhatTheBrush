# shapes, patterns nd textures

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

the textures have partially confessed.
