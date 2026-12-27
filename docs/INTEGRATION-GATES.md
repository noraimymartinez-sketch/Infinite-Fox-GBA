# Puertas de integración y compilación

Este proyecto todavía no contiene una ROM jugable ni una integración del motor. Antes de empezar a modificar mapas, historia o sistemas del juego, hay que preparar y compilar el código base en un entorno local.

## Pasos

1. Ejecutar `tools/prepare_upstream.sh` para obtener el checkout separado de pokeemerald-expansion.
2. Instalar las dependencias indicadas en `docs/UPSTREAM-BUILD-REQUIREMENTS.md`.
3. Ejecutar `tools/check_upstream_checkout.sh --check` para comprobar repositorio, commit fijado, Makefile, configuración y herramientas.
4. Ejecutar voluntariamente `tools/check_upstream_checkout.sh --build` para lanzar `make` y verificar el artefacto resultante.
5. Revisar licencias, créditos y avisos de terceros antes de integrar o redistribuir código o recursos.
6. Diseñar y aplicar los cambios propios sobre una rama de trabajo separada, con pruebas incrementales.

## Seguridad y límites

- El checkout upstream permanece separado del repositorio Infinite-Fox-GBA.
- El script no descarga ni sube ROMs.
- La opción `--check` nunca compila.
- La opción `--build` ejecuta `make` solo después de comprobar el entorno.
- Una compilación upstream correcta no significa que Kanto, Johto, Hoenn, la traducción o las mecánicas personalizadas ya estén implementadas.
- La suma del artefacto upstream no demuestra que una ROM original sea Pokémon Emerald USA Rev 1.
- El diseño de progresión regional sigue siendo un borrador hasta que mapas, conexiones, scripts, encuentros y pruebas estén implementados.

## Directorio

Por defecto se usa `$HOME/Infinite-Regions-upstream`. Se puede cambiar mediante la variable `INFINITE_REGIONS_UPSTREAM_DIR`.
