# Exportación preliminar de gráficos al formato fuente del motor

## Qué hace esta etapa

`tools/export_engine_sprite_sources.py` transforma los 80 conceptos del paquete visual en una estructura de carpetas de revisión que se aproxima a la organización documentada por pokeemerald-expansion:

- `front.png` y `back.png` indexados a 64×64.
- `normal.pal` con 15 tripletas RGB visibles; el índice 0 transparente no se escribe en el archivo de paleta.
- Un índice JSON que conserva la clave de cada forma y enumera lo que todavía falta.

El tutorial de incorporación de especies del upstream describe carpetas individuales bajo `graphics/pokemon/`, archivos `front.png`/ `back.png`, paletas `normal.pal`/ `shiny.pal`, icono y huella; también explica que los recursos deben registrarse en tablas C y que el frente puede usar `anim_front.png` cuando dispone de dos fotogramas. Véase la guía del proyecto upstream: https://github.com/rh-hideout/pokeemerald-expansion/blob/master/docs/tutorials/how_to_new_pokemon.md.

## Limitaciones deliberadas

Este exportador NO crea arte final ni integra Pokémon nuevos. Los conceptos actuales solo tienen una vista frontal y una trasera; no hay segundo fotograma frontal revisado, paleta shiny aprobada, icono ni huella. Tampoco asigna IDs de especie, entradas de `SpeciesInfo`, tablas de animación o cambios C.

La sintaxis de `normal.pal` y la conversión final deben verificarse ejecutando las herramientas reales del commit upstream fijado `2821e2c716f1052d1b58e3e8180cd43a30b8b103`. La exportación y sus validaciones estructurales no sustituyen esa prueba.

## Ejecutar

```sh
python tools/generate_concept_sprites.py --output build/concept-sprites
python tools/export_engine_sprite_sources.py --source build/concept-sprites --output build/engine-source-drafts
```

El workflow de GitHub Actions publica el paquete como `infinite-regions-engine-source-drafts` para revisión.
