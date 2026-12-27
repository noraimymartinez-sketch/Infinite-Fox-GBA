# Estado de implementación

Este archivo diferencia lo que está realmente guardado en el repositorio de lo que todavía no existe dentro del videojuego.

| Área | Estado actual | Evidencia / siguiente puerta |
|---|---|---|
| Configuración del proyecto | Implementada como datos | `data/project/project-config.json` |
| Reglas EV | Prototipo Python independiente | `tools/ev_rules.py`; falta integrar con datos de Pokémon, guardado y combate |
| Auditoría IV/EV del motor | Puntos de creación y estructura de datos inspeccionados en el upstream fijado | `docs/ENGINE-IV-EV-INTEGRATION-AUDIT.md`; se identificaron rutas adicionales que sobrescriben IV después de la creación; no hay parche de motor aplicado |
| IV perfectos | Especificación | Falta implementar inicialización en todos los generadores |
| Catálogos Pokémon/movimientos/habilidades/formas | Catálogos de proyecto ampliados y validados como datos; incluye especies legendarias nuevas, habilidades, movimientos y formas especiales | `data/pokedex/species.json`, `data/abilities/abilities.json`, `data/moves/moves.json`, `data/forms/forms.json`; falta integrar los registros en las tablas C del motor, asignar índices internos y probar encuentros/combates |
| Estado regional y guardado C | Parche de registro y extensión SaveBlock3 añadidos a la serie beta | `0001-region-state-foundation.patch` y `0002-persistent-regional-progression.patch`: ocho regiones, Kanto inicial, máscara de desbloqueos, banderas regionales, firma/versión de guardado y migración inicial de SaveBlock3. Compilación y prueba real de guardar/cargar pendientes. |
| Viajes entre regiones | API C de preparación de viajes añadida | `InfiniteRegions_PrepareTravel` verifica que la región esté desbloqueada, fija la región activa en SaveBlock3 y prepara el warp estándar con el destino proporcionado por el llamador. El guía de Pueblo Paleta y Ciudad Verde llama a `Special_InfiniteRegionsTravel`; el menú actual solo ofrece regresar a Kanto porque las otras regiones aún no tienen destinos. |
| Pueblo Paleta, Ruta 1, Ciudad Verde y laboratorio | Seis parches preparados; compilación pendiente | `0004` registra Pueblo Paleta/Ruta 1 y entrenadores; `0006` añade Ciudad Verde, laboratorio, elección de iniciales y guía de viaje conectada al especial C. Los layouts siguen siendo bloqueos Emerald temporales; faltan arte y geometría Kanto definitivos. |
| Motor Emerald + Infinite Regions | Serie de seis parches preparada; compilación de la serie pendiente | `patches/beta/series` aplica los parches 0001–0006 sobre la revisión fijada. `0005` adapta mapjson; `0006` añade Ciudad Verde, laboratorio, iniciales y viaje por especial C. La compilación y pruebas de emulador deben confirmar estos cambios. |
| MO olvidables y uso de campo | Política y prototipo Python validados como datos/reglas | `data/systems/move-teaching-menu.json`, `data/systems/hm-field-usage.json`, `tools/move_teaching_rules.py`; las MO se olvidan sin Quitamovimientos y sus acciones de campo solo requieren haber obtenido la MO. Falta integrar banderas, menú y scripts en C/mapas. |
| Auditoría de movimientos de entrenadores | Metadatos de 4.999 slots contrastados con `moves_info.h` del upstream fijado; 0 símbolos desconocidos; categorías: 1.935 físicos, 1.688 especiales y 1.376 de estado. Señales para revisión: 161 miembros con EV de Ataque pero sin movimiento físico y 94 con EV de Ataque Especial pero sin movimiento especial; 274 slots con precisión inferior a 85%. | `data/trainers/trainer-moveset-strategy-audit.json`, `tools/validate_trainer_moveset_audit.py`; es auditoría estática, no simulación: no confirma cobertura por tipos, daño, STAB, sinergia completa con habilidades/objetos ni legalidad de learnsets. |
| Auditoría de objetos y habilidades de entrenadores | Auditoría de símbolos upstream | `data/trainers/trainer-equipment-ability-review.json`; 30/30 objetos y 54/59 habilidades candidatas tienen símbolo upstream; 5 habilidades personalizadas requieren handlers. Falta validar compatibilidad por especie/forma y progresión. |
| Traducción española | Objetivo definido | Falta traducir y probar textos del juego |
| Parche BPS | No creado | Requiere que compile la serie beta y que el usuario genere localmente contra su propia ROM compatible con SHA-256 verificado. No se suben ROMs al repositorio. |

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


## Validación de política IV/EV y auditorías automáticas (2026-12-27)

Se añadió `data/project/ev-iv-policy.json` como contrato legible por máquina para las reglas de IV perfectos y EV. Se añadió `tools/validate_ev_iv_policy.py` y seis pruebas en `tests/test_ev_iv_policy.py`. El validador comprueba que la política cubra jugador y oponentes, todas las rutas de creación previstas y todos los puntos de aplicación EV. La política conserva deliberadamente el estado `specification_only`: no afirma que el motor ya aplique estas reglas.

La ejecución de GitHub Actions `52055212927` terminó correctamente con **127 pruebas automatizadas** y todos los pasos de validación de datos, incluyendo el nuevo contrato IV/EV. Una ejecución anterior falló mientras se corregía la comprobación de cobertura de actores; el commit posterior corrigió el defecto y la ejecución más reciente pasó.

La auditoría estática híbrida `52054608803` también terminó correctamente y ejecutó **112 pruebas**. El inventario de mapas no informa archivos de mapa ni layouts ausentes, pero la auditoría de variables sigue encontrando símbolos FRLG que no existen en Emerald y colisiones de posiciones numéricas. Por eso, el resultado correcto es: auditoría ejecutada con éxito, integración híbrida bloqueada. El workflow no compila ni produce una ROM.

Siguiente puerta técnica: diseñar una capa de estado regional verdaderamente aislada en el motor, y probar serialización/guardado/carga antes de importar eventos de mapas FRLG. En paralelo, las reglas IV/EV deben integrarse en las rutas reales del motor y probarse en cada categoría de Pokémon. No se ha generado todavía una ROM modificada ni un parche BPS.

