#!/usr/bin/env python3
"""Validate trainer moveset category and follow-up review snapshots."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATEGORY = ROOT / "data/trainers/trainer-moveset-strategy-audit.json"
FOLLOWUP = ROOT / "data/trainers/trainer-moveset-followup-audit.json"

def validate():
    data = json.loads(CATEGORY.read_text(encoding="utf-8"))
    assert data["status"] == "metadata_audit_only_not_battle_simulation"
    summary = data["summary"]
    assert summary["members"] == 1335
    assert summary["move_slots"] == 4999
    assert summary["physical_slots"] + summary["special_slots"] + summary["status_slots"] == summary["move_slots"]
    assert summary["unknown_moves"] == []
    assert summary["attack_ev_without_physical_move_count"] == 0
    assert summary["sp_attack_ev_without_special_move_count"] == 0
    assert summary["offensive_ev_category_corrections"]["total"] == 255
    return summary

def validate_followup():
    data = json.loads(FOLLOWUP.read_text(encoding="utf-8"))
    s = data["summary"]
    assert data["status"] == "partial_static_metadata_review_not_battle_simulation"
    assert s["members"] == 1335 and s["move_slots"] == 4999
    assert s["low_accuracy_slots"] == 274
    assert s["low_accuracy_by_class"]["weather_context"] + s["low_accuracy_by_class"]["high_power_tradeoff"] + s["low_accuracy_by_class"]["status_control"] + s["low_accuracy_by_class"]["other"] == 274
    assert s["stab_checked_members"] == 289 and s["stab_missing_members"] == 0
    assert s["stab_species_checked"] == 25 and s["stab_species_unknown"] == 69
    assert s["team_variants"] == 288
    assert len(data["low_accuracy_review"]) == 274
    assert len(data["team_type_coverage"]) == 288
    return s

if __name__ == "__main__":
    a = validate()
    b = validate_followup()
    print("Trainer moveset audits: OK")
    print(f'{a["members"]} members / {a["move_slots"]} move slots; offensive EV-category mismatches: 0.')
    print(f'{b["low_accuracy_slots"]} low-accuracy slots reviewed; {b["stab_species_checked"]} project species checked for STAB.')
