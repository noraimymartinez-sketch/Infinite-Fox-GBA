"""Reference state machine for quest activation; not connected to the GBA engine."""
from __future__ import annotations

def is_available(quest: dict, completed_main: set[str]) -> bool:
    activation = quest.get("activation", {})
    required = set(quest.get("prerequisites", []))
    if not required.issubset(completed_main):
        return False
    if quest.get("category") == "legendary" and "main_postgame_legendary_atlas" not in completed_main:
        return False
    return bool(activation.get("activation_event"))

def accept_quest(quest: dict, state: dict, event_id: str) -> bool:
    qid = quest["id"]
    if qid in state.setdefault("completed_quests", set()):
        return False
    if not is_available(quest, set(state.get("completed_main", set()))):
        return False
    if event_id != quest.get("activation", {}).get("activation_event"):
        return False
    accepted = state.setdefault("accepted_quests", set())
    if qid in accepted:
        return False
    accepted.add(qid)
    state.setdefault("objective_events", {}).setdefault(qid, set())
    return True

def record_objective_event(quest: dict, state: dict, event_id: str) -> bool:
    qid = quest["id"]
    if qid not in state.get("accepted_quests", set()) or qid in state.get("completed_quests", set()):
        return False
    expected = {o.get("completion_event") for o in quest.get("objectives", [])}
    if event_id not in expected:
        return False
    events = state.setdefault("objective_events", {}).setdefault(qid, set())
    if event_id in events:
        return False
    events.add(event_id)
    return True

def complete_quest(quest: dict, state: dict) -> bool:
    qid = quest["id"]
    if qid not in state.get("accepted_quests", set()) or qid in state.get("completed_quests", set()):
        return False
    expected = {o.get("completion_event") for o in quest.get("objectives", [])}
    if not expected or not expected.issubset(state.get("objective_events", {}).get(qid, set())):
        return False
    state.setdefault("completed_quests", set()).add(qid)
    state.setdefault("granted_rewards", set())
    for index, reward in enumerate(quest.get("rewards", [])):
        state["granted_rewards"].add(f"{qid}:{index}")
    return True