## Primera localidad Kanto: Pueblo Paleta (2026-12-27)

Se añadió `data/regions/kanto-pallet-town-event-plan.json` con una secuencia de eventos propia del proyecto: llegada, encuentro con el profesor, elección del inicial, cierre del combate rival y desbloqueo de la Ruta 1. Los eventos usan claves lógicas de Kanto y prerrequisitos/flags explícitos; no asignan IDs numéricos de variables Emerald/FRLG ni offsets de guardado.

Se añadió `tools/validate_kanto_locality_events.py`, seis pruebas unitarias y un paso dedicado en `project-data-check.yml`. El validador comprueba orden de dependencias, flags disponibles, claves únicas y que el plan permanezca marcado como `design_only`.

Esto es el primer contrato de eventos aislados para una localidad, no una escena jugable. Faltan integración de NPC, diálogos, combate, mapas/warps, serialización real en el guardado y pruebas en emulador. El activo FRLG candidato aún debe adaptarse y revisarse; no se han importado sus scripts.

## Simulación de eventos de Pueblo Paleta (2026-12-27)

Se añadió `tools/simulate_kanto_locality.py` y seis pruebas para simular la secuencia del primer mapa sobre el contrato JSON regional. La simulación comprueba que no se pueda saltar directamente a la elección del inicial, que los eventos se completen en orden, que el progreso Kanto sobreviva a un ciclo JSON de guardado/carga y que Johto/Hoenn permanezcan intactos. El workflow de CI ejecuta esta simulación.

**Límite importante:** es una simulación de datos Python; no usa el motor, no modifica una partida GBA y no demuestra persistencia real en el archivo de guardado de Emerald. Esa integración requiere código C en el checkout upstream, selección de una estructura/espacio de guardado seguro, migración versionada y pruebas en emulador.

## Verificación de la simulación y auditoría del guardado (2026-12-27)

La ejecución CI `52055873339` completó correctamente con 144 pruebas. El log confirma tanto `Kanto Pallet Town event plan: OK` como `Kanto event-state simulation: OK`. La simulación es JSON/Python, no persistencia dentro de una ROM.

Se amplió `docs/KANTO-ISOLATED-EVENT-STATE.md` con la auditoría del sistema SaveBlock3 del upstream fijado: fragmentos de 116 bytes, máximo estructural de 1.624 bytes y aserción de tamaño en compilación. El espacio libre real sigue sin medirse con la configuración final; no se ha cambiado todavía el formato de guardado del motor.

## Contenido original de la primera escena Kanto (2026-12-27)

Se añadió `data/regions/kanto-pallet-town-scene.json` con personajes originales (Profesor Lirio y Nilo), diálogos originales en español, selección de los tres iniciales de Kanto, reglas de diseño para el primer combate rival y requisitos de mapa/NPC/warps. Se añadió `tools/validate_kanto_pallet_town_scene.py`, pruebas unitarias y un paso de CI. El contenido permanece `design_only`; no se han implementado NPC, combate ni mapa en el motor.

## Auditoría automatizada de rutas IV/EV (2026-12-27)

Se añadió `tools/audit_iv_ev_writers.py` para inventariar sitios probables de escritura y creación de IV/EV en `src/` e `include/` del upstream fijado. El workflow de compilación upstream ejecuta el inventario antes de compilar. Tiene pruebas con archivos de ejemplo. La auditoría requiere revisión manual y no demuestra cobertura exhaustiva ni aplica cambios al motor.

## CI de contenido y auditorías más reciente (2026-12-27)

La ejecución `52056140272` terminó correctamente con **151 pruebas automatizadas**. El log confirma la validación del contenido de Pueblo Paleta y la simulación del estado regional. El workflow de auditoría/compilación upstream `52056087133` está pendiente de ejecución en la cola de GitHub Actions; la ejecución anterior `52056071674` corresponde a un commit intermedio que añadió el paso antes de que el script de auditoría estuviera presente, por lo que falló por archivo ausente. No se considera una validación del inventario nuevo.


## Segunda localidad Kanto: Ruta 1 (2026-12-27)

Se añadió `data/regions/kanto-route-1-scene.json` con diálogo original en español, personajes propios, requisitos de entrada desde Pueblo Paleta y conexión de diseño hacia Ciudad Verde. Se documentaron las zonas de hierba y el rango de niveles previsto, pero la lista de especies y el equipo del entrenador permanecen pendientes hasta que exista un catálogo validado.

El validador `tools/validate_kanto_route1_scene.py` y seis pruebas unitarias comprueban identidad, prerrequisito, conexiones, diálogos y que el contenido siga marcado como `design_only`. El workflow de datos incorpora esta comprobación. No se han creado mapas compilables, encuentros, entrenadores ni scripts de combate dentro del motor.


## Encuentros iniciales de Ruta 1 (2026-12-27)

Se añadió `data/regions/kanto-route1-encounters.json` con una tabla de diseño para encuentros de hierba: Pidgey, Rattata, Caterpie, Weedle y Pikachu, niveles 2–5 y pesos relativos que suman 100. Se incorporó `tools/validate_kanto_route1_encounters.py`, cinco pruebas unitarias y su ejecución en `.github/workflows/project-data-check.yml`.

La ejecución `52056587292` terminó correctamente con **162 pruebas automatizadas**. La tabla sigue marcada `design_only`: aún no está conectada al sistema de encuentros del motor, y las especies deben estar presentes en el catálogo definitivo para compilarla. No representa contenido jugable todavía.


## Variedad generacional de encuentros y DexNav (2026-12-27)

Se amplió la tabla de encuentros de Ruta 1 para representar especies de las generaciones 1 a 9, con pesos relativos que suman 100, niveles tempranos y rarezas diferenciadas. Hoothoot se reserva para encuentros nocturnos. Las formas regionales y especies originales del proyecto se incorporarán en rutas adecuadas a sus hábitats, sin forzarlas artificialmente en cada zona.

Se añadió `data/systems/dexnav.json` como contrato de diseño del DexNav: índice de especies por ruta, generación, formas, rareza, vistos/capturados, búsqueda dirigida, rango de búsqueda y captura directa sin combate. La captura directa requiere y consume un objeto, tiene probabilidad limitada y puede fallar; no se garantiza una captura.

