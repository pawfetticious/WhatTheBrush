# unknown fields

this document tracks unidentified fields, partially understood structures nd unresolved hypotheses.

## external header

| offset | size | observation |
|---|---:|---|
| `0x04` | 4 bytes | two distinct sequences observed |

possible purposes remain unknown.

## internal header

| offset | size | observation |
|---|---:|---|
| `0x00` | 4 bytes | constant `01000202` across 36 samples |
| `0x08` | 4 bytes | constant `00020000` across 36 samples |
| `0x0C` | 4 bytes | candidate instance identifier |
| `0x10` | 4 bytes | candidate base brush identifier |

## identifier hypotheses

### instance identifier

observations suggest that the field at `0x0C` may identify a brush instance.

its value can change when a brush is imported again.

the exact allocation rules, persistence behavior nd uniqueness guarantees remain unknown.

### base brush identifier

experiment 011 provides evidence that the field at `0x10` identifies the underlying brush type or base brush.

further testing is required to determine its complete range nd semantics.

## unresolved questions

- what determines the external header variant?
- what do the internal constant fields represent?
- are there reserved or unused bytes?
- are optional fields present?
- are boolean parameters packed into bit flags?
- are there undocumented legacy parameters?
- does IPBZ contain a custom integrity verification mechanism?

## interpretation rules

a constant value does not necessarily indicate padding.

an unknown field should not be assumed to be safe to remove, replace or modify.

hypotheses should remain explicitly labeled until supported by reproducible experiments.

## research references

- [experiment 008](../samples/experiments/008-header-compression/)
- [experiment 010](../samples/experiments/010-internal-header-mapping/)
- [experiment 011](../samples/experiments/011-base-brush-identifiers/)

the mysterious byte collection. glorious.
