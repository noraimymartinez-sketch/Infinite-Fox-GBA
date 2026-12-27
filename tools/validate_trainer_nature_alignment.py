#!/usr/bin/env python3
"""Validate that competitive trainer natures support their allocated EV spreads."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEAMS = ROOT / "data/trainers/trainer-team-presets.json"
NATURES = {
    "adamant": ("attack", "sp_attack"), "bold": ("defense", "attack"),
    "brave": ("attack", "speed"), "calm": ("sp_defense", "attack"),
    "careful": ("sp_defense", "sp_attack"), "gentle": ("sp_defense", "defense"),
    "hasty": ("speed", "defense"), "impish": ("defense", "sp_attack"),
    "jolly": ("speed", "sp_attack"), "lax": ("defense", "sp_defense"),
    "lonely": ("attack", "defense"), "mild": ("sp_attack", "defense"),
    "modest": ("sp_attack", "attack"), "naive": ("speed", "sp_defense"),
    "naughty": ("attack", "sp_defense"), "quiet": ("sp_attack", "speed"),
    "rash": ("sp_attack", "sp_defense"), "relaxed": ("defense", "speed"),
    "sassy": ("sp_defense", "speed"), "timid": ("speed", "attack"),
}

def main():
    data = json.loads(TEAMS.read_text(encoding="utf-8"))
    errors = []
    checked = 0
    for archetype in data["trainer_teams"]:
        for difficulty, variant in archetype["difficulty_variants"].items():
            for member in variant["members"]:
                ev = member.get("ev_spread", {})
                if not any(ev.values()):
                    continue
                checked += 1
                nature = member.get("nature")
                if nature not in NATURES:
                    errors.append(f"{archetype['archetype_id']}/{difficulty}/{member['species_key']}: unknown or neutral nature {nature}")
                    continue
                boosted, lowered = NATURES[nature]
                if ev.get(boosted, 0) == 0 or ev.get(lowered, 0) > 0:
                    errors.append(f"{archetype['archetype_id']}/{difficulty}/{member['species_key']}: {nature} does not align with EVs (boost={boosted}, lower={lowered})")
    print(f"Nature/EV alignment: checked {checked} EV-trained trainer members.")
    if errors:
        print("\\n".join(errors))
        raise SystemExit(1)
    print("All EV-trained members have a nature that boosts an invested stat and lowers an uninvested stat.")

if __name__ == "__main__":
    main()
