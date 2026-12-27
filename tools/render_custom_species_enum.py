#!/usr/bin/env python3
"""Render a review-only C enum fragment from the custom species ID proposal."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALLOCATION = ROOT / "data/project/custom-species-id-allocation.json"
OUTPUT = ROOT / "data/project/species-custom-enum.proposal.inc"


def render(allocation: dict) -> str:
    entries = allocation["entries"]
    upstream = allocation["upstream"]
    expected_first = upstream["last_upstream_species_id"] + 1
    ids = [entry["id"] for entry in entries]
    symbols = [entry["symbol"] for entry in entries]
    if ids != list(range(expected_first, expected_first + len(entries))):
        raise ValueError("custom species IDs must be contiguous immediately after upstream")
    if len(symbols) != len(set(symbols)):
        raise ValueError("duplicate custom species symbols")
    for entry in entries:
        if not entry["symbol"].startswith("SPECIES_"):
            raise ValueError(f"invalid C species symbol: {entry['symbol']}")
        if entry["kind"] != "custom_base_species" and not entry.get("base_species_symbol"):
            raise ValueError(f"form without base species symbol: {entry['key']}")
    custom_end = expected_first + len(entries)
    lines = [
        "/* GENERATED PROPOSAL ONLY: not included by the engine build. */",
        f"/* Upstream: {upstream['repository']} @ {upstream['commit']} */",
        "/* Insert entries before SPECIES_CUSTOM_END only after reviewing C data records. */",
    ]
    for entry in entries:
        lines.append(
            f"    {entry['symbol']} = {entry['id']}, "
            f"/* {entry['kind']}: {entry['key']} */"
        )
    lines.append(f"    SPECIES_CUSTOM_END = {custom_end},")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    allocation = json.loads(ALLOCATION.read_text(encoding="utf-8"))
    content = render(allocation)
    if args.write:
        args.output.write_text(content, encoding="utf-8")
    if args.check:
        if not args.output.exists() or args.output.read_text(encoding="utf-8") != content:
            raise SystemExit("C enum proposal is stale; regenerate with --write.")
    if not args.write and not args.check:
        print(content, end="")
    else:
        print(f"Rendered {len(allocation['entries'])} proposed IDs; not engine-integrated.")


if __name__ == "__main__":
    main()
