#!/usr/bin/env python3
"""Validate the design contract for the quest journal and optional rewards."""
from __future__ import annotations
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data" / "systems" / "quest-journal.json"
REGIONS = {"kanto", "johto", "hoenn", "sevii_islands", "sinnoh", "unova", "kalos", "alola"}
REWARD_KINDS = {"pokemon", "item", "key_item", "currency", "unlock", "mega_stone"}

def validate(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["Root must be an object"]
    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    if data.get("implementation_status") != "design_only":
        errors.append("Quest journal must remain design_only until engine integration")
    menu = data.get("menu")
    if not isinstance(menu, dict):
        return errors + ["menu must be an object"]
    sections = menu.get("sections")
    section_ids = [s.get("id") for s in sections if isinstance(s, dict)] if isinstance(sections, list) else []
    if not {"main_story", "side_quests", "completed"}.issubset(section_ids):
        errors.append("Menu must include main story, side quests and completed sections")
    if len(section_ids) != len(set(section_ids)):
        errors.append("Menu section IDs must be unique")
    main = data.get("main_story_objectives")
    quests = data.get("side_quests")
    if not isinstance(main, list) or not main:
        return errors + ["main_story_objectives must be a non-empty list"]
    if not isinstance(quests, list) or not quests:
        return errors + ["side_quests must be a non-empty list"]
    all_ids: set[str] = set()
    main_ids: set[str] = set()
    for i, objective in enumerate(main):
        if not isinstance(objective, dict):
            errors.append(f"main_story_objectives[{i}] must be an object")
            continue
        oid = objective.get("id")
        if not isinstance(oid, str) or not oid.strip() or oid in all_ids:
            errors.append(f"main_story_objectives[{i}].id must be unique and non-empty")
        else:
            all_ids.add(oid)
            main_ids.add(oid)
        if objective.get("region") not in REGIONS:
            errors.append(f"{oid}: invalid region")
        if not isinstance(objective.get("title_es"), str) or not objective["title_es"].strip():
            errors.append(f"{oid}: title_es is required")
        if not isinstance(objective.get("prerequisites"), list):
            errors.append(f"{oid}: prerequisites must be a list")
        if not isinstance(objective.get("completion_event"), str) or not objective["completion_event"]:
            errors.append(f"{oid}: completion_event is required")
        activation = objective.get("activation")
        if not isinstance(activation, dict):
            errors.append(f"{oid}: explicit activation contract is required")
        else:
            required = ("policy", "unlock_event", "required_completed_objectives", "activation_event", "activation_type", "start_location_key", "start_interaction", "availability_state", "completion_event", "persistence", "duplicate_policy")
            for key in required:
                if key not in activation or activation.get(key) is None or activation.get(key) == "":
                    errors.append(f"{oid}: activation.{key} is required")
            if not isinstance(activation.get("required_completed_objectives"), list):
                errors.append(f"{oid}: activation.required_completed_objectives must be a list")
            if activation.get("required_completed_objectives") != (objective.get("prerequisites") or []):
                errors.append(f"{oid}: activation prerequisites must exactly match objective prerequisites")
            if activation.get("completion_event") != objective.get("completion_event"):
                errors.append(f"{oid}: activation completion event must match completion_event")
    for i, quest in enumerate(quests):
        if not isinstance(quest, dict):
            errors.append(f"side_quests[{i}] must be an object")
            continue
        qid = quest.get("id")
        if not isinstance(qid, str) or not qid.strip() or qid in all_ids:
            errors.append(f"side_quests[{i}].id must be unique and non-empty")
        else:
            all_ids.add(qid)
        if quest.get("region") not in REGIONS:
            errors.append(f"{qid}: invalid region")
        prerequisites = quest.get("prerequisites")
        if not isinstance(prerequisites, list) or not set(prerequisites).issubset(main_ids):
            errors.append(f"{qid}: prerequisites must reference main story objectives")
        objectives = quest.get("objectives")
        if not isinstance(objectives, list) or not objectives:
            errors.append(f"{qid}: at least one objective is required")
        else:
            obj_ids = [x.get("id") for x in objectives if isinstance(x, dict)]
            if len(obj_ids) != len(set(obj_ids)) or len(obj_ids) != len(objectives):
                errors.append(f"{qid}: objective IDs must be unique")
            event_ids = [x.get("completion_event") for x in objectives if isinstance(x, dict)]
            if len(event_ids) != len(objectives) or any(not isinstance(x, str) or not x for x in event_ids):
                errors.append(f"{qid}: every objective needs a completion_event")
            elif len(event_ids) != len(set(event_ids)):
                errors.append(f"{qid}: objective completion events must be unique")
        rewards = quest.get("rewards")
        if not isinstance(rewards, list) or not rewards:
            errors.append(f"{qid}: at least one reward is required")
        else:
            for reward in rewards:
                if not isinstance(reward, dict) or reward.get("kind") not in REWARD_KINDS:
                    errors.append(f"{qid}: invalid reward")
                    continue
                if reward.get("kind") == "mega_stone":
                    if not reward.get("form_id") or not reward.get("item_id"):
                        errors.append(f"{qid}: mega stone rewards need form_id and item_id")
                    if reward.get("exclusive_to_side_quest") is not True:
                        errors.append(f"{qid}: optional mega stone rewards must be side-quest exclusive")
                if reward.get("kind") == "pokemon":
                    if not reward.get("project_species_id") or not reward.get("form_id"):
                        errors.append(f"{qid}: Pokémon rewards need project_species_id and form_id")
                    if reward.get("exclusive_to_side_quest") is not True:
                        errors.append(f"{qid}: special Pokémon rewards must be side-quest exclusive")
        activation = quest.get("activation")
        if not isinstance(activation, dict):
            errors.append(f"{qid}: explicit activation contract is required")
        else:
            required = ("policy", "unlock_event", "required_completed_objectives", "activation_event", "activation_type", "start_location_key", "start_interaction", "availability_state", "objectives_start_policy", "completion_event", "persistence", "duplicate_policy")
            for key in required:
                if key not in activation or activation.get(key) is None or activation.get(key) == "":
                    errors.append(f"{qid}: activation.{key} is required")
            if not isinstance(activation.get("required_completed_objectives"), list):
                errors.append(f"{qid}: activation.required_completed_objectives must be a list")
            if activation.get("required_completed_objectives") != prerequisites:
                errors.append(f"{qid}: activation prerequisites must exactly match quest prerequisites")
            if activation.get("start_location_key") != quest.get("location_key"):
                errors.append(f"{qid}: activation start location must match location_key")
            if activation.get("completion_event") != f"complete_{qid}":
                errors.append(f"{qid}: activation completion event must be stable and quest-specific")
            if quest.get("category") == "legendary":
                for key in ("additional_gate", "boss_start_event", "boss_form_activation", "boss_form_duration", "capture_policy"):
                    if not activation.get(key):
                        errors.append(f"{qid}: legendary activation.{key} is required")
        if quest.get("repeatable") is not False:
            errors.append(f"{qid}: unique Pokémon rewards require non-repeatable quests")
    rules = data.get("reward_rules", {})
    if rules.get("side_quest_only_species_must_not_be_required_by_main_story") is not True:
        errors.append("Side-quest Pokémon must not be required by the main story")
    if rules.get("legendary_rewards_are_optional") is not True:
        errors.append("Legendary rewards must be optional")
    return errors

def main() -> None:
    try:
        data = json.loads(FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
    errors = validate(data)
    if errors:
        print("\n".join(f"ERROR: {e}" for e in errors), file=sys.stderr)
        raise SystemExit(1)
    print(f"Quest journal design: OK ({len(data['main_story_objectives'])} story objectives, {len(data['side_quests'])} optional quests; not engine-integrated)")

if __name__ == "__main__":
    main()
