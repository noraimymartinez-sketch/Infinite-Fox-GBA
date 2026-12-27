# Auditoría de integración del motor

## Resultado de la revisión del repositorio

La rama principal de Infinite-Fox-GBA contiene carpetas `data/`, `docs/`, `tests/`, `tools/` y `.github/`, pero no contiene un árbol de código fuente del motor (`src/`) ni una copia de pokeemerald-expansion. El README documenta una revisión upstream prevista, pero una referencia fijada no equivale a tener el código fuente incorporado ni compilado.

## Decisión técnica

No se han creado parches C especulativos ni se han inventado nombres de funciones, estructuras o constantes de objetos. Para integrar Mega Evolución de forma real se necesita revisar en la revisión fijada:
- el registro de especies y formas;
- el catálogo de objetos y los objetos equipables;
- la comprobación de objetos/compatibilidad durante el turno;
- el flujo de selección de acciones y el cambio de forma;
- la carga de estadísticas, habilidad, tipos y sprites;
- los datos de entrenadores y la persistencia de banderas/objetos.

## Próximo punto de integración

El catálogo `data/systems/mega-stone-catalog.json` establece una relación verificable entre las 30 megaformas originales de la oleada 3 y sus piedras. Los IDs son claves de diseño y no constantes ITEM_ del motor. El validador impide que se confundan con IDs ya implementados.

## Criterio para declarar integración

Una función solo podrá marcarse como integrada cuando existan cambios en el código fuente upstream, compilación reproducible, pruebas de combate/guardado y una ROM de desarrollo resultante. Los validadores actuales comprueban datos de diseño; no demuestran funcionamiento dentro del juego.

## Puntos de extensión identificados en pokeemerald-expansion

Se inspeccionó el árbol público de la rama `master` del upstream como mapa de referencia (no como prueba de que ese código esté incorporado en este repositorio). Los puntos de extensión que deben revisarse al preparar la integración son:

- `src/battle_gimmick.c` y `include/battle_gimmick.h`: gestión general de fenómenos de combate y el identificador `GIMMICK_MEGA`.
- `src/data/gimmicks.h`: tabla `gGimmicksInfo`, donde la entrada Mega enlaza `CanMegaEvolve` y `ActivateMegaEvolution`.
- `include/constants/items.h` y `src/data/items.h`: constantes y datos de objetos; el upstream ya posee entradas de Megapiedras y el efecto `HOLD_EFFECT_MEGA_STONE`.
- `include/constants/species.h` y `src/data/pokemon/species_info.h`: identificadores y datos de especies/formas.
- `src/data/pokemon/form_change_tables.h`: asociaciones de cambio de forma de combate con especie destino y objeto requerido.
- `test/battle/form_change/mega_evolution.c`: pruebas existentes de activación y resultados de Mega Evolución.

Esto proporciona una ruta concreta de integración, pero no se ha añadido código C. La referencia upstream `master` consultada apunta al SHA fijado `2821e2c716f1052d1b58e3e8180cd43a30b8b103`; los archivos principales y sus símbolos se comprobaron en esa referencia. Se añadió `tools/audit_upstream_source.py` y el workflow `.github/workflows/upstream-source-audit.yml` para repetir la comprobación sobre un checkout limpio de ese SHA. Cada una de las 30 propuestas originales todavía necesitaría una entrada de especie/formulario, datos completos, piedra registrada, sprites/paletas/animaciones y pruebas de combate propias. El nuevo workflow audita la estructura fuente, pero no compila el juego ni integra estas formas.