Se añadieron `tools/validate_dexnav.py`, seis pruebas y un paso de CI. Todo permanece `design_only`: todavía no existe interfaz DexNav, búsqueda en tiempo real ni captura directa dentro del motor GBA. La integración requiere conectar las tablas reales de encuentros, datos de captura, inventario, interfaz y guardado, además de pruebas en emulador.


## Prototipo de reglas DexNav (2026-12-27)

Se añadió `tools/dexnav_rules.py` como prototipo Python ejecutable e independiente del motor. Construye un índice por ruta a partir de tablas de encuentros, conserva metadatos de formas y horario, incrementa el rango de búsqueda hasta 10 y calcula una probabilidad de captura directa limitada al 85 %. La fórmula de diseño es 30 % base + 5 puntos por rango + hasta 5 puntos por cadena. Cada intento consume un objeto; una captura puede tener éxito, fallar o provocar la huida del objetivo y romper la cadena. Las tiradas aleatorias se inyectan como valores para permitir pruebas deterministas.

Se añadieron diez pruebas de reglas y un paso específico de CI. Este prototipo valida la lógica de datos y probabilidades, pero no está enlazado a menús, inventario, encuentros ni guardado del motor GBA; no se presenta como función ya jugable.


## Diario de misiones y fenómenos de combate (2026-12-26)

Se añadieron los contratos `data/systems/quest-journal.json` y `data/systems/battle_mechanics.json`. El diario propone apartados para objetivos de la historia principal, misiones secundarias y misiones completadas. Incluye cuatro misiones opcionales distribuidas entre Kanto, Johto, Hoenn y el postgame interregional, con recompensas de formas regionales, especies convergentes y un legendario regional original. Las recompensas especiales no son necesarias para avanzar en la historia y cada Pokémon único se entrega una sola vez.

El sistema de combate documenta Megaevolución, movimientos Z, Dynamax, Gigamax y Teracristalización. Propone desbloqueos escalonados por región y limita a un fenómeno principal por combate. El registro contiene cuatro conceptos de megaevolución nueva: dos para especies existentes y dos para especies originales/convergentes.

Se añadieron validadores y pruebas automatizadas para ambos contratos, y el workflow de datos ahora los ejecuta y se activa ante cambios en `data/systems/**`.

**Estado real:** son especificaciones JSON y validaciones Python, no menús ni funciones implementadas en el motor. Los IDs de Pokémon y formas de recompensa son reservas de diseño y aún deben crearse en los catálogos. Las megaevoluciones necesitan datos, piedras, habilidades, sprites y animaciones. Los cinco fenómenos requieren programación de batalla; Dynamax/Gigamax y Teracristalización necesitan además un estudio de memoria y compatibilidad del motor GBA. No se ha generado una ROM jugable ni un parche BPS con estos cambios.


## Ampliación de misiones y registro oficial de megaevoluciones (2026-12-26)

Se amplió `data/systems/quest-journal.json`: la historia principal ahora contempla los arcos de Kanto, el Equipo Rocket, Johto, Hoenn y el cierre interregional. Se añadieron diez misiones secundarias con recompensas que incluyen formas regionales, especies convergentes, legendarios opcionales y megapiedras. El validador admite ahora recompensas `mega_stone` y exige que sean opcionales y exclusivas de la misión.

Se amplió `data/systems/battle_mechanics.json` con el registro de 26 megaevoluciones nuevas del juego base de Pokémon Legends: Z-A y 21 entradas de Mega Dimension, diferenciando variantes X/Y/Z y formas alternativas. Se separó Mega Venusaur como megaevolución oficial que regresa y se conservaron tres propuestas originales del proyecto (Noctowl, Mossling y Horizon Wyrm). Se añadieron pruebas para la cobertura del registro oficial y los identificadores de formas Z.

**Estado real:** son datos de diseño, no transformaciones implementadas en el motor GBA. Los nombres y referencias de especies deben verificarse contra el catálogo final; faltan megapiedras funcionales, estadísticas, habilidades, sprites/animaciones, rutinas de batalla, menú de misiones y persistencia del progreso. La compatibilidad de las formas oficiales de Legends: Z-A con el motor Emerald no está probada. No se ha generado una ROM jugable ni un parche BPS.


## Despertares legendarios adicionales (2026-12-27)

Se añadieron siete formas especiales de despertar: Regigigas, Solgaleo, Lunala, Xerneas, Yveltal, Cresselia y Dracósmico. Cada forma tiene tipos, estadísticas, habilidad, movimiento exclusivo y reliquia asociada en los catálogos de datos. Se amplió el esquema de formas y se creó una especificación de sprites GBA de 4bpp, lienzos de 64x64 y secuencias de animación. El prototipo Python modela activación del jefe, activación por reliquia y reversión al terminar el combate. Esto sigue siendo datos y prototipo: no se han generado sprites binarios ni se han conectado rutinas al motor C. El repositorio no contiene el árbol upstream clonado; no se puede declarar una ROM modificada ni un parche BPS.


La ejecución de GitHub Actions `52062421105` terminó correctamente el 27-12-2026: validadores de catálogos y **209 pruebas automatizadas** superados. Esta comprobación valida los datos y prototipos; no equivale a una compilación de la ROM modificada.

La comprobación posterior `52062546648` también terminó correctamente con **209 pruebas automatizadas**. Incluye la comprobación cruzada de las siete formas, sus especies, habilidades, movimientos, reliquias y especificaciones visuales. No prueba todavía los recursos binarios ni el motor de batalla GBA.

## Contrato y simulación de activación de misiones (2026-12-27)

Se añadió `docs/QUEST-ACTIVATION.md`, un runtime de referencia `tools/quest_activation_runtime.py` y pruebas para los estados bloqueada/disponible/activa/completada. El modelo exige todos los prerrequisitos, acceso regional y evento de desbloqueo; las misiones secundarias requieren interacción en su ubicación exacta; las expediciones legendarias esperan al Atlas, completan las pruebas antes del jefe y no exigen capturarlo. Se protegen los objetivos y recompensas contra duplicados.

Se completaron campos de activación específicos para 27 misiones legendarias y se corrigió el validador del diario para admitir correctamente la lista vacía de requisitos de la primera misión principal. El workflow ejecuta ahora el archivo de pruebas del runtime.

