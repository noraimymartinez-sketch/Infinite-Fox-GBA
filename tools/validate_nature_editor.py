#!/usr/bin/env python3
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/project/nature-editor-policy.json"
EXPECTED = set("""hardy lonely brave adamant naughty bold docile relaxed impish lax timid hasty serious jolly naive modest mild quiet bashful rash calm gentle sassy careful quirky""".split())

def validate(data):
    errors = []
    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    if data.get("implementation_status") != "design_only_engine_integration_pending":
        errors.append("nature editor must remain design-only until engine integration")
    access = data.get("access", {})
    if access.get("entry_point") != "pokemon_party_menu" or access.get("menu_label_es") != "Cambiar naturaleza":
        errors.append("editor must be exposed from the Pokémon party menu")
    cost = data.get("cost", {})
    if cost.get("consumes_item") is not False or cost.get("requires_mint") is not False or cost.get("consumes_money") is not False:
        errors.append("nature changes must be free and must not require mints")
    if cost.get("daily_limit") is not None:
        errors.append("nature changes must not have a daily limit")
    behavior = data.get("behavior", {})
    entries = behavior.get("selectable_natures", [])
    keys = {entry[0] for entry in entries if isinstance(entry, list) and len(entry) == 4}
    if keys != EXPECTED or len(entries) != 25:
        errors.append("editor must offer each of the 25 standard natures exactly once")
    if behavior.get("raised_stat_multiplier") != 1.1 or behavior.get("lowered_stat_multiplier") != 0.9:
        errors.append("nature modifiers must be +10% and -10%")
    for key in ("hp_is_unchanged", "recompute_stats_immediately", "preserve_personality_value", "persist_after_save_load"):
        if behavior.get(key) is not True:
            errors.append(f"behavior.{key} must be true")
    return errors

def main():
    try:
        data = json.loads(PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Nature editor policy: {exc}", file=sys.stderr)
        return 1
    errors = validate(data)
    if errors:
        print("\\n".join(errors), file=sys.stderr)
        return 1
    print("Free Pokémon party-menu nature editor contract: OK (design only)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
