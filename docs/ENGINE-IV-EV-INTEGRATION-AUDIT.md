# Auditoría de puntos de integración de IV/EV

Fecha de auditoría: 2026-12-26/27
Referencia upstream inspeccionada: `rh-hideout/pokeemerald-expansion`
Commit fijado: `2821e2c716f1052d1b58e3b8180cd43a30b8b103`

Este documento registra observaciones del código fuente upstream. No afirma que las reglas estén implementadas en Infinite Regions.

## Hallazgos confirmados

### Estructura de datos

En `include/pokemon.h`:

- `PokemonSubstruct2` almacena HP, Ataque, Defensa, Velocidad, Ataque Especial y Defensa Especial como seis campos `u8` de EV. El formato puede representar 0–255 por estadística, por lo que el límite de diseño 252 cabe sin cambiar el tamaño del guardado.
- `PokemonSubstruct3` almacena los seis IV como campos de 5 bits. El valor 31 cabe exactamente; no es necesario ampliar el campo.
- Los EV/IV existentes forman parte de los datos persistentes del Pokémon. Cambiar anchos de campos no es necesario para estas reglas y debe evitarse para no romper compatibilidad de partidas.

### Creación de Pokémon

En `src/pokemon.c` se confirmaron estas rutas:

- `CreateMon` inicializa la estructura mediante `CreateBoxMon`.
- `CreateMonWithIVs` llama a `CreateMon` y luego a `SetBoxMonIVs`.
- `SetBoxMonIVs` admite tanto IV aleatorios como un valor fijo y, en la rama aleatoria, aplica además los IV perfectos configurados por especie.
- `CreateMonWithIVsPersonality` llama a `CreateMon` y después escribe un bloque explícito de IV mediante `MON_DATA_IVS`.
- `CreateBattleTowerMon` y `CreateBattleTowerMon_HandleLevel` llaman a `CreateMon` y luego escriben individualmente los seis IV definidos por el registro de entrenador.
- `CreateBoxMon` establece metadatos y la especie, pero no es por sí sola el único punto que determina los IV finales.

**Conclusión:** modificar solamente `SetBoxMonIVs` no garantiza que todos los Pokémon terminen con seis IV perfectos. Hay rutas que escriben IV explícitos después de la creación. Antes de implementar la regla global hay que auditar los demás escritores de `MON_DATA_*_IV`, las rutas de regalos/huevos/encuentros y los datos de equipos de entrenadores.

## Diseño de implementación recomendado

1. Definir una rutina común de política que escriba 31 en los seis IV.
2. Aplicarla al final de cada ruta de creación, después de los IV explícitos del origen, sin alterar personalidad, género, naturaleza, habilidad ni shiny.
3. Auditar los escritores directos de IV y la carga de datos de entrenadores para evitar que sobrescriban el resultado después de la normalización.
4. Decidir explícitamente si la regla también normaliza Pokémon antiguos al cargarlos desde una partida guardada. No modificar partidas existentes sin una política de migración y pruebas.
5. Recalcular estadísticas después de fijar los IV.
6. Añadir pruebas de todas las rutas de creación: salvajes, regalos, huevos si están activos, entrenadores normales, Battle Tower/Frontier y encuentros guionizados.

## Diseño de EV

La regla del proyecto sigue siendo:

- Máximo 252 EV por estadística.
- Como máximo tres estadísticas con EV distintos de cero.
- Máximo total 756.

El formato upstream usa seis bytes para los EV. La limitación debe aplicarse en los puntos de modificación y carga, no solo en la interfaz: vitaminas, objetos, reparto de EV por combate, datos de entrenadores, importación de equipos y cualquier editor futuro.

Los equipos rivales también deben validarse. No basta con cambiar el equipo del jugador ni con el menú de resumen.

## Bloqueo actual

El código anterior es un análisis de la referencia upstream. No se ha aplicado todavía ningún cambio a `src/pokemon.c`, ni se ha integrado una rutina de IV/EV en la ROM. El siguiente paso seguro es completar el inventario de escritores y rutas de generación, preparar pruebas unitarias del parche y probarlo en una compilación limpia del checkout temporal.

La compilación híbrida Kanto/Hoenn sigue siendo una puerta independiente: que el código de IV/EV compile no demostraría que los mapas funcionan, y viceversa.


## Diagnóstico de la primera compilación híbrida

La ejecución `52051143634` llegó al enlazado y falló por referencias indefinidas a símbolos `*_MapScripts` de mapas FRLG. La auditoría de la fuente confirmó que:

- `data/maps.s` enlaza cabeceras y eventos de mapa.
- Los scripts de mapa se incluyen por separado desde `data/event_scripts.s`.
- El bloque de inclusiones FRLG está condicionado por `.if IS_FRLG`, por lo que no se activa en el build Emerald aunque el generador híbrido ya cree las cabeceras Kanto.
- El archivo `map_data_rules.mk` también genera los fragmentos de mapas usando el modo Emerald, lo cual no activa por sí solo las inclusiones de scripts FRLG.

Corrección experimental añadida al repositorio:

- `tools/prepare_hybrid_script_includes.py` modifica únicamente el checkout externo fijado: cambia la condición a `.if IS_FRLG || HYBRID` y define `HYBRID=1` en `ASFLAGS` cuando `MAP_VERSION=hybrid`.
- `tests/test_hybrid_script_includes.py` verifica los anclajes, la idempotencia y la aplicación a un checkout temporal.
- El workflow híbrido aplica el parche después del parche de mapjson y antes de compilar.

Esta es una corrección basada en el error real del enlazador; todavía necesita confirmación en una nueva compilación. La inclusión de scripts no garantiza que todos los scripts FRLG sean semánticamente compatibles con Emerald ni que el juego sea jugable.

## Inventario automatizado de escritores IV/EV

Se añadió `tools/audit_iv_ev_writers.py`, que recorre `src/` e `include/` del checkout upstream y enumera sitios probables de escritura de IV/EV y funciones de creación. Se ejecuta en el workflow de verificación upstream y cuenta con pruebas de patrones.

El informe es una ayuda para revisión manual: los accesos indirectos, macros, funciones envoltorio y asignaciones en formatos de datos pueden requerir búsquedas adicionales. No modifica el motor ni certifica por sí solo que se hayan cubierto todas las rutas.