**Límite:** el runtime es un simulador Python de referencia. No activa NPC, mapas, eventos ni recompensas en la ROM y no guarda todavía en el SaveBlock3 real. La integración en C, la migración del guardado y las pruebas en emulador siguen pendientes.

## Dirección artística y validación gráfica GBA (2026-12-27)

Se añadió `data/visuals/gba-art-direction.json` y la guía `docs/MODERN-GBA-VISUAL-STYLE.md`. La dirección visual prioriza pixel art 16-bit refinado, escenarios por capas, HUD compacto, iconografía coherente, animaciones expresivas y legibilidad. Se respetan los límites GBA: pantalla 240x160, tiles de 8x8, sprites Pokémon 64x64 y paletas de hasta 16 colores contando transparencia.

Se añadió `tools/validate_gba_visual_assets.py` y pruebas automáticas para inspeccionar PNG indexados, profundidad, dimensiones y tamaño de paleta. El validador incluye el manifiesto de despertares legendarios. El workflow de datos ejecuta el chequeo y sus pruebas.

**Pendiente:** todavía no se han producido sprites PNG, tilesets, retratos, iconos ni animaciones listos para el motor. Tampoco se han convertido a los formatos binarios de pokeemerald-expansion ni se han probado en emulador. La dirección artística y el validador no equivalen a gráficos integrados.


## Expansión de regiones, formas y relatos legendarios (2026-12-27)

Se añadieron 24 zonas de exploración conceptuales (tres por cada una de Kanto, Johto, Hoenn, Islas Sete, Sinnoh, Teselia, Kalos y Alola), 16 conceptos de formas regionales/convergentes y diez relatos opcionales adicionales: Uxie, Mesprit, Azelf, Arceus, Marshadow, Dragonite Eón, Tyranitar Colosal, Gardevoir Astral, Pikachu Legendario y Eevee Primordial. Los diez relatos incluyen objetivos, ubicación, reliquia y recompensa descritos en los catálogos del proyecto. También se incorporaron sus especies, habilidades, movimientos y diez formas especiales al registro de datos.

Los nombres y enlaces de catálogo se validan mediante GitHub Actions. Estos elementos siguen siendo datos y diseño: las zonas no tienen mapas compilados; las formas no tienen sprites/animaciones creados; las misiones no están conectadas a NPC, scripts ni eventos reales; y las especies/movimientos/habilidades todavía no están integrados en las tablas y rutinas C de Emerald. El catálogo por sí solo no produce una ROM jugable ni un parche BPS.


## Propuesta C de IDs personalizados (2026-12-27)

Se corrigió la normalización de símbolos de formas para evitar sufijos repetidos, se regeneró la asignación propuesta de 131 IDs y se añadió `tools/render_custom_species_enum.py`. El generador produce `data/project/species-custom-enum.proposal.inc`, un fragmento C de revisión con los IDs 1573–1703 y `SPECIES_CUSTOM_END = 1704`. Se añadieron cuatro pruebas y comprobación de vigencia en CI. La ejecución `52150024452` terminó correctamente; las 255 pruebas automatizadas pasaron y los pasos del generador/propuesta también.

**No es integración del motor:** el fragmento no está incluido por ningún archivo C y no hay todavía entradas `SpeciesInfo`, learnsets, gráficos finales ni tablas de formas. Se mantiene como propuesta hasta completar esos datos y compilar un checkout de trabajo modificado.


## Auditoría de preparación de SpeciesInfo (2026-12-27)

Se examinó el esquema C de `SpeciesInfo` y se cruzó con los catálogos de especies, habilidades y movimientos. El catálogo tiene 49 especies con identidad, tipos, habilidades y seis estadísticas completas; no hay IDs de Pokédex repetidos ni estadísticas incompletas. El proyecto tiene 59 habilidades y 17 movimientos. Se identificaron siete habilidades usadas que no existen en el enum upstream y 14 descripciones de Pokédex ausentes. También faltan metadatos de compilación uniformes, learnsets por especie, referencias de gráficos finales y los comportamientos C de las habilidades nuevas. El informe `docs/SPECIES-C-READINESS-AUDIT.md` detalla los bloqueos y el orden recomendado.

**Límite:** no se generaron inicializadores `SpeciesInfo` porque faltan datos obligatorios; no se añadió código de motor ni se compiló una ROM modificada.


## Fichas técnicas de especies para SpeciesInfo (2026-12-27)

Se creó `data/project/species-engine-metadata.json` con las 31 especies asignadas como `custom_base_species`. Cada ficha conserva ID/símbolo propuesto, identidad, tipos, estadísticas y habilidades desde los catálogos; incluye 30 campos técnicos que aún requieren resolución, como captura, experiencia, EV, género, crecimiento, grupos huevo, dimensiones, cry, gráficos, animaciones y learnsets. Los campos no verificados se dejan en `null`.

Se añadió el esquema JSON, la guía `docs/SPECIES-ENGINE-METADATA.md`, el auditor `tools/audit_species_engine_metadata.py` y tres pruebas. El auditor compara las 31 fichas con la asignación de IDs y el catálogo Pokédex, y tiene un modo `--require-complete` que falla mientras haya campos pendientes. El workflow de datos ahora ejecuta el auditor y sus pruebas.

**Límite:** son fichas de preparación, no inicializadores C. No se han añadido entradas a `gSpeciesInfo`, no se han integrado habilidades ni gráficos, y no se ha compilado una ROM modificada.


## Contratos de habilidades personalizadas (2026-12-27)

Se añadieron contratos de diseño para las siete habilidades que aparecen en el catálogo de especies pero no existen en el enum upstream fijado: Guardia lunar, Motor del Coloso, Lanza Solar, Eclipse Lunar, Santuario Vital, Segador del Ocaso y Sueño Astral. Cada contrato identifica sus especies usuarias y propone disparador, efecto, duración y límites. Los valores numéricos y condiciones son propuestas pendientes de aprobación; no son comportamiento implementado. Se agregó validador, prueba y paso de CI.

**Límite:** no se modificó el enum de habilidades ni se escribieron handlers C. Antes de implementarlos hay que aprobar el balance y verificar que los hooks del motor soporten cada efecto.


## Propuesta de IDs C para habilidades personalizadas (2026-12-27)

