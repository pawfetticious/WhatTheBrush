
"""
WhatTheBrush — IPBZ binary comparator
Unofficial ibisPaint brush research tool.
"""

import argparse
import struct
import hashlib
from pathlib import Path


def find_differences(a, b):
    differences = []
    start = None

    for offset in range(min(len(a), len(b))):
        if a[offset] != b[offset]:
            if start is None:
                start = offset
        elif start is not None:
            differences.append((start, offset))
            start = None

    if start is not None:
        differences.append((start, min(len(a), len(b))))

    return differences


def interpret_field(data, offset):
    if offset + 4 > len(data):
        return None

    return {
        "hex": data[offset:offset + 4].hex().upper(),
        "uint32": struct.unpack_from(">I", data, offset)[0],
        "int32": struct.unpack_from(">i", data, offset)[0],
        "float32": struct.unpack_from(">f", data, offset)[0],
    }


def compare(a, b):
    print("=== WhatTheBrush binary comparator ===\n")

    print(f"Sample A: {len(a)} bytes")
    print(f"Sample B: {len(b)} bytes")
    print(f"Size difference: {len(b) - len(a):+d}")

    print(f"\nSHA-256 A: {hashlib.sha256(a).hexdigest()}")
    print(f"SHA-256 B: {hashlib.sha256(b).hexdigest()}")

    if a == b:
        print("\n[OK] Samples are byte-for-byte identical.")
        return

    if len(a) != len(b):
        print("\n[WARNING] Different sample lengths.")
        print("Insertions or deletions may shift subsequent offsets.")
        print("Comparison is positional, not alignment-aware.")

    differences = find_differences(a, b)
    changed_bytes = sum(end - start for start, end in differences)

    print(f"\nChanged bytes in shared range: {changed_bytes}")
    print(f"Changed regions: {len(differences)}")

    affected_fields = set()

    for start, end in differences:
        print(f"\n--- 0x{start:04X} to 0x{end - 1:04X} ---")
        print(f"A: {a[start:end].hex(' ').upper()}")
        print(f"B: {b[start:end].hex(' ').upper()}")

        for offset in range(start, end):
            affected_fields.add(offset - offset % 4)

    print("\n=== Candidate numerical interpretations ===")

    for offset in sorted(affected_fields):
        field_a = interpret_field(a, offset)
        field_b = interpret_field(b, offset)

        if field_a is None or field_b is None:
            continue

        print(f"\nField at 0x{offset:04X}")
        print(f"  HEX:     {field_a['hex']} -> {field_b['hex']}")
        print(f"  UINT32:  {field_a['uint32']} -> {field_b['uint32']}")
        print(f"  INT32:   {field_a['int32']} -> {field_b['int32']}")
        print(f"  FLOAT32: {field_a['float32']:.9g} -> {field_b['float32']:.9g}")

    if len(a) != len(b):
        shared = min(len(a), len(b))

        print("\n=== Unmatched trailing bytes ===")
        print(f"A: {a[shared:].hex(' ').upper() or '(none)'}")
        print(f"B: {b[shared:].hex(' ').upper() or '(none)'}")

    print("\n[OK] Comparison complete.")


def main():
    parser = argparse.ArgumentParser(
        description="WhatTheBrush binary comparator"
    )

    parser.add_argument("sample_a", type=Path)
    parser.add_argument("sample_b", type=Path)

    args = parser.parse_args()

    try:
        a = args.sample_a.read_bytes()
        b = args.sample_b.read_bytes()

        compare(a, b)

    except OSError as error:
        parser.exit(1, f"[ERROR] {error}\n")


if __name__ == "__main__":
    main()
