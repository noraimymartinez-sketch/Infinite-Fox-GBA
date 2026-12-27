# Estado de implementación

Este archivo diferencia lo que está realmente guardado en el repositorio de lo que todavía no existe dentro del videojuego.

| Área | Estado actual | Evidencia / siguiente puerta |
|---|---|---|
| Configuración del proyecto | Implementada como datos | `data/project/project-config.json` |
| Reglas EV | Prototipo Python independiente | `tools/ev_rules.py`; falta integrar con datos de Pokémon, guardado y combate |
| Auditoría IV/EV del motor | Puntos de creación y estructura de datos inspeccionados en el upstream fijado | `docs/ENGINE-IV-EV-INTEGRATION-AUDIT.md`; se identificaron rutas adicionales que sobrescriben IV después de la creación; no hay parche de motor aplicado |
| IV perfectos | Especificación | Falta implementar inicialización en todos los generadores |
| Catálogos Pokémon/movimientos/habilidades/formas | Esquemas y catálogos vacíos | Poblar y validar con fuentes y permisos adecuados |
| Regiones Kanto/Johto/Hoenn | Configuración y validador | Falta integrar progresión al motor |
| Progresión regional | Rutas de diseño para los ocho gimnasios de Kanto, Johto y Hoenn; validadores automáticos y pruebas de progresión añadidos | `data/regions/*-route-plan.json`, `tools/validate_*_route_plan.py`; los workflows comprueban los tres planes. Falta integrar mapas, conexiones, eventos, equipos y pruebas dentro del juego |
| Mapas Kanto upstream | Auditor estático y prototipo de modo híbrido añadidos | `tools/audit_hybrid_map_assets.py` revisa mapas/layouts/conexiones/warps; `tools/prepare_hybrid_mapjson.py` parchea el generador solo en el checkout externo; compilación experimental pendiente |
| Motor upstream | Compilación limpia del upstream fijado confirmada por GitHub Actions | `pokeemerald.gba` generado y verificado; SHA-256 `583d23dd3a6d11f49e4d0506eefc61115c411e271c89fd74041a46c3cb507496`; es el motor original sin cambios de Infinite Regions |
| Traducción española | Objetivo definido | Falta traducir y probar textos del juego |
| Parche BPS | No creado | Requiere una ROM construida y una base compatible verificada |

## Criterio para declarar una función implementada

Una función solo se marcará como implementada cuando exista código dentro del motor, compile en el objetivo seleccionado y tenga pruebas funcionales o evidencia reproducible. Los esquemas, documentos y prototipos no cuentan como integración en la ROM.


## Última corrección de compilación híbrida (2026-12-27)

La compilación experimental anterior llegó al enlazador y falló por símbolos `*_MapScripts` no definidos en mapas FRLG. El motivo localizado fue que `data/event_scripts.s` mantiene el bloque de scripts FRLG detrás de `.if IS_FRLG`, que no se activa al compilar el ejecutable Emerald híbrido.

Se añadieron `tools/prepare_hybrid_script_includes.py` y `tests/test_hybrid_script_includes.py`. El parche externo y guardado define `HYBRID=1` en `ASFLAGS` para `MAP_VERSION=hybrid` y activa la lista de scripts FRLG. El workflow experimental ahora aplica esta corrección antes del enlace.

Validación del repositorio: 91 pruebas automatizadas superadas en ejecución `52052164470`. La nueva compilación híbrida `52052171214` está en curso; todavía no se ha confirmado su resultado. La corrección puede revelar incompatibilidades posteriores y no equivale a una ROM jugable.

## Corrección de referencias entre catálogos (2026-12-27)

La prueba de referencias detectó que el validador buscaba `ability_key`, mientras que el catálogo de habilidades define `ability_id`. Se corrigieron `tools/validate_catalog_links.py` y el fixture de `tests/test_catalog_links.py`. La ejecución posterior `52052560564` terminó correctamente con todas las pruebas automatizadas superadas.

