# Pokédex data

This directory contains project-owned, structured species records for Pokémon Infinite Regions.

## Data rules

- Each form is a separate record with a unique `species_key`.
- `dex_id` is the project's numeric identifier; it must be unique within this dataset.
- `name_es` is the Spanish display name.
- Types use stable lowercase identifiers, not translated display strings.
- Base stats are six integers from 1 to 255.
- Abilities are identifiers; localized descriptions and battle implementation belong in later data tables/code.
- Regional forms should use `form_key` and set `is_regional_form` to true.
- Do not add unverified or invented official species data. Keep original fan-made species clearly identified as project-created content.

## Validation

Run:

```sh
python tools/validate_species_data.py
```

The initial `species.json` is intentionally empty. It is a validated data scaffold, not a completed Pokédex.
