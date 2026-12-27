# Puertas de integración y compilación

Este proyecto todavía no contiene una ROM jugable ni una integración del motor. Antes de empezar a modificar mapas, historia o sistemas del juego, hay que comprobar que el código base externo puede prepararse y compilarse en un entorno local.

## Pasos

1. Ejecutar `tools/prepare_upstream.sh` para obtener el checkout separado de pokeemerald-expansion.
2. Ejecutar `tools/check_upstream_checkout.sh --check` para comprobar el repositorio, el commit fijado y el Makefile.
3. Conseguir legalmente y de forma independiente la ROM base requerida por el proyecto upstream. Colocarla como `baserom.gba` únicamente en el checkout local si la documentación upstream lo requiere.
4. Revisar las licencias, créditos y avisos de terceros antes de integrar o redistribuir código o recursos.
5. Solo cuando el entorno local esté preparado, ejecutar voluntariamente `tools/check_upstream_checkout.sh --build`.

## Seguridad y límites

- El script no descarga, lee, copia, verifica ni sube el contenido de la ROM base.
- La opción `--check` nunca compila.
- La opción `--build` ejecuta `make` únicamente después de comprobar el checkout y la presencia de `baserom.gba`.
- El checkout upstream permanece separado del repositorio Infinite-Fox-GBA.
- Una compilación upstream correcta no significa que Kanto, Johto, Hoenn, la traducción o las mecánicas personalizadas ya estén implementadas.
- El script comprueba un commit upstream fijado para que el entorno sea reproducible; actualizarlo requiere revisar los cambios y ajustar conscientemente la referencia.

## Directorio

Por defecto se usa `$HOME/Infinite-Regions-upstream`. Se puede cambiar mediante la variable `INFINITE_REGIONS_UPSTREAM_DIR`.
