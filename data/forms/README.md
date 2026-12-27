# Form registry

This registry describes alternate presentations of a species without treating every form as a new species. It is project-owned metadata; battle behavior and sprites must be implemented separately in the game engine.

## Record fields

- `form_key`: unique stable identifier for the form.
- `species_key`: identifier of the species record this form belongs to.
- `form_kind`: `regional`, `seasonal`, `gender`, `cosmetic`, or `special`.
- `region_key`: required for regional forms; otherwise `null`.
- `name_es`: Spanish display name for this form.

The initial registry is intentionally empty. A non-empty registry will be checked against the species catalog in a later cross-catalog validation step.

Run `python tools/validate_forms_data.py` to validate its structure.