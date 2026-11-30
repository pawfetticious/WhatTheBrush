
"""
WhatTheBrush — IPBZ decoder
Unofficial ibisPaint brush QR research tool.

Based on experiments 008–011.
"""

import argparse
import hashlib
import json
import struct
import zlib
from pathlib import Path


def extract_qr(path):
    from PIL import Image
    from pyzbar.pyzbar import decode

    results = decode(Image.open(path))

    for result in results:
        if result.type != "QRCODE":
            continue

        raw = result.data
        candidates = [raw]

        # Some ZBar versions convert binary data to UTF-8.
        try:
            candidates.append(
                raw.decode("utf-8").encode("latin-1")
            )
        except UnicodeError:
            pass

        for payload in candidates:
            if not payload.startswith(b"IPBZ"):
                continue

            try:
                decompress_ipbz(payload)
                return payload
            except (ValueError, zlib.error):
                continue

    raise ValueError("No valid IPBZ QR payload found")


def decompress_ipbz(payload):
    if len(payload) <= 8:
        raise ValueError("Incomplete IPBZ payload")

    if payload[:4] != b"IPBZ":
        raise ValueError("Invalid IPBZ signature")

    return zlib.decompress(payload[8:], wbits=-15)


def inspect_data(payload, data):
    if len(data) < 44:
        raise ValueError("Incomplete decoded structure")

    internal_length = struct.unpack_from(">I", data, 4)[0]
    footer = struct.unpack_from(">i", data, len(data) - 4)[0]

    return {
        "signature": "IPBZ",
        "external_header": payload[:8].hex(),
        "compression": "raw DEFLATE",
        "compressed_offset": 8,
        "payload_size": len(payload),
        "compressed_size": len(payload) - 8,
        "decoded_size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),

        "internal_header": {
            "unknown_0x00": data[0:4].hex(),
            "internal_length": internal_length,
            "unknown_0x08": data[8:12].hex(),
            "candidate_instance_id": struct.unpack_from(
                ">I", data, 0x0C
            )[0],
            "candidate_base_brush_id": struct.unpack_from(
                ">I", data, 0x10
            )[0],
        },

        "parameters": {
            "initial_opacity": struct.unpack_from(
                ">f", data, 0x24
            )[0]
        },

        "footer": footer,

        "validation": {
            "internal_length_valid":
                internal_length == len(data) - 12,
            "footer_valid":
                footer == 4 - len(data),
        },
    }


def main():
    parser = argparse.ArgumentParser(
        description="WhatTheBrush IPBZ decoder"
    )

    parser.add_argument(
        "input",
        type=Path,
        help="QR image or raw IPBZ binary"
    )

    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=Path("output"),
        help="Output directory"
    )

    args = parser.parse_args()

    try:
        if args.input.suffix.lower() in {
            ".png", ".jpg", ".jpeg", ".bmp", ".webp"
        }:
            payload = extract_qr(args.input)
        else:
            payload = args.input.read_bytes()

        data = decompress_ipbz(payload)
        report = inspect_data(payload, data)

        args.output.mkdir(parents=True, exist_ok=True)
        name = args.input.stem

        (args.output / f"{name}.ipbz").write_bytes(payload)
        (args.output / f"{name}.bin").write_bytes(data)

        report_text = json.dumps(
            report,
            indent=2,
            ensure_ascii=False
        )

        (args.output / f"{name}.json").write_text(
            report_text,
            encoding="utf-8"
        )

        print(report_text)
        print("\n[OK] IPBZ decoded successfully")

    except (OSError, ValueError, zlib.error, ImportError) as error:
        parser.exit(1, f"[ERROR] {error}\n")


if __name__ == "__main__":
    main()
