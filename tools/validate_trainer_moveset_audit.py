#!/usr/bin/env python3
"""Validate the pinned-upstream trainer move metadata audit."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "data/trainers/trainer-moveset-strategy-audit.json"

def validate():
    data = json.loads(REPORT.read_text(encoding="utf-8"))
    assert data["status"] == "metadata_audit_only_not_battle_simulation"
    assert data["upstream"]["commit"] == "2821e2c716f1052d1b58e3e8180cd43a30b8b103"
    summary = data["summary"]
    assert summary["members"] == 1335
    assert summary["move_slots"] == 4999
    assert summary["physical_slots"] + summary["special_slots"] + summary["status_slots"] == summary["move_slots"]
    assert summary["unknown_moves"] == []
    assert summary["low_accuracy_move_slots"] == summary["low_accuracy_slots"]
    for key in ("attack_ev_without_physical_move", "sp_attack_ev_without_special_move",
                "physical_moves_without_attack_ev", "special_moves_without_sp_attack_ev"):
        assert summary[key + "_count"] >= len(summary[key + "_sample"])
    assert len(summary["low_accuracy_move_samples"]) <= summary["low_accuracy_move_slots"]
    return summary

if __name__ == "__main__":
    s = validate()
    print("Trainer move metadata audit: OK")
    print(f'{s["members"]} members; {s["move_slots"]} slots; '
          f'{s["physical_slots"]} physical, {s["special_slots"]} special, '
          f'{s["status_slots"]} status; {s["low_accuracy_move_slots"]} low-accuracy slots.')
