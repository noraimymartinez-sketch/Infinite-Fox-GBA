#!/usr/bin/env python3
"""Verify a local ROM file against a separately confirmed SHA-256 digest.

This tool never downloads, stores, or distributes ROM files. A digest must come
from a trusted compatibility reference; the script does not identify revisions
by guessing.
"""
from __future__ import annotations
import argparse
import hashlib
import re
import sys
from pathlib import Path

SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")

def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def verify(path: Path, expected_sha256: str) -> tuple[bool, str]:
    if not SHA256_RE.fullmatch(expected_sha256):
        return False, "Expected SHA-256 must be exactly 64 hexadecimal characters"
    if not path.is_file():
        return False, f"ROM file does not exist or is not a regular file: {path}"
    actual = sha256_file(path)
    if actual.lower() != expected_sha256.lower():
        return False, f"SHA-256 mismatch: got {actual}"
    return True, f"SHA-256 verified: {actual}"

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rom", type=Path, help="Path to your own legally obtained ROM")
    parser.add_argument("--sha256", required=True, help="Trusted expected SHA-256 digest")
    args = parser.parse_args()
    try:
        ok, message = verify(args.rom, args.sha256)
    except OSError as exc:
        print(f"ERROR: Cannot read ROM: {exc}", file=sys.stderr)
        raise SystemExit(1)
    print(message, file=sys.stdout if ok else sys.stderr)
    raise SystemExit(0 if ok else 1)

if __name__ == "__main__":
    main()
