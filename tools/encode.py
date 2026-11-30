
"""
WhatTheBrush — experimental IPBZ encoder
Unofficial ibisPaint brush research tool.

Import compatibility is not yet verified.
"""

import argparse
import struct
import zlib
from pathlib import Path

import qrcode


def compress_data(data):
    compressor = zlib.compressobj(
        level=9,
        wbits=-15
    )

    return compressor.compress(data) + compressor.flush()


def encode_ipbz(data, header):
    if len(header) != 8:
        raise ValueError("Invalid header length")

    if header[:4] != b"IPBZ":
        raise ValueError("Invalid IPBZ signature")

    if len(data) < 44:
        raise ValueError("Incomplete brush data")

    internal_length = struct.unpack_from(">I", data, 4)[0]
    footer = struct.unpack_from(">i", data, len(data) - 4)[0]

    if internal_length != len(data) - 12:
        raise ValueError("Invalid internal length")

    if footer != 4 - len(data):
        raise ValueError("Invalid footer")

    payload = header + compress_data(data)

    # Verify lossless compression.
    restored = zlib.decompress(payload[8:], wbits=-15)

    if restored != data:
        raise ValueError("Round-trip verification failed")

    return payload


def generate_qr(payload, output):
    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4
    )

    qr.add_data(payload, optimize=0)
    qr.make(fit=True)

    image = qr.make_image(
        fill_color="black",
        back_color="white"
    )

    image.save(output)


def main():
    parser = argparse.ArgumentParser(
        description="WhatTheBrush experimental IPBZ encoder"
    )

    parser.add_argument("input", type=Path)

    parser.add_argument(
        "--template",
        type=Path,
        required=True,
        help="Original IPBZ payload used as header template"
    )

    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=Path("reconstructed.png")
    )

    args = parser.parse_args()

    try:
        data = args.input.read_bytes()
        original = args.template.read_bytes()

        header = original[:8]
        payload = encode_ipbz(data, header)

        args.output.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        generate_qr(payload, args.output)

        binary_output = args.output.with_suffix(".ipbz")
        binary_output.write_bytes(payload)

        print("=== WhatTheBrush IPBZ encoder ===")
        print(f"Header: {header.hex().upper()}")
        print(f"Decoded size: {len(data)} bytes")
        print(f"Original payload: {len(original)} bytes")
        print(f"New payload: {len(payload)} bytes")
        print(f"Identical payload: {payload == original}")
        print(f"QR output: {args.output}")
        print(f"Binary output: {binary_output}")

        print("\n[PASS] Binary round-trip verification")
        print("[PENDING] ibisPaint import validation")

    except (OSError, ValueError, zlib.error) as error:
        parser.exit(1, f"[ERROR] {error}\n")


if __name__ == "__main__":
    main()
