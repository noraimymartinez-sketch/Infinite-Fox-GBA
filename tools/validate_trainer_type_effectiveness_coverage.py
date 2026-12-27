#!/usr/bin/env python3
"""Validate static trainer type-chart coverage audit and its stated limits."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/trainers/trainer-type-effectiveness-coverage-audit.json"

def validate():
    data = json.loads(PATH.read_text(encoding="utf-8"))
    assert data["audit_id"] == "trainer-type-effectiveness-coverage"
    assert data["status"] == "static_type_chart_coverage_review_not_battle_simulation"
    source = data["source"]
    assert source["repository"] == "rh-hideout/pokeemerald-expansion"
    assert source["ref"] == "master"
    assert source["commit_pinned"] is False
    assert source["battle_config"]["b_updated_type_matchups"] == "GEN_LATEST"
    for key in ("types_info", "moves_info", "battle_config"):
        assert len(source[key]["blob_sha"]) == 40

    summary = data["summary"]
    assert summary["team_variants"] == 288
    assert summary["member_occurrences"] == 1335
    assert summary["member_occurrences_with_damaging_stab"] == 1309
    assert summary["member_occurrences_without_damaging_stab"] == 26
    assert summary["team_variants_with_at_least_one_member_without_stab"] == 26
    assert summary["unique_damaging_moves_used"] == 95
    assert summary["missing_species"] == []
    assert summary["missing_moves"] == []
    assert summary["defensive_types"] == 18
    assert summary["dual_type_matchups_per_team"] == 153
    assert len(summary["missing_stab_member_occurrences"]) == 26

    variants = data["team_variants"]
    assert len(variants) == 288
    assert sum(len(v["members"]) for v in variants) == 1335
    for variant in variants:
        assert len(variant["mono_best_multipliers"]) == 18
        assert len(variant["mono_super_effective_types"]) + len(variant["mono_uncovered_types"]) == 18
        assert variant["dual_matchup_count"] == 153
        assert len(variant["members_without_damaging_stab"]) == sum(
            not member["has_damaging_stab"] for member in variant["members"]
        )
        assert all(0 <= item["best_multiplier"] <= 4 for item in variant["mono_best_multipliers"])

    difficulty = summary["difficulty"]
    assert set(difficulty) == {"normal", "dificil", "experto"}
    assert all(difficulty[x]["variants"] == 96 for x in difficulty)
    assert sum(difficulty[x]["members"] for x in difficulty) == 1335
    assert "Static move type/category/power metadata only; no battle simulation." in data["methodology"]["limitations"]
    return summary

if __name__ == "__main__":
    result = validate()
    print("Trainer type effectiveness coverage audit: OK")
    print(f'{result["team_variants"]} teams / {result["member_occurrences"]} members; '
          f'{result["member_occurrences_without_damaging_stab"]} member occurrences flagged for STAB review.')
