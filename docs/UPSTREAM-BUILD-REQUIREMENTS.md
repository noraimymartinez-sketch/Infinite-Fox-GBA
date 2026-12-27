# Requisitos reales de compilación del motor upstream

Esta guía corresponde al checkout fijado de `rh-hideout/pokeemerald-expansion` en el commit `2821e2c716f1052d1b58e3b8180cd43a30b8b103`. Debe revisarse cuando se cambie esa referencia.

## Dependencias indicadas por upstream

En Ubuntu, las instrucciones oficiales indican instalar:

```sh
sudo apt install build-essential binutils-arm-none-eabi gcc-arm-none-eabi libnewlib-arm-none-eabi git libpng-dev python3
```

El proyecto upstream indica que Windows se compila mediante WSL2. Para otras distribuciones Linux y macOS, deben seguirse sus instrucciones específicas dentro de `docs/install/` del checkout.

## Compilación

Desde el directorio del checkout:

```sh
make
```

Según el INSTALL.md de la referencia fijada, el archivo generado se llama `pokeemerald.gba` y queda en la raíz del checkout.

## Comprobación de este proyecto

Desde el repositorio Infinite-Fox-GBA:

```sh
bash tools/prepare_upstream.sh
bash tools/check_upstream_checkout.sh --check
bash tools/check_upstream_checkout.sh --build
```

La opción `--check` verifica checkout, commit, Makefile, config.mk y herramientas de compilación; no compila. La opción `--build` ejecuta `make` y exige que aparezca un archivo `pokeemerald.gba` no vacío.

**No se debe exigir un archivo `baserom.gba` como requisito general de este proceso.** La documentación oficial del commit fijado describe la compilación con `make` y no establece ese archivo como requisito general. Una ROM original de referencia y la ROM compilada son conceptos distintos.

## Integridad y distribución

El archivo `rom.sha1` del upstream contiene una suma para su artefacto `pokeemerald.gba`; no debe confundirse con una suma verificada de una ROM original Pokémon Emerald USA Rev 1. La verificación de la ROM base objetivo sigue siendo una tarea separada.

La compilación upstream no implementa automáticamente Kanto, Johto, Hoenn ni las reglas personalizadas de Infinite Regions. Tampoco autoriza a distribuir una ROM completa. Para distribuir el proyecto, se debe revisar la licencia y los avisos de terceros y, cuando corresponda, compartir únicamente un parche que requiera que el usuario aporte su propia ROM compatible.
