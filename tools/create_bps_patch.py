#!/usr/bin/env python3
"""Create and verify a BPS patch from a base ROM and a built target.

The encoder uses SourceRead runs for unchanged bytes at the same offset and
TargetRead runs for changed bytes. It never distributes either ROM.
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


def decode_number(data: bytes, pos: int, limit: int) -> tuple[int, int]:
    """Decode one BPS variable-length integer without reading into the footer."""
    value = 0
    shift = 1
    while True:
        if pos >= limit:
            raise ValueError("truncated BPS number")
        byte = data[pos]
        pos += 1
        value += (byte & 0x7F) * shift
        if byte & 0x80:
            return value, pos
        shift <<= 7
        value += shift
        if shift > (1 << 63):
            raise ValueError("BPS number is unreasonably large")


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


def apply_generated_patch(source: bytes, patch: bytes) -> bytes:
    """Apply this project's SourceRead/TargetRead BPS subset and verify CRCs.

    The generated patcher intentionally emits only modes 0 and 1. Other valid
    BPS action modes are rejected rather than being interpreted incorrectly.
    """
    if len(patch) < 16 or patch[:4] != b"BPS1":
        raise ValueError("not a valid BPS1 patch")
    footer = len(patch) - 12
    pos = 4
    source_size, pos = decode_number(patch, pos, footer)
    target_size, pos = decode_number(patch, pos, footer)
    metadata_size, pos = decode_number(patch, pos, footer)
    if source_size != len(source):
        raise ValueError("source size does not match patch")
    if metadata_size > footer - pos:
        raise ValueError("truncated BPS metadata")
    pos += metadata_size

    target = bytearray()
    while len(target) < target_size:
        action, pos = decode_number(patch, pos, footer)
        mode = action & 3
        length = (action >> 2) + 1
        if length > target_size - len(target):
            raise ValueError("BPS action exceeds declared target size")
        if mode == 0:  # SourceRead: same offset as current target position.
            start = len(target)
            end = start + length
            if end > len(source):
                raise ValueError("BPS SourceRead exceeds source size")
            target.extend(source[start:end])
        elif mode == 1:  # TargetRead: literal bytes stored in the patch.
            end = pos + length
            if end > footer:
                raise ValueError("truncated BPS TargetRead data")
            target.extend(patch[pos:end])
            pos = end
        else:
            raise ValueError(f"unsupported BPS action mode: {mode}")

    if pos != footer:
        raise ValueError("unexpected data between BPS actions and footer")
    expected_source_crc, expected_target_crc, expected_patch_crc = struct.unpack_from(
        "<III", patch, footer
    )
    if (zlib.crc32(source) & 0xFFFFFFFF) != expected_source_crc:
        raise ValueError("BPS source CRC32 mismatch")
    if (zlib.crc32(target) & 0xFFFFFFFF) != expected_target_crc:
        raise ValueError("BPS target CRC32 mismatch")
    if (zlib.crc32(patch[:footer + 8]) & 0xFFFFFFFF) != expected_patch_crc:
        raise ValueError("BPS patch CRC32 mismatch")
    return bytes(target)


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
        reconstructed = apply_generated_patch(source, patch)
        if reconstructed != target:
            raise ValueError("internal BPS round-trip verification failed")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_bytes(patch)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(f"BPS patch created and round-trip verified: {args.output} ({len(patch)} bytes)")
    print(f"Source CRC32: {zlib.crc32(source) & 0xFFFFFFFF:08x}")
    print(f"Target CRC32: {zlib.crc32(target) & 0xFFFFFFFF:08x}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
