# Region catalog

The project starts in Kanto. Johto and Hoenn are planned as postgame regions. This catalog records intended progression only; maps, events, encounters, travel and unlock logic must still be implemented in the game engine.

Each region has a stable `region_key`, Spanish display name, role, progression order and unlock condition. Keys are internal identifiers and should not be translated.

Run `python tools/validate_regions_data.py` to validate the catalog.