La auditoría directa de `include/constants/abilities.h` del commit upstream fijado confirma que `ABILITY_SPECIAL_ORDER` termina en ID 320 y que el siguiente rango libre comienza en 321. Se preparó una asignación de revisión para las siete habilidades personalizadas, IDs 321–327, junto con fragmentos propuestos para el enum y `gAbilitiesInfo`, usando los nombres y descripciones españolas del catálogo.

**Límite:** los fragmentos no están incluidos por el motor; los ratings de IA son provisionales y no hay handlers de combate. No se cambió ningún archivo del motor upstream ni se compiló una ROM modificada.


## Descripciones de Pokédex completadas (2026-12-27)

Se completaron las 14 descripciones españolas que faltaban en el catálogo de 49 especies: ocho convergentes originales y seis legendarios (Regigigas, Solgaleo, Lunala, Xerneas, Yveltal y Cresselia). El esquema y el validador ahora exigen una descripción de al menos 20 caracteres; se añadieron pruebas para descripciones ausentes o demasiado cortas.

**Límite:** las descripciones ya están en el catálogo de datos, pero el menú Pokédex del juego aún no está integrado con estas entradas.


## Cobertura total de especies y entrenadores por ruta (2026-12-27)

Se aprobó el alcance de cobertura global en `docs/CONTENT-COVERAGE-AND-ROUTE-TRAINERS.md`. El objetivo exige todas las especies oficiales de todas las generaciones hasta el corte de contenido elegido, sus formas oficiales, Mega Evoluciones y formas Gigamax correspondientes, además de las variantes regionales, convergentes y Mega regionales originales aprobadas para el proyecto.

También se elimina el límite de 24 arquetipos de entrenadores: la plantilla deberá crecer según las necesidades de las ocho regiones y sus expansiones. Cada ruta normal/explorable debe tener varios entrenadores repartidos en distintos tramos; quedan exentas únicamente las zonas cuyo acceso dependa realmente de una misión, donde el contenido se diseña alrededor de esa misión.

**Estado real:** se ha registrado y versionado el requisito, pero no se ha ampliado todavía el catálogo completo de especies ni el número de entrenadores integrados. El catálogo actual de 49 especies sigue siendo parcial. No existen aún mapas y scripts de todas las rutas ni una auditoría automática de cobertura global. La aceptación exige catálogo completo, recursos, IDs, datos de motor, entrenadores colocados en mapas, pruebas y compilación.

## Expansión competitiva de entrenadores (2026-12-27)

El catálogo de entrenadores se amplió de 64 a **96 arquetipos** (12 por cada una de las ocho regiones). Se añadieron `data/trainers/trainer-team-presets.json` con **288 variantes** (Normal, Difícil y Experto para cada arquetipo), el validador `tools/validate_trainer_teams.py` y pruebas `tests/test_trainer_teams.py`. Los equipos incluyen tamaño escalado por progresión, candidatos de movimientos/habilidades, naturaleza, EV, objetos y rol. Las reglas EV se contrastan con `data/project/ev-iv-policy.json`.

Se añadió el contrato `data/project/elite-redux-inspired-feature-policy.json` para orientar el diseño hacia habilidades múltiples, equipos personalizados, IA táctica, opciones de calidad de vida y una interfaz de información de combate inspiradas en Elite Redux. Son especificaciones y datos de diseño: las habilidades adicionales, IA, editores, UI, equipos y movimientos aún requieren validación de legalidad e integración C. No se declara ninguna de estas funciones como jugable todavía.


## Editor gratuito de naturalezas desde el menú Pokémon (2026-12-27)

Se añadió `data/project/nature-editor-policy.json` con las 25 naturalezas estándar y el flujo «Pokémon → Cambiar naturaleza». El cambio es gratuito, no consume mentas ni objetos, no tiene límite diario y puede aplicarse a Pokémon propios del equipo o de la caja fuera de combate. Se especifica confirmación, recálculo inmediato de estadísticas, persistencia al guardar/cargar y conservación del PID para no alterar identidad variocolor, género u otras propiedades ligadas a la personalidad.

Se añadió `tools/nature_editor_rules.py` como prototipo independiente, junto con validadores y pruebas automatizadas. El prototipo cubre las 25 naturalezas, los modificadores de +10 % / -10 %, HP sin modificación y la preservación del valor de personalidad. La función también quedó registrada en la política de calidad de vida inspirada en Elite Redux.

**Estado real:** diseño y prototipo Python; todavía no existe la opción C dentro del menú Pokémon ni un campo persistente de naturaleza en el guardado GBA. La integración debe añadir un override de naturaleza independiente del PID, conectar la consulta de naturaleza y el cálculo de estadísticas, crear los menús y probar guardado/carga en emulador. No se afirma que ya sea seleccionable en una ROM.


## Enseñanza de movimientos desde el menú Pokémon (2026-12-27)

Se añadió `data/systems/move-teaching-menu.json`: el menú Pokémon ofrece «Enseñar movimiento» para movimientos compatibles y desbloqueados por nivel, recordador, MT/MO o tutor. El flujo muestra información del movimiento y, si el Pokémon ya conoce cuatro, exige elegir cuál olvidar y confirmar; cancelar no altera el equipo. Se respeta la compatibilidad de especie/forma, el progreso y las reglas normales de consumo de MT y tutores.

Se añadió un prototipo Python de sustitución de movimientos, validador y pruebas. **Estado:** contrato y prototipo, no interfaz ni rutina C conectada al menú o al guardado.

## Identidad de entrenadores repetibles y densidad adaptativa de rutas (2026-12-27)

Se añadió una política de instancias con nombres propios: el mismo arquetipo/clase puede aparecer varias veces, pero cada aparición recibe `trainer_id`, nombre, diálogo, equipo y recompensa propios. Se incluyen explícitamente los ejemplos «Miguel — Científico» y «Juan — Científico», además de bancos de nombres para las ocho regiones.

La cobertura se ajustó por longitud: rutas cortas 2 entrenadores; medianas 3; largas 4; muy largas hasta 5. Las rutas opcionales suelen tener 2 y solo llegan a 3 si son largas. Se exige separación por sectores y descansos, evitando encadenar combates o llenar cada tramo.