La compilación híbrida `52052171214` ya completó la instalación, clonación del upstream fijado, pruebas, auditoría y aplicación de los tres parches experimentales. En la última consulta seguía ejecutando `make -C upstream MAP_VERSION=hybrid -j2`; no se había alcanzado la verificación del archivo ROM. Esta compilación experimental no acredita jugabilidad ni genera un parche BPS.

## Herramienta de generación BPS preparada (2026-12-27)

Se añadió `tools/create_bps_patch.py`, un generador BPS1 determinista con acciones SourceRead/TargetRead y CRC32 de origen, destino y parche. Se añadieron pruebas de ida y vuelta con un decodificador de prueba y comprobaciones de codificación variable; las comprobaciones sintéticas locales pasaron. El workflow de validación ahora comprueba también la CLI del generador. Esto prepara el último paso de empaquetado, pero no crea todavía el parche del juego: faltan la ROM objetivo modificada, la base compatible verificada y la prueba de aplicación byte por byte. Ver `docs/BPS-PATCH-GENERATION.md`.

La ejecución de CI `52052714510` terminó correctamente: validadores, CLI del generador BPS y **96 pruebas automatizadas** finalizaron sin errores. Esto incluye cinco pruebas nuevas del generador BPS. La compilación híbrida continúa separada y pendiente de completar.


## Diseño de progresión de Johto y Hoenn (2026-12-27)

Se añadieron planes de ruta separados para Johto y Hoenn, cada uno con entrada postgame condicionada a completar la Liga de Kanto, ocho gimnasios en orden y una Liga regional. Se añadieron validadores y pruebas unitarias para detectar órdenes incorrectos, requisitos de entrada inválidos y accesos prematuros a la Liga. El workflow de datos ejecuta ahora los validadores de Kanto, Johto y Hoenn.

Estos documentos son diseño de progresión, no contenido jugable: todavía no crean mapas, NPC, entrenadores, eventos, scripts, medallas ni viajes dentro de la ROM. La compatibilidad de las regiones y la secuencia de juego requieren integración real en el motor y pruebas en emulador.


## Bloqueador de variables FRLG en compilación híbrida (2026-12-27)

La ejecución experimental 52053047545 terminó fallando en el enlazador. Los scripts y las tablas de mapas FRLG ya se compilan, pero sus eventos hacen referencia a variables de historia que el conjunto de variables Emerald no declara (VAR_MAP_SCENE_VIRIDIAN_CITY_GYM_DOOR, VAR_MAP_SCENE_PEWTER_CITY, VAR_MAP_SCENE_CERULEAN_CITY_RIVAL, entre otras).

La causa es la selección condicional de include/constants/vars.h: Emerald y FRLG cargan conjuntos de variables distintos. No se debe incluir el conjunto FRLG sin auditar colisiones de IDs, capacidad del guardado y semántica de cada escena. El próximo paso es diseñar un espacio híbrido no solapado o reducir el prototipo a una localidad con eventos propios. Ver docs/HYBRID-VARIABLE-ARCHITECTURE.md.

La validación de datos más reciente, ejecución 52053781650, terminó correctamente con 107 pruebas automatizadas. Los validadores específicos de Kanto, Johto y Hoenn se ejecutaron satisfactoriamente. Esto valida documentos y herramientas, no el contenido jugable.


## Contrato de estado regional aislado (2026-12-27)

Se añadió `data/project/kanto-state.schema.json`, un ejemplo versionado `data/project/regional-event-state.example.json` y el validador `tools/validate_regional_event_state.py`. El contrato separa los indicadores lógicos de Kanto, Johto y Hoenn en registros distintos, usa claves nombradas y rechaza campos que pudieran introducir offsets/variables globales ajenas. Se añadieron pruebas unitarias y un paso de CI.

Esto es una estructura de datos y una validación previa: todavía no está conectada al sistema de guardado del motor, no realiza migraciones de partidas y no demuestra persistencia en emulador. No debe utilizarse como formato de guardado final hasta implementar y probar su serialización/migración dentro del motor.
