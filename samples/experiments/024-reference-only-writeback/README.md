# experiment 024 — congrats!! its an... coral but thinks its a block!??!?!

**status:** successful import; functional hypothesis supported

## objective

investigate whether the first 16-byte resource reference affects brush rendering independently of the numerical pattern identifier.

## methodology

1. decode the original coral QR.
2. replace the first resource reference at `0xA0–0xAF` with the corresponding block reference.
3. preserve the numerical coral identifier.
4. recompress the modified IPBZ data.
5. generate and import the modified QR.
6. inspect the displayed pattern and resulting brush strokes.

## binary modification

| field | original | modified |
|---|---|---|
| numerical ID | coral | coral |
| first reference | coral | block |
| second reference | unchanged | unchanged |

original reference:

`2F69BBF051A42BDA7F788A971471BD3E`

replacement reference:

`AE18B70DE01611C366EE41A3C910E980`

the numerical identifier remains `00517C69`.

## observed import behavior

according to the experimenter's manual import test:

- QR import succeeded.
- the interface displayed coral.
- the resulting brush stroke appeared to use block.

## working hypothesis

the numerical pattern identifier may control pattern metadata or interface selection, while the first resource reference may determine the graphical resource used during rendering.

## significance

an IPBZ importer may need to interpret both fields to reproduce the original brush accurately.

## limitations

the rendering observation is based on a manual test.

controlled visual comparisons and additional pattern conversions are required to establish the exact responsibilities of both fields.

the second reference remains unidentified.

## samples

- `CORAL.webp`
- `BLOCK.webp`
- `tuik024-reference-only.png`

## corporate report

coral thinks it is block.

coral draws like block.
