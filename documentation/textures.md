# shapes, patterns nd textures

## status

not mapped yet.

## research objectives

determine how IPBZ represents:

- brush tip shapes.
- brush patterns.
- built-in textures.
- custom textures, if supported by the format.
- texture-related parameters.
- references to internal brush resources.

## open questions

- are texture references stored as numerical identifiers?
- does the QR contain actual texture data?
- are brush shapes nd patterns stored separately?
- does changing a texture affect the length of the decompressed data?
- do different brush types use different resource structures?

## proposed methodology

export multiple versions of the same brush while changing only its shape, pattern or texture.

compare the decompressed binary data nd identify consistent differences.

## findings

no confirmed texture fields at the moment.

the textures have not confessed yet.
