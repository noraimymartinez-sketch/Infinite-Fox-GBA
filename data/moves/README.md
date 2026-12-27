# Catálogo de movimientos

Los movimientos se guardan en `moves.json` usando identificadores estables en minúsculas. Cada registro incluye nombre español, tipo, categoría, potencia, precisión, PP, prioridad, objetivo y una clave de efecto interna.

Reglas:
- `move_id` es único y no depende del nombre traducido.
- `category` admite `physical`, `special` o `status`.
- Potencia es un entero entre 0 y 250; los movimientos sin potencia usan 0.
- Precisión admite un entero entre 0 y 100 o `null` para efectos que no realizan comprobación de precisión.
- PP va de 1 a 64 y prioridad de -7 a 7.
- `effect_key` identifica la implementación futura; declarar una clave no significa que el efecto ya esté programado.
- No se añaden aquí datos oficiales de movimientos hasta verificar su procedencia y compatibilidad.

El catálogo comienza vacío deliberadamente. La validación se ejecuta con `python tools/validate_moves_data.py`.
