# experiment 011 — base brush identifiers nd initial opacity

## objective

investigate the relationship between the candidate identifiers discovered in experiment 010, nd determine how an individual brush parameter is represented in the decompressed data.

## testing environment

- ibisPaint for Windows
- version: `1.4.1.6.0`
- Python 3.11.3
- 8 brush QR samples

## methodology

five default brushes were exported nd compared:

- digital pencil
- dip pen (hard)
- dip pen (soft)
- felt tip pen (hard)
- felt tip pen (soft)

the hard dip pen was then duplicated nd renamed to `TEST 011`.

three versions of this custom brush were exported, changing only its initial opacity:

- 100%
- 50%
- 25%

the QR payloads were decoded, decompressed nd compared.

## results

### identifier fields

the comparison supports the following interpretations:

| offset | size | candidate purpose |
|---|---:|---|
| `0x0C` | 4 bytes | brush instance identifier |
| `0x10` | 4 bytes | base brush identifier |

the default brushes contain different identifier values, while the duplicated brush retains an association with its original base brush.

this supports the hypothesis that these fields represent two different kinds of identifiers.

global uniqueness nd identifier allocation rules remain under investigation.

### initial opacity

initial opacity was mapped to the following field:

| property | value |
|---|---|
| offset | `0x24–0x27` |
| size | 4 bytes |
| type | IEEE 754 float32 |
| byte order | big endian |
| representation | normalized value |

the tested opacity values correspond to:

| opacity | float value | hexadecimal |
|---|---:|---|
| 100% | 1.0 | `3F800000` |
| 50% | 0.5 | `3F000000` |
| 25% | 0.25 | `3E800000` |

this demonstrates that at least one percentage-based brush parameter is stored as a normalized floating-point value rather than a literal percentage integer.

## reproduction

run the verification script from the experiment directory:

```sh
python verify011.py
```

expected output:

```text
PASS: 8 samples; identifier and opacity observations reproduced
```

## verification status

the verification script was successfully executed locally.

all 8 samples passed the implemented checks.

## conclusion

this experiment provides additional evidence for the distinction between brush instance identifiers nd base brush identifiers.

it also establishes the location, numerical representation nd byte order of the initial opacity parameter in the tested brush samples.

further experiments will investigate whether other brush parameters follow the same representation.

WE FOUND AN ACTUAL BRUSH PARAMETER. FINALLY.
