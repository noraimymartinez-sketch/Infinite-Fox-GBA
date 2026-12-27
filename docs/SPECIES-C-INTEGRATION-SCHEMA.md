# Esquema de integración de especies en pokeemerald-expansion

Este documento registra el contrato de integración comprobado en el código upstream fijado por el proyecto. Es una guía de implementación; no afirma que las especies de Infinite Regions ya estén registradas en C.

## Fuentes verificadas

- Repositorio: `rh-hideout/pokeemerald-expansion`
- Commit fijado: `2821e2c716f1052d1b58e3e8180cd43a30b8b103`
- Constantes: `include/constants/species.h`
- Registro: `src/data/pokemon/species_info.h`
- Registros por familias: `src/data/pokemon/species_info/gen_1_families.h` (y archivos equivalentes por generación)
- Tablas de formas: `src/data/pokemon/form_species_tables.h`
- Cambios de forma: `src/data/pokemon/form_change_tables.h`

## Hallazgos estructurales

1. Las especies se declaran en el enum `Species` de `species.h`. El encabezado termina el bloque upstream con `SPECIES_GLIMMORA_MEGA = 1572`, define `SPECIES_CUSTOM_START` como alias de ese último ID y deja el espacio hasta `SPECIES_CUSTOM_END` para especies personalizadas. Por tanto, no se debe insertar una segunda constante de inicio ni asumir que 1572 está libre.
2. `gSpeciesInfo[]` se define en `species_info.h`, que incluye los archivos de datos por familias. Una entrada requiere, como mínimo, estadísticas base, tipos, captura/experiencia, habilidades, datos de Pokédex, referencias gráficas y conjuntos de aprendizaje coherentes.
3. Una forma que deba seleccionarse como especie independiente también necesita su entrada de `SpeciesInfo`; añadir solamente un ID al enum no crea una especie utilizable.
4. Las formas pertenecientes a una familia se enumeran en `form_species_tables.h` mediante tablas terminadas en `FORM_SPECIES_END`. Las transformaciones de combate se describen por separado en `form_change_tables.h` con entradas de cambio y terminadores.
5. Los Mega oficiales y las formas regionales que ya existen upstream deben reutilizarse cuando coincidan exactamente con el concepto; no deben duplicarse como IDs propios sin motivo.

## Secuencia obligatoria antes de generar el parche C

- Revalidar el mapa de símbolos contra el encabezado del commit fijado, no contra una rama móvil.
- Separar especies convergentes genuinamente nuevas de formas de especies existentes.
- Para cada forma regional, decidir si requiere ID propio o puede representarse mediante el sistema de formas de la familia.
- Para cada Mega, confirmar que no existe ya una forma oficial equivalente y asignar el objeto/ítem y cambio de forma correspondiente.
- Completar registros de estadísticas, habilidades válidas, movimientos, datos dex y referencias gráficas.
- Añadir las formas a sus tablas de familia y sus tablas de cambio cuando corresponda.
- Compilar el motor y ejecutar validaciones de IDs, referencias gráficas, learnsets y evolución.
- Probar captura, evolución, cambio de forma, combate, fin de combate y guardado en una ROM de prueba.

## Estado

- Contrato de datos y rutas upstream: inspeccionados.
- Registro C de Infinite Regions: pendiente.
- Tablas C de formas y cambios: pendientes.
- Sprites finales y referencias gráficas: pendientes.
- Compilación de la base upstream: en verificación mediante GitHub Actions.
- ROM modificada y parche BPS: no generados.

No se debe considerar la asignación preliminar de 131 IDs como definitiva hasta terminar la clasificación de formas y verificarla mediante una compilación real.
