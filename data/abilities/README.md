# Catálogo de habilidades

El archivo `abilities.json` contiene las habilidades que se podrán asignar a las especies. Cada habilidad usa un identificador interno estable, un nombre español, una descripción española y una clave de efecto.

Reglas:
- `ability_id` y `effect_key` usan minúsculas, números y guion bajo.
- `name_es` y `description_es` no pueden estar vacíos.
- `generation`, si se incluye, debe ser un entero entre 1 y 9.
- Los identificadores no pueden repetirse.
- Una clave de efecto solo declara qué comportamiento deberá implementar el motor; no crea ese comportamiento por sí sola.
- El catálogo empieza vacío para evitar introducir traducciones o datos oficiales sin revisar su procedencia.

Validar con `python tools/validate_abilities_data.py`.
