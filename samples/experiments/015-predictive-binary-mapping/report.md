# IPBZ inference report

- input binaries: 50
- valid binaries: 50
- unique valid binaries: 42
- rejected binaries: 0

## structural groups

- name_layout: 41 unique samples
- unclassified_size_308: 1 unique samples

- name candidates: 41
- aligned numeric windows: 172
- constant regions: 19
- low-bit variability candidates: 79

## plausible varying float32 windows

| group | reference | offset | distinct | values |
|---|---|---|---:|---|
| name_layout | absolute | 0x14 | 3 | 3, 10, 178 |
| name_layout | absolute | 0x18 | 3 | 30, 120, 16384 |
| name_layout | absolute | 0x1C | 4 | 0, 0.33, 1, 2 |
| name_layout | absolute | 0x20 | 2 | 0, 0.23 |
| name_layout | absolute | 0x24 | 4 | 0.01, 0.73, 1, 2 |
| name_layout | absolute | 0x28 | 3 | 0.01, 1, 2 |
| name_layout | absolute | 0x2C | 5 | 0, 0.1, 80, 90, 180 |
| name_layout | absolute | 0x30 | 5 | 0.07, 0.115, 0.22, 0.5, 0.75 |
| name_layout | absolute | 0x34 | 5 | 0.42, 0.5, 0.75, 0.8, 1 |
| name_layout | absolute | 0x3C | 3 | 0, 0.1, 1 |
| name_layout | absolute | 0x40 | 2 | 0, 1 |
| name_layout | absolute | 0x44 | 2 | 0, 1 |
| name_layout | absolute | 0x48 | 2 | 0, 0.51 |
| name_layout | absolute | 0x4C | 2 | 0, 0.35 |
| name_layout | absolute | 0x78 | 3 | 0, -0.41, -0.73 |
| name_layout | absolute | 0x7C | 2 | 0, 0.59 |
| name_layout | absolute | 0x80 | 2 | 0, 0.54 |
| name_layout | absolute | 0x90 | 2 | 0, 0.81 |
| name_layout | absolute | 0x94 | 2 | 0, 0.1 |
| name_layout | absolute | 0x98 | 2 | 0.3, 1 |
| name_layout | name_end | 0x38 | 2 | 0, 0.67 |
| name_layout | name_end | 0x48 | 3 | 0, 0.29, 0.5 |
| name_layout | name_end | 0x4C | 2 | 0, 0.5 |
| name_layout | name_end | 0x64 | 2 | 0.2149992, 0.689 |

## limitations

All inferred fields are candidates, not semantic identifications. Constant bytes are constant only in this corpus. Single-sample groups provide no variability evidence. Four-byte windows assume alignment relative to their section. Name layout uses the existing 0xC4 length hypothesis and size formula; other layouts are separated by size only. Low-bit variability is not proof of boolean flags
