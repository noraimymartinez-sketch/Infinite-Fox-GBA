# Arquitectura de variables para el modo híbrido Emerald + FRLG

## Estado

**Bloqueador confirmado; compilación detenida preventivamente.** El prototipo anterior llegó al enlazador, pero falló por referencias FRLG `VAR_*` que no existen en el conjunto Emerald.

## Hallazgo directo en el upstream fijado

Revisión activa: `2055c608d21511b5937f73c437a899497ea6ff08`.

- `include/constants/vars.h` selecciona definiciones distintas según `IS_FRLG`.
- `include/constants/vars_frlg.h` asigna variables FRLG en el rango `0x4020–0x40FF`.
- Emerald utiliza ese mismo rango para sus propias variables. Por ejemplo, el slot `0x4020` es `VAR_RECYCLE_GOODS` en Emerald y `VAR_REPEL_STEP_COUNT` en FRLG; `0x4023` es `VAR_STARTER_MON` en Emerald y `VAR_RENEWABLE_ITEM_STEP_COUNTER` en FRLG.
- Una comparación estática de los dos encabezados encontró **96 posiciones numéricas con nombres/funciones diferentes**. Por tanto, incluir ambos encabezados o crear alias no es una solución segura.

## Herramienta añadida

`tools/audit_hybrid_variables.py` analiza la rama Emerald de `vars.h`, las definiciones de `vars_frlg.h` y los scripts de mapas FRLG. Informa:
- símbolos FRLG que faltan en Emerald;
- colisiones de posiciones numéricas;
- si los scripts FRLG completos pueden compilarse sin conflicto.

Es una auditoría de solo lectura. No cambia el upstream ni genera alias. Tiene pruebas automatizadas en `tests/test_hybrid_variables.py`.

## Decisión técnica

El flujo de compilación híbrida completa queda pausado hasta diseñar almacenamiento separado y compatible con las partidas guardadas. Para el primer bloque de Pueblo Paleta se utiliza el byte `infiniteRegionsEventFlags[INFINITE_REGIONS_REGION_KANTO]` ya reservado en SaveBlock3. El parche `0007-kanto-pallet-town-namespaced-starter-state.patch` asigna el bit `INFINITE_REGIONS_KANTO_EVENT_STARTER_CHOSEN` y consulta/actualiza ese bit mediante especiales C. Los tres objetos iniciales dejan de utilizar las banderas `FLAG_HIDE_LITTLEROOT...` de Hoenn. El único indicador global que se conserva es `FLAG_SYS_POKEMON_GET`, que representa el estado general del jugador de haber recibido un Pokémon, no un avance narrativo de Hoenn. No se importan scripts FRLG ni se asignan identificadores `VAR_*` de Emerald/FRLG.

El harness C se amplía para comprobar que la elección de inicial se conserva al simular guardado/carga y que el bit de Kanto no modifica el byte de eventos de Johto. Esta prueba unitaria no sustituye una partida real ni el recorrido en emulador. La compilación de la serie completa se ejecuta con siete parches; el mapa y los layouts siguen siendo bloques temporales Emerald.

No se ha generado una ROM híbrida ni un parche BPS final.
