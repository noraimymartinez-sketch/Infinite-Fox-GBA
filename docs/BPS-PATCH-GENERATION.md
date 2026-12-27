# Generación y verificación del parche BPS

El proyecto incluye `tools/create_bps_patch.py`, un generador BPS1 determinista que transforma una ROM base proporcionada por el usuario en una ROM objetivo compilada.

## Uso

```bash
python tools/create_bps_patch.py \
  --source /ruta/a/emerald_base.gba \
  --target /ruta/a/infinite_regions.gba \
  --output /ruta/a/infinite_regions.bps
```

El generador usa acciones SourceRead para tramos idénticos en el mismo desplazamiento y TargetRead para tramos modificados. Escribe los CRC32 de origen, destino y parche según BPS1.

Antes de guardar el archivo, aplica el parche recién generado a la base en memoria y compara el resultado byte por byte con la ROM objetivo. La función de verificación comprueba además tamaños, límites de lectura y los tres CRC32. Por diseño, el verificador interno acepta únicamente los modos SourceRead y TargetRead que produce este generador; rechaza explícitamente otros modos BPS en lugar de interpretarlos mal.

## Requisitos antes de distribuir

- La ROM base debe ser una copia legítima y coincidir exactamente con la versión para la que se construyó el proyecto.
- La ROM objetivo debe ser el resultado real de una compilación de Infinite Regions, no el binario original sin modificar de upstream.
- Verificar el CRC/SHA de origen con una referencia fiable y aplicar el BPS a una copia limpia de la base.
- Probar el resultado en emuladores GBA y hardware compatible.
- No subir ni distribuir las ROM de origen o destino. El artefacto distribuible es únicamente el parche, sujeto a revisión de licencias de los recursos incluidos.

El generador y su verificador de ida y vuelta se prueban con casos sintéticos. **Esto no significa que ya exista un parche BPS de Infinite Regions**: todavía falta una compilación modificada y una ROM base compatible verificada.
