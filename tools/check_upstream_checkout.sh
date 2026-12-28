#!/usr/bin/env bash
set -Eeuo pipefail

EXPECTED_COMMIT="2055c608d21511b5937f73c437a899497ea6ff08"
UPSTREAM_DIR="${INFINITE_REGIONS_UPSTREAM_DIR:-$HOME/Infinite-Regions-upstream}"
MODE="${1:---check}"

if [[ "$MODE" != "--check" && "$MODE" != "--build" ]]; then
  echo "Uso: $0 [--check|--build]" >&2
  exit 2
fi

fail() { echo "ERROR: $*" >&2; exit 1; }
for command in git make python3 arm-none-eabi-gcc arm-none-eabi-objcopy; do
  command -v "$command" >/dev/null 2>&1 || fail "No se encuentra el comando requerido: $command"
done

[[ -d "$UPSTREAM_DIR/.git" ]] || fail "No existe un checkout Git en: $UPSTREAM_DIR. Ejecuta primero tools/prepare_upstream.sh."
ACTUAL_COMMIT="$(git -C "$UPSTREAM_DIR" rev-parse HEAD)"
[[ "$ACTUAL_COMMIT" == "$EXPECTED_COMMIT" ]] || fail "Commit incorrecto. Esperado $EXPECTED_COMMIT; encontrado $ACTUAL_COMMIT."
python3 "$(dirname "$0")/audit_upstream_source.py" --upstream-dir "$UPSTREAM_DIR" --commit "$ACTUAL_COMMIT" || fail "La auditoría del código fuente upstream no pasó."
[[ -f "$UPSTREAM_DIR/Makefile" ]] || fail "No se encuentra Makefile en el checkout."
[[ -f "$UPSTREAM_DIR/config.mk" ]] || fail "No se encuentra config.mk en el checkout."
echo "OK: repositorio, commit, Makefile y config.mk verificados."
echo "Checkout: $UPSTREAM_DIR"
echo "Commit: $ACTUAL_COMMIT"
echo "Compilador: $(command -v arm-none-eabi-gcc)"

if [[ "$MODE" == "--check" ]]; then
  echo "Comprobación terminada. No se ha ejecutado make."
  exit 0
fi

echo "Iniciando compilación local solicitada..."
make -C "$UPSTREAM_DIR"
[[ -s "$UPSTREAM_DIR/pokeemerald.gba" ]] || fail "make terminó, pero no se encontró pokeemerald.gba con contenido."
echo "Compilación completada: $UPSTREAM_DIR/pokeemerald.gba"
