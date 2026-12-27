#!/usr/bin/env bash
set -Eeuo pipefail

EXPECTED_COMMIT="2821e2c716f1052d1b58e3b8180cd43a30b8b103"
UPSTREAM_DIR="${INFINITE_REGIONS_UPSTREAM_DIR:-$HOME/Infinite-Regions-upstream}"
MODE="${1:---check}"

if [[ "$MODE" != "--check" && "$MODE" != "--build" ]]; then
  echo "Uso: $0 [--check|--build]" >&2
  exit 2
fi

fail() { echo "ERROR: $*" >&2; exit 1; }
for command in git make; do
  command -v "$command" >/dev/null 2>&1 || fail "No se encuentra el comando requerido: $command"
done

[[ -d "$UPSTREAM_DIR/.git" ]] || fail "No existe un checkout Git en: $UPSTREAM_DIR. Ejecuta primero tools/prepare_upstream.sh."
ACTUAL_COMMIT="$(git -C "$UPSTREAM_DIR" rev-parse HEAD)"
[[ "$ACTUAL_COMMIT" == "$EXPECTED_COMMIT" ]] || fail "Commit incorrecto. Esperado $EXPECTED_COMMIT; encontrado $ACTUAL_COMMIT."
[[ -f "$UPSTREAM_DIR/Makefile" ]] || fail "No se encuentra Makefile en el checkout."
echo "OK: repositorio y commit fijado verificados."
echo "Checkout: $UPSTREAM_DIR"
echo "Commit: $ACTUAL_COMMIT"

if [[ "$MODE" == "--check" ]]; then
  if [[ -f "$UPSTREAM_DIR/baserom.gba" ]]; then
    echo "ROM base local detectada (no se ha leído, copiado ni subido)."
  else
    echo "ROM base local no detectada; la compilación puede requerirla."
  fi
  echo "Comprobación terminada. No se ha ejecutado make."
  exit 0
fi

[[ -f "$UPSTREAM_DIR/baserom.gba" ]] || fail "Para compilar, coloca legalmente tu propia ROM base como baserom.gba dentro del checkout local. El archivo no se subirá."
echo "Iniciando compilación local solicitada..."
make -C "$UPSTREAM_DIR"
echo "Compilación finalizada. Comprueba el resultado en el directorio upstream."
