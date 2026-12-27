# Plan técnico para integrar regiones

## Objetivo de compilación

Conservar Pokémon Emerald como objetivo principal y añadir progresivamente Kanto y Johto, dejando Hoenn como contenido posterior. No cambiar el objetivo a FireRed sin una decisión explícita: aunque el upstream incluye mapas FRLG, el proyecto acordado sigue siendo Emerald.

## Hallazgos de la referencia upstream fijada

- Los datos de mapas contienen grupos Emerald/Hoenn y grupos FRLG/Kanto.
- El generador `tools/mapjson/mapjson.cpp` filtra los mapas por región según el modo: Emerald conserva `REGION_HOENN`; FireRed conserva `REGION_KANTO`.
- El generador también filtra layouts por versión: Emerald acepta `emerald`; FireRed acepta `frlg`.
- El inventario no mostró mapas de Johto.
- Por eso no es suficiente cambiar la región inicial o el orden de las ciudades.

## Auditoría reproducible de activos\n\nSe añadió `tools/audit_hybrid_map_assets.py`, una herramienta de solo lectura que inspecciona el checkout fijado. Comprueba los archivos `map.json`, las referencias a layouts, los archivos binarios de layout y los destinos de conexiones/warps. El flujo de GitHub Actions ejecuta esta auditoría antes de compilar el upstream. El informe es una comprobación estática: incluso si todos los destinos existen, no demuestra que los scripts, gráficos, constantes o el generador sean compatibles con el modo híbrido.\n\n## Prototipo experimental del generador\n\nSe añadió `tools/prepare_hybrid_mapjson.py`, que verifica la revisión upstream fijada y aplica cambios puntuales a `tools/mapjson/mapjson.cpp` únicamente dentro del checkout externo. El modo `hybrid` conserva el formato de cabeceras Emerald y permite que el generador no descarte los registros de región Kanto ni los layouts `frlg`, además de los Emerald/Hoenn. La automatización compila este modo en un flujo experimental separado.\n\nEste parche solo amplía los filtros de generación: no convierte automáticamente scripts, gráficos, tilesets, entrenadores, flags o eventos FRLG en contenido jugable de Emerald. Un resultado de compilación exitoso sería únicamente una prueba de compilación de tablas/mapas, no una prueba de partida.\n\n## Secuencia de integración propuesta

### Fase A: prueba mínima de Kanto

1. Preparar una rama local de trabajo en el checkout upstream.
2. Diseñar una estrategia de generación híbrida que permita mapas Kanto y Emerald en una misma compilación.
3. Adaptar el filtrado de grupos, layouts, conexiones, headers y eventos de forma coherente.
4. Comenzar con Pueblo Paleta y sus conexiones, no con los 417 mapas de golpe.
5. Verificar que los mapas originales Emerald siguen generándose.
6. Compilar y probar la transición inicial en emulador.
7. Solo entonces ampliar la selección de mapas Kanto.

### Fase B: Kanto jugable

1. Importar/adaptar mapas por bloques: pueblos, rutas, interiores y mazmorras.
2. Revisar scripts, variables, flags, warps y eventos.
3. Ajustar encuentros, entrenadores, objetos y progresión.
4. Crear pruebas de conexiones y bloqueos de historia.
5. Sustituir o reescribir eventos que dependan de sistemas FireRed no presentes en Emerald.

### Fase C: Johto

1. Definir mapa general y orden de localidades.
2. Crear layouts, tilesets y mapas propios o usar recursos con licencia/permiso adecuado.
3. Crear conexiones, interiores, eventos, encuentros y entrenadores.
4. Integrar la región como postgame sin sobreescribir Kanto.
5. Probar viaje, guardado y retorno entre regiones.

### Fase D: Hoenn postgame

1. Conservar/adaptar mapas Emerald que sigan siendo útiles.
2. Reorganizar accesos y eventos para que Hoenn sea posterior.
3. Revisar que Kanto y Johto no dependan de flags o variables incompatibles.
4. Probar toda la progresión desde una partida nueva.

## Criterios de aceptación

- El objetivo sigue compilando como Emerald.
- Kanto y Hoenn pueden coexistir en las tablas de mapas.
- Los layouts de ambos estilos se cargan correctamente.
- No se duplican IDs de mapas, eventos, variables o flags.
- Las conexiones entre regiones funcionan tras guardar y reiniciar.
- La progresión bloquea Johto y Hoenn hasta completar la historia principal.
- Una prueba de juego completa confirma que no hay bloqueos obligatorios.

## No implementado aún

Este documento es un plan técnico derivado de la inspección de la referencia upstream. No contiene un parche al motor ni afirma que el modo híbrido ya exista.
