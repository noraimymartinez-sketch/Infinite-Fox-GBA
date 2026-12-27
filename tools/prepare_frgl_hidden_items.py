#!/usr/bin/env python3
"""Temporarily omit FRLG hidden-item map events in the experimental Emerald build.

This is a compile-isolation step only. It does not migrate hidden-item flags,
and it deliberately edits only the disposable external upstream checkout.
"""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

PINNED_COMMIT = "2821e2c716f1052d1b58e3b8180cd43a30b8b103"


def prepare(root: Path, apply: bool = False) -> dict:
    root = root.resolve()
    head = subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()
    if head != PINNED_COMMIT:
        raise ValueError(f"Expected pinned upstream {PINNED_COMMIT}, got {head}")
    files = sorted((root / "data" / "maps").glob("*_Frlg/map.json"))
    if not files:
        raise ValueError("No FRLG map.json files found")
    changed = []
    removed = 0
    for path in files:
        data = json.loads(path.read_text(encoding="utf-8"))
        events = data.get("bg_events") or []
        kept = [event for event in events if event.get("type") != "hidden_item"]
        count = len(events) - len(kept)
        if count:
            changed.append({"map": data.get("name", path.parent.name), "removed": count})
            removed += count
            if apply:
                data["bg_events"] = kept
                path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if removed == 0:
        raise ValueError("No FRLG hidden-item events found; upstream structure may have changed")
    return {"files_scanned": len(files), "files_changed": len(changed), "hidden_items_omitted": removed, "changes": changed}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    report = prepare(args.root, args.apply)
    print(json.dumps(report, indent=2))
    print("Applied to disposable upstream checkout." if args.apply else "Preview only; pass --apply to write.")


if __name__ == "__main__":
    main()
