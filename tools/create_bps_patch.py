#!/usr/bin/env python3
"""Create a standards-compliant BPS patch from a base ROM and a built target.

The encoder uses SourceRead runs for unchanged bytes at the same offset and
TargetRead runs for changed bytes. It is deliberately simple and deterministic;
it does not distribute either ROM.
"""
from __future__ import annotations

import argparse
import struct
import sys
import zlib
from pathlib import Path


def encode_number(value: int) -> bytes:
    """Encode an unsigned BPS variable-length integer."""
    if value < 0:
        raise ValueError("BPS numbers cannot be negative")
    out = bytearray()
    while True:
        byte = value & 0x7F
        value >>= 7
        if value == 0:
            out.append(byte | 0x80)
            return bytes(out)
        out.append(byte)
        value -= 1


def _action(mode: int, length: int) -> bytes:
    if mode not in (0, 1) or length < 1:
        raise ValueError("invalid BPS action")
    return encode_number(((length - 1) << 2) | mode)


def create_patch(source: bytes, target: bytes, metadata: bytes = b"") -> bytes:
    """Return a BPS1 patch transforming source into target."""
    patch = bytearray(b"BPS1")
    patch.extend(encode_number(len(source)))
    patch.extend(encode_number(len(target)))
    patch.extend(encode_number(len(metadata)))
    patch.extend(metadata)

    pos = 0
    while pos < len(target):
        unchanged = pos < len(source) and source[pos] == target[pos]
        end = pos + 1
        while end < len(target):
            same = end < len(source) and source[end] == target[end]
            if same != unchanged:
                break
            end += 1
        length = end - pos
        patch.extend(_action(0 if unchanged else 1, length))
        if not unchanged:
            patch.extend(target[pos:end])
        pos = end

    patch.extend(struct.pack("<I", zlib.crc32(source) & 0xFFFFFFFF))
    patch.extend(struct.pack("<I", zlib.crc32(target) & 0xFFFFFFFF))
    patch.extend(struct.pack("<I", zlib.crc32(patch) & 0xFFFFFFFF))
    return bytes(patch)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path, help="user-supplied compatible base ROM")
    parser.add_argument("--target", required=True, type=Path, help="built target ROM")
    parser.add_argument("--output", required=True, type=Path, help="destination .bps file")
    args = parser.parse_args(argv)

    try:
        source = args.source.read_bytes()
        target = args.target.read_bytes()
        if not source or not target:
            raise ValueError("source and target ROM files must be non-empty")
        patch = create_patch(source, target)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_bytes(patch)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(f"BPS patch created: {args.output} ({len(patch)} bytes)")
    print(f"Source CRC32: {zlib.crc32(source) & 0xFFFFFFFF:08x}")
    print(f"Target CRC32: {zlib.crc32(target) & 0xFFFFFFFF:08x}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
