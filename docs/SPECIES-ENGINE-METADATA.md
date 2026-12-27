# Fichas de metadatos para SpeciesInfo

Este manifiesto reúne las 31 especies marcadas como `custom_base_species` en la asignación de IDs. Conserva sus nombres, tipos, estadísticas y habilidades del catálogo Pokédex.

## Qué contiene

- ID y símbolo C propuestos.
- Identidad y datos de combate existentes en el catálogo.
- Campos pendientes que necesita la integración de `SpeciesInfo`: captura, experiencia, EV, género, crianza, crecimiento, grupos huevo, color, categoría, dimensiones, cry, escalas, gráficos, animaciones y learnsets.

Los campos desconocidos se guardan como `null` intencionalmente. No se asignan valores por defecto ni recursos gráficos imaginarios.

## Comprobación

```sh
python tools/audit_species_engine_metadata.py
python -m unittest discover -s tests -p 'test_species_engine_metadata.py' -v
```

El modo `--require-complete` debe fallar mientras falte cualquier campo obligatorio. Ese comportamiento evita tratar una ficha parcial como lista para compilar.

## Límite

El manifiesto es una herramienta de preparación y revisión. No es un fragmento C, no se incluye en `gSpeciesInfo` y no habilita especies en el juego. La integración requerirá resolver todos los campos, validar los símbolos contra el commit upstream fijado y generar/probar los recursos binarios.
