#!/usr/bin/env python3
"""Audit the custom SpeciesInfo metadata manifest; never emits engine C data."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "data/project/species-engine-metadata.json"
ALLOCATION = ROOT / "data/project/custom-species-id-allocation.json"
SPECIES = ROOT / "data/pokedex/species.json"
STATS = {"hp", "attack", "defense", "sp_attack", "sp_defense", "speed"}

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def audit():
    manifest, allocation, dex = load(MANIFEST), load(ALLOCATION), load(SPECIES)
    expected = {x["key"]: x for x in allocation["entries"] if x["kind"] == "custom_base_species"}
    source = {x["species_key"]: x for x in dex["species"]}
    rows = manifest["entries"]
    errors, blockers = [], []
    if len(rows) != len(expected):
        errors.append(f"Expected {len(expected)} entries, found {len(rows)}")
    seen_keys, seen_ids = set(), set()
    for row in rows:
        key, sid = row["species_key"], row["species_id"]
        if key in seen_keys: errors.append(f"Duplicate species_key: {key}")
        if sid in seen_ids: errors.append(f"Duplicate species_id: {sid}")
        seen_keys.add(key); seen_ids.add(sid)
        allocation_row = expected.get(key)
        if allocation_row is None:
            errors.append(f"{key}: not a custom_base_species in allocation")
        elif (sid, row["species_symbol"]) != (allocation_row["id"], allocation_row["symbol"]):
            errors.append(f"{key}: ID/symbol differs from allocation")
        original = source.get(key)
        if original is None:
            errors.append(f"{key}: missing from species catalog")
            continue
        for field in ("name_es", "types", "base_stats", "abilities"):
            if row[field] != original[field]:
                errors.append(f"{key}: {field} differs from species catalog")
        if set(row["base_stats"]) != STATS:
            errors.append(f"{key}: base_stats must contain exactly six stats")
        for field in manifest["required_engine_fields"]:
            if field not in row["engine_fields"]:
                errors.append(f"{key}: missing engine field {field}")
            elif row["engine_fields"][field] is None:
                blockers.append(f"{key}: {field}")
        if row["completion_status"] != "ready_for_review":
            blockers.append(f"{key}: completion_status")
    missing = set(expected) - seen_keys
    errors.extend(f"Missing allocation entry: {key}" for key in sorted(missing))
    return errors, blockers

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--require-complete", action="store_true",
                        help="exit nonzero while any engine field remains unresolved")
    args = parser.parse_args()
    errors, blockers = audit()
    if errors:
        print("ERRORS:")
        for item in errors: print(f"- {item}")
    else:
        print("Structural audit: PASS")
    print(f"Unresolved engine fields/status markers: {len(blockers)}")
    for item in blockers: print(f"- {item}")
    if errors or (args.require_complete and blockers):
        raise SystemExit(1)

if __name__ == "__main__":
    main()
