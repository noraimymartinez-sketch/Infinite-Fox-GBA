# Auditoría de mapas Kanto disponibles en el upstream

**Referencia inspeccionada:** `rh-hideout/pokeemerald-expansion`, commit `2821e2c716f1052d1b58e3b8180cd43a30b8b103`.

## Hallazgo

El árbol upstream incluye grupos de mapas identificados como FireRed/LeafGreen (`_Frlg`). El archivo `data/maps/map_groups.json` contiene 41 grupos FRLG con un total de 417 entradas de mapas.

Entre los grupos se encuentran:
- Pueblos y rutas de Kanto: 62 entradas.
- Mazmorras: 123 entradas.
- Áreas especiales: 60 entradas.
- Interiores de Pueblo Paleta, Ciudad Verde, Ciudad Plateada, Ciudad Celeste, Pueblo Lavanda, Ciudad Carmín, Ciudad Azulona, Ciudad Fucsia, Isla Canela, Meseta Añil y Ciudad Azafrán.
- Áreas de las Islas Sete y mapas de conexión/multijugador.

El archivo `data/maps/PalletTown_Frlg/map.json` declara `REGION_KANTO`, conexiones hacia `MAP_ROUTE1` y `MAP_ROUTE21_NORTH`, además de eventos, warps y scripts de esa localidad. Esto demuestra que el upstream incluye datos estructurados de Kanto, no solo nombres de mapas.

## Bloqueo de compatibilidad confirmado

La inspección de `tools/mapjson/mapjson.cpp` encontró filtros explícitos: al generar grupos con versión `emerald`, el generador descarta mapas cuyo campo `region` no sea `REGION_HOENN`; al generar con `firered`, conserva `REGION_KANTO`. El mismo generador filtra los layouts por versión: Emerald acepta layouts `emerald` y FireRed acepta layouts `frlg`. Por tanto, los mapas FRLG detectados no entran automáticamente en el objetivo Emerald. No basta con cambiar una lista de mapas: también hay que adaptar la generación de grupos, las tablas de layouts y validar la compatibilidad de tilesets, eventos y recursos.

La misma auditoría de `map_groups.json` encontró 1.010 entradas de mapas en total: 417 asociadas a grupos FRLG y 593 a los grupos restantes del árbol. No aparecieron nombres de localidades o rutas de Johto en el inventario consultado (por ejemplo, New Bark, Cherrygrove, Goldenrod o Ecruteak). Por ello, no se debe contar con mapas Johto ya preparados en este upstream: esa región requerirá creación/adaptación de mapas y recursos propios, o una fuente compatible cuyo uso esté autorizado.

## Qué significa para Infinite Regions

La estrategia más prometedora es auditar la compatibilidad de esos mapas con el objetivo Emerald antes de dibujarlos de nuevo. Se debe revisar:
1. Cómo `mapjson groups` filtra grupos según `MAP_VERSION`.
2. Qué constantes y tablas se generan para el objetivo Emerald.
3. Qué layouts, tilesets, paletas, gráficos, canciones, scripts y constantes de eventos requieren los mapas FRLG.
4. Si las definiciones de mapa y sus recursos se pueden compilar para Emerald sin romper los mapas originales.
5. Qué mapas de Kanto se deben adaptar o reemplazar para la historia propia del proyecto.

## Límite importante

La presencia de 417 entradas FRLG en el repositorio upstream **no significa que esos mapas ya estén incluidos en la compilación Emerald ni que sean jugables en Infinite Regions**. El Makefile fija `MAP_VERSION=emerald` por defecto y el generador de mapas debe ser auditado. No se han copiado archivos de mapas ni recursos protegidos al repositorio del proyecto.

## Próxima prueba técnica

Crear una rama de integración local en el checkout upstream y realizar una prueba aislada con un mapa pequeño, comenzando por Pueblo Paleta. Solo después de generar las constantes y compilar el objetivo Emerald se podrá decidir si el método escala al resto de Kanto.