## Coherencia estratégica de movimientos rivales (2026-12-27)

Se añadió un contrato para los 36 roles tácticos actuales y sus perfiles de movimientos: clima, pivote, control de estado, hazards, Trick Room, soporte dobles, Mega, Z y otros. El validador cruza roles, arquetipos y presets, revisa que los sets tengan 3–4 movimientos sin duplicados y registra los criterios de legalidad por especie, forma, nivel y progreso.

**Estado:** el contrato de estrategia y la auditoría estructural están versionados. Los 288 presets siguen siendo diseños; cada movimiento aún requiere validación de learnset y disponibilidad en el motor upstream. No se declara integración C ni colocación real en mapas.


### Instancias de personajes con nombre propio y ejemplo de Ruta 1

Se generó `data/trainers/trainer-character-instances.json` con **192 instancias nombradas**, dos por cada uno de los 96 arquetipos. Cada instancia tiene identificador único, región, clase visible, nombre, equipo base, perfiles de dificultad, diálogo y recompensa reservados. Se añadieron validador y pruebas; la asignación a mapas permanece pendiente. El ejemplo solicitado está incluido: «Miguel — Científico» y «Juan — Científico» usan el mismo arquetipo táctico, pero son personajes distintos.

La Ruta 1 de Kanto ahora tiene dos entrenadores de diseño separados por sectores: Tomás y Científico Miguel. El validador exige un combate para cada personaje y mantiene los equipos como pendientes de catálogo. La ruta es corta y por eso se limita a dos entrenadores; no se añaden combates innecesarios.

**Límite:** las 192 instancias no significan 192 NPC colocados en mapas. Los IDs de diálogo/recompensa y las ubicaciones están preparados como diseño; faltan equipos finales legales, posiciones reales, eventos y scripts en el motor.


## MO olvidables y acciones de campo (2026-12-27)

Se actualizó la política del menú Pokémon para que las MO sean movimientos ordinarios que pueden olvidarse desde el menú del equipo o del PC, sin visitar al Quitamovimientos. El permiso de exploración se separa del moveset: al obtener una MO se guarda una bandera persistente y la acción de campo correspondiente queda habilitada sin enseñar el movimiento a un Pokémon y sin requisito de medalla. Olvidar la MO no revoca el permiso ya conseguido.

Se añadieron reglas Python de referencia y pruebas para olvidar movimientos MO y comprobar acceso de campo por bandera. La política y el prototipo siguen sin estar conectados al motor C, a los objetos/flags reales ni a los scripts de mapas.

## Auditoría inicial de objetos y habilidades de equipos rivales (2026-12-27)

Se cruzaron los símbolos de los 30 objetos equipados distintos y las 59 habilidades candidatas distintas utilizadas por los 1.335 miembros de los 288 equipos contra los encabezados upstream fijados. Los 30 objetos tienen símbolos existentes. De las 59 habilidades candidatas, 54 tienen símbolo upstream y cinco son habilidades personalizadas que requieren handlers C: colossus_engine, astral_dream, life_sanctuary, lunar_eclipse y solar_lance.

Esta es una auditoría de símbolos, no una prueba de que cada habilidad u objeto sea legal para cada especie/forma o esté disponible en el punto correcto de la historia. Esa matriz individual queda como siguiente paso.

## Auditoría de compatibilidad de equipos de entrenadores (2026-12-27)

Se añadió `data/trainers/trainer-compatibility-audit.json` para cruzar habilidades candidatas y objetos equipados con el registro de especies propio, además de reglas de identidad para Megapiedras y tipo Veneno para Lodo Negro. La auditoría encontró nueve combinaciones incorrectas de especie/Megapiedra y tres apariciones de Lodo Negro en una especie no Veneno. Se corrigieron los doce miembros afectados del catálogo de equipos, sustituyendo esos objetos por Restos.

Se añadieron `tools/validate_trainer_compatibility.py` y `tests/test_trainer_compatibility.py`, conectados al workflow de validación. Las habilidades de las especies presentes en el registro propio se contrastan con sus habilidades declaradas. Las especies estándar y formas upstream que no están en ese registro siguen pendientes de una extracción autoritativa de habilidades/tipos del commit fijado; no se declaran verificadas por inferencia. Los objetos comunes todavía requieren análisis estratégico y de progresión.

**Estado:** corrección de datos y auditoría parcial; no hay cambios en handlers C, no se ha integrado el sistema de habilidades adicionales y no se ha compilado una ROM modificada.

## Revisión de sinergia estratégica de equipos (2026-12-27)

Se generó `data/trainers/trainer-strategic-synergy-review.json` para revisar los 1.335 miembros de los 96 arquetipos y sus tres dificultades. La primera pasada detectó 298 desajustes entre naturaleza y EV; se corrigieron 283 naturalezas con una regla conservadora (la naturaleza debe potenciar una estadística con EV y reducir una sin inversión). La segunda comprobación no encontró desajustes restantes entre naturalezas y EV.

No se encontraron EV fuera de los límites configurados ni movimientos duplicados dentro de un mismo Pokémon. El informe también registra tamaño de equipo, diversidad de movimientos y distribución de EV por dificultad.

Se añadieron `tools/validate_trainer_nature_alignment.py` y `tests/test_trainer_nature_alignment.py`, integrados en CI. Esta revisión no demuestra que los movimientos sean los mejores para cada rol: falta cruzar categoría física/especial, potencia, precisión, prioridad, efectos, cobertura y learnsets, además de simular sinergia de objetos y cambios. Las correcciones de naturaleza son alineación matemática preliminar, no una certificación competitiva completa.

**Estado:** datos corregidos y validador preparado; pendiente confirmación de CI. No se ha modificado el motor C ni compilado una ROM.


## Auditoría de categorías y precisión de movimientos de entrenadores (2026-12-27)

Se contrastaron los 4.999 slots de movimientos de 1.335 miembros de equipos contra `src/data/moves_info.h` del commit upstream fijado. Los 4.999 movimientos tienen metadatos reconocidos: 1.935 físicos, 1.688 especiales y 1.376 de estado. Se registraron 274 slots con precisión inferior a 85% para revisión contextual, no como errores automáticos.

