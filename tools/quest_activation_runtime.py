"""Reference state machine for quest activation; not connected to the GBA engine."""
from __future__ import annotations
from copy import deepcopy

def new_state():
    return {
        "completed_main": [], "active_main": [], "available_side": [],
        "active_side": [], "completed_side": [], "objective_progress": {},
        "seen_events": [], "claimed_rewards": []
    }

def _completed(state):
    return set(state.get("completed_main", []))

def refresh(journal, state, region_access=None, events=None):
    """Recompute unlocks. Main objectives auto-activate; side quests wait for acceptance."""
    state = deepcopy(state)
    region_access = set(region_access or [])
    seen = set(state.get("seen_events", [])) | set(events or [])
    state["seen_events"] = sorted(seen)
    completed = _completed(state)
    active_main = set(state.get("active_main", []))
    available_side = set(state.get("available_side", []))
    active_side = set(state.get("active_side", []))
    completed_side = set(state.get("completed_side", []))

    for obj in journal.get("main_story_objectives", []):
        oid, gate = obj["id"], obj["activation"]
        if oid in completed or oid in active_main:
            continue
        prereqs = set(obj.get("prerequisites", []))
        region_ok = not region_access or obj.get("region") in region_access
        event_ok = gate.get("unlock_event") in seen
        if prereqs.issubset(completed) and region_ok and event_ok:
            active_main.add(oid)

    for quest in journal.get("side_quests", []):
        qid, gate = quest["id"], quest["activation"]
        if qid in completed_side or qid in active_side:
            continue
        prereqs = set(quest.get("prerequisites", []))
        region_ok = not region_access or quest.get("region") in region_access
        event_ok = gate.get("unlock_event") in seen
        extra_gate = gate.get("additional_gate")
        extra_ok = not extra_gate or extra_gate in completed or extra_gate.removesuffix("_completed") in completed
        if prereqs.issubset(completed) and region_ok and event_ok and extra_ok:
            available_side.add(qid)

    state["active_main"] = sorted(active_main)
    state["available_side"] = sorted(available_side)
    state["active_side"] = sorted(active_side)
    state["completed_side"] = sorted(completed_side)
    return state

def accept_side_quest(journal, state, quest_id, location_key):
    state = deepcopy(state)
    quest = next((q for q in journal.get("side_quests", []) if q["id"] == quest_id), None)
    if not quest or quest_id not in state.get("available_side", []):
        return state, False
    gate = quest["activation"]
    if location_key != gate.get("start_location_key"):
        return state, False
    if quest_id in state.get("completed_side", []) or quest_id in state.get("active_side", []):
        return state, False
    state["available_side"].remove(quest_id)
    state.setdefault("active_side", []).append(quest_id)
    state["active_side"].sort()
    state.setdefault("objective_progress", {})[quest_id] = []
    state.setdefault("seen_events", []).append(gate["activation_event"])
    state["seen_events"] = sorted(set(state["seen_events"]))
    return state, True

def record_objective(journal, state, quest_id, objective_id, event_id):
    """Only exact, not-yet-recorded objective events advance an active side quest."""
    state = deepcopy(state)
    quest = next((q for q in journal.get("side_quests", []) if q["id"] == quest_id), None)
    if not quest or quest_id not in state.get("active_side", []):
        return state, False
    objective = next((o for o in quest.get("objectives", []) if o.get("id") == objective_id), None)
    if not objective or objective.get("completion_event") != event_id:
        return state, False
    progress = state.setdefault("objective_progress", {}).setdefault(quest_id, [])
    if objective_id in progress:
        return state, False
    progress.append(objective_id)
    state.setdefault("seen_events", []).append(event_id)
    state["seen_events"] = sorted(set(state["seen_events"]))
    return state, True

def complete_side_quest(journal, state, quest_id, boss_defeated=True):
    """Completion requires every objective and, for legendary quests, the boss victory."""
    state = deepcopy(state)
    quest = next((q for q in journal.get("side_quests", []) if q["id"] == quest_id), None)
    if not quest or quest_id not in state.get("active_side", []):
        return state, False
    required = {o["id"] for o in quest.get("objectives", [])}
    done = set(state.get("objective_progress", {}).get(quest_id, []))
    if not required.issubset(done):
        return state, False
    gate = quest["activation"]
    if quest.get("category", "").casefold() in {"legendary", "legendaria"} and not boss_defeated:
        return state, False
    state["active_side"].remove(quest_id)
    state.setdefault("completed_side", []).append(quest_id)
    state["completed_side"].sort()
    state.setdefault("seen_events", []).append(gate["completion_event"])
    state["seen_events"] = sorted(set(state["seen_events"]))
    # Reward delivery is keyed by quest ID and can happen only once.
    if quest_id not in state.get("claimed_rewards", []):
        state.setdefault("claimed_rewards", []).append(quest_id)
        state["claimed_rewards"].sort()
    return state, True