El cruce con EV detecta 161 miembros con EV de Ataque pero sin movimiento físico y 94 con EV de Ataque Especial pero sin movimiento especial. Son candidatos prioritarios para revisión manual; los conteos de movimientos sin EV ofensivos no se consideran fallos por sí solos porque los equipos Normal tienen EV desactivados. El informe conserva muestras y límites de interpretación.

Se añadieron un validador y tres pruebas automatizadas al workflow de datos. Esta auditoría no calcula daño real ni comprueba STAB, cobertura contra tipos, habilidades/objetos en combate o legalidad de learnsets; tampoco integra los equipos al motor C.


## Corrección de EV ofensivos y revisión contextual de movimientos (2026-12-27)

Se corrigieron 255 asignaciones de EV en equipos Difícil y Experto que invertían en Ataque sin ningún movimiento dañino físico, o en Ataque Especial sin ningún movimiento dañino especial, teniendo disponible la categoría opuesta. Se transfirieron 161 inversiones de Ataque a Ataque Especial y 94 en sentido contrario. Cada ajuste conserva el total de EV y cambia la naturaleza para potenciar la estadística ofensiva elegida. La auditoría posterior registra cero desajustes de ese patrón.

Se añadió `data/trainers/trainer-moveset-followup-audit.json`: los 274 slots con precisión inferior al 85% quedan clasificados para revisión contextual (31 con posible contexto climático, 206 movimientos dañinos de riesgo/potencia y 37 de control/estado). No se sustituyeron automáticamente porque la conveniencia depende del rol, clima y mecánica exacta.

La revisión STAB es parcial: 289 miembros que usan 25 especies del catálogo propio se comprobaron y ninguno carece de un movimiento dañino de su tipo. Quedan 69 especies upstream fuera del catálogo propio sin cruce de tipos. Se registró además la diversidad de tipos dañinos de las 288 variantes de equipo (entre 3 y 13 tipos distintos por variante); esto no equivale a una simulación de efectividad ni a cobertura completa contra el metajuego.

El informe de metadatos de movimientos usa el archivo obtenido del ref `master` de pokeemerald-expansion; no se afirma que ese archivo se haya recuperado directamente del commit fijado. La revisión sigue siendo estática y no integra cambios al motor C ni demuestra equilibrio competitivo.


## Registro de tipos para las especies de equipos rivales (2026-12-27)

Se completó el cruce de las 69 especies usadas por los equipos de entrenadores que no estaban en el catálogo propio. Se añadió `data/trainers/trainer-species-type-registry.json`, con 69 entradas y cero especies sin tipo. La extracción cubre nueve archivos de familias de especies del motor upstream y conserva el blob SHA de cada fuente. 66 entradas proceden de expresiones de tipo directas; tres resuelven macros de familia bajo la configuración moderna de tipos (Clefable, Gardevoir y Whimsicott). La forma Rotom Lavado se registra con sus tipos Eléctrico/Agua.

La fuente se tomó del ref `master` de pokeemerald-expansion y no se presenta como una extracción verificada del commit base fijado; el informe conserva explícitamente `commit_pinned: false`. Se añadieron un validador, pruebas y pasos de CI.

**Alcance:** ya no quedan especies sin tipo para el cruce posterior, pero todavía no se ha calculado la efectividad real de cada movimiento contra los 18 tipos defensivos ni la cobertura combinada de los equipos. La matriz de tipos del motor contiene condiciones de configuración que deben evaluarse con la configuración efectiva del proyecto. Esto sigue siendo auditoría de datos, no simulación de combates ni integración C.


## Auditoría de efectividad y cobertura de tipos de los equipos (2026-12-27)

Se añadió `data/trainers/trainer-type-effectiveness-coverage-audit.json` para revisar las 288 variantes de equipos frente a la tabla de efectividad del motor. Se cruzaron 1.335 apariciones de miembros, 118 especies con tipos resueltos y 95 movimientos dañinos distintos utilizados. No quedaron especies ni movimientos sin metadatos para este cruce.

La tabla se interpretó con el orden atacante/defensor del motor y con `B_UPDATED_TYPE_MATCHUPS = GEN_LATEST`. Cada equipo se revisó contra los 18 tipos defensivos individuales y las 153 combinaciones de dos tipos. En promedio, un equipo tiene al menos un movimiento supereficaz contra 14,69 de los 18 tipos individuales; el mínimo observado fue 6 y el máximo 18. En las combinaciones de dos tipos, el promedio fue 136,10 de 153. Estas cifras expresan presencia de al menos un movimiento supereficaz, no probabilidad de victoria ni daño esperado.

En STAB, 1.309 de 1.335 apariciones de miembros tienen al menos un movimiento dañino de su propio tipo. Quedan 26 apariciones sin STAB para revisión contextual. Se repiten principalmente Skarmory con Body Press, Amoonguss con Pollen Puff y Klefki con Foul Play; esos casos no se cambiaron automáticamente porque pueden ser elecciones de rol válidas. También se identificaron cuatro variantes de cobertura individual baja (seis u ocho tipos cubiertos) en la dificultad Normal.

Se añadieron validador, pruebas y pasos de CI. La fuente de `types_info.h`, `moves_info.h` y `battle.h` se obtuvo de `master` de pokeemerald-expansion, con sus blob SHA registrados; no se afirma que esos archivos estén verificados contra el commit base fijado.

**Límites:** revisión estática, no simulación de combates. No se calculan daño, STAB como multiplicador de daño, precisión efectiva, habilidades, objetos, clima, terreno, prioridad, efectos, cambios de forma ni cobertura defensiva completa. Las 26 apariciones sin STAB y las variantes de baja cobertura quedan como candidatos para revisión manual, no como errores automáticos. No se ha integrado este análisis al motor C ni compilado una ROM modificada.


## Preparación del flujo de beta BPS (2026-12-27)

Se añadieron `tools/build_beta_bps.sh`, `patches/beta/series`, `docs/BETA-BPS-WORKFLOW.md` y el workflow manual/automático `.github/workflows/beta-bps-readiness.yml`. El constructor local exige una ROM base proporcionada por el usuario, SHA-256 de una referencia fiable, checkout upstream fijado, al menos un parche C propio enumerado, compilación y verificación BPS de ida y vuelta. Produce también un manifiesto con SHA-256 y tamaños. No descarga ni publica ROMs.

La serie de parches está vacía deliberadamente porque aún no hay una modificación C funcional de Infinite Regions que pueda formar una beta auténtica. El constructor rechaza crear un parche del motor vanilla y etiquetarlo como Infinite Regions. El nuevo workflow comprueba la toolchain, las pruebas BPS y la compilación limpia del upstream, pero no genera una beta ni sube una ROM.

Ejecuciones iniciales tras añadir el flujo: Beta BPS readiness #1 (52173053544) y Project data checks #511 (52173041741), ambas en cola al actualizar este documento. La compilación limpia upstream no resuelve el bloqueo de variables híbridas FRLG: el primer alcance de beta debe introducir cambios propios pequeños sobre Emerald, sin importar masivamente scripts FRLG.


## Primer bloque funcional del motor: registro regional (2026-12-27)

Se añadió el parche patches/beta/0001-region-state-foundation.patch y se incorporó a patches/beta/series. El parche crea:

- Enumeración estable para Kanto, Johto, Hoenn, Islas Sete, Sinnoh, Teselia, Kalos y Alola.
- Estado inicial con Kanto desbloqueado y seleccionado.
- API C para validar regiones, consultar el estado, desbloquear regiones y cambiar la región activa únicamente si está desbloqueada.
- Inicialización idempotente desde la inicialización del menú principal de Emerald.

**Límite deliberado de esta primera beta:** el estado se conserva solo en RAM. Todavía no se escribe en el guardado, no cambia mapas ni crea viajes entre regiones, y no integra misiones. El parche requiere pasar la compilación CI y pruebas de ejecución antes de declararse validado. El primer BPS sigue pendiente.


## Beta regional Kanto: persistencia, viajes y primeros entrenadores (2026-12-27)

Se añadieron los parches beta 0002-persistent-regional-progression.patch y 0003-kanto-trainer-parties.patch, junto con data/regions/kanto/first-beta-content.json y su validador automatizado.

- **Guardado regional:** el parche amplía SaveBlock3 con marca, versión, región actual y máscara de regiones desbloqueadas. El estado queda dentro del bloque que Emerald guarda normalmente. Kanto se fuerza como región inicial y se repara un estado inválido al inicializar.
- **Viajes:** InfiniteRegions_PrepareTravel rechaza regiones bloqueadas, actualiza la región actual y prepara el destino de warp estándar de Emerald. El script de campo que lo invoque todavía debe ejecutar la transición normal.
- **Pueblo Paleta:** se añadieron el encuentro con el profesor Lirio, el guía regional y el letrero de Pueblo Paleta. El laboratorio, la madre, la elección del inicial y el Pokédex todavía no están implementados. El parche 0004 añade dos mapas al grupo propio de Kanto, usa los layouts Pallet Town/Route 1 presentes en el upstream, incluye scripts originales en español y registra a Profesor Lirio, el guía regional, los letreros y los dos entrenadores de Ruta 1. El parche 0005 permite que el compilador de mapas Emerald acepte estos dos mapas Kanto y usa layouts Emerald temporales; el arte y los layouts propios de Kanto quedan pendientes.
- **Entrenadores:** se añadieron al catálogo de equipos del motor Tomás (Pidgey Nv. 4) y Miguel (Rattata Nv. 4), ambos con IV 31. Sus equipos están añadidos al catálogo de entrenadores y sus objetos están definidos en el mapa Ruta 1; falta confirmar la compilación y probar los combates en emulador.
- **Pruebas:** tools/validate_kanto_beta_content.py y tests/test_kanto_beta_content.py verifican que el contrato y la serie de parches no pierdan referencias. Esta prueba no sustituye la compilación del motor ni las pruebas de guardado/carga en emulador.

**Estado de beta:** el workflow Beta BPS readiness debe aplicar los seis parches y compilar el motor antes de declarar esta versión compilable. Aún no se ha generado BPS. Para ello también se necesita una ROM base Emerald compatible aportada localmente y su SHA-256 verificado; no se sube ni se distribuye la ROM.


## Primera beta Kanto sobre Emerald (2026-12-27)

Se amplió la serie beta a seis parches revisables:

1. `0001-region-state-foundation.patch`: registro de las ocho regiones e inicialización de Kanto desde el menú principal.
2. `0002-persistent-regional-progression.patch`: campos regionales con firma y versión en SaveBlock3, máscara de desbloqueos, ocho bytes de banderas regionales y API `InfiniteRegions_PrepareTravel`, que verifica el desbloqueo y prepara el warp estándar de Emerald con mapa, warp y coordenadas de llegada proporcionados por el llamador.
3. `0003-kanto-trainer-parties.patch`: equipos iniciales de Tomás (Pidgey Nv. 4) y Miguel (Rattata Nv. 4).
4. `0004-kanto-pallet-town-and-route1.patch`: grupo de mapas propio, Pueblo Paleta, Ruta 1, diálogos originales, conexiones, objetos de ambos entrenadores y comienzo de partidas nuevas en Pueblo Paleta.
5. `0005-emerald-kanto-map-blockout-compatibility.patch`: permite que mapjson incluya los mapas Kanto originales de la beta en el objetivo Emerald y usa layouts Emerald temporales (Littleroot Town y Route 104) hasta crear los mapas y gráficos Kanto definitivos.
6. `0006-viridian-lab-and-regional-travel-menu.patch`: registra Ciudad Verde y el laboratorio del Profesor Lirio, añade elección de Bulbasaur/Charmander/Squirtle, conecta el guía a un especial de viaje que valida el desbloqueo y regresa a Kanto.

Pueblo Paleta y Ruta 1 usan por ahora los layouts Emerald de Pueblo Raíz y Ruta 104; Ciudad Verde usa Oldale Town y el laboratorio usa el layout del laboratorio de Birch. Son bloqueos visuales temporales, no mapas Kanto terminados. El guía tiene un prompt Sí/No y un especial C de viaje que solo admite Kanto, la única región desbloqueada. El laboratorio ofrece los tres iniciales de Kanto. La serie necesita compilación CI, harness C de guardado y pruebas en emulador (inicio, elección de inicial, guardado/carga, transiciones y combates) antes de crear el BPS. El BPS solo puede generarse localmente con una ROM base compatible aportada por el usuario y un SHA-256 confirmado; no se subirá ninguna ROM.
