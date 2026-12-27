# Auditoría de preparación de SpeciesInfo en C

**Fecha:** 2026-12-27  
**Base técnica examinada:** `pokeemerald-expansion`, rama de referencia examinada para contrastar el esquema de `SpeciesInfo`. Esta auditoría es de datos; no modifica ni compila el motor.

## Resultado del inventario

- El catálogo `data/pokedex/species.json` contiene **49 registros**.
- Los 49 registros tienen los campos mínimos de identidad, nombre, tipos, habilidades y las seis estadísticas base.
- Ninguno tiene estadísticas incompletas y no se encontraron IDs de Pokédex duplicados.
- El catálogo de habilidades contiene **59** entradas; el de movimientos contiene **17**.
- Se encontraron **32 habilidades distintas** usadas por las especies.
- De esas habilidades, **25 ya tienen símbolo en el encabezado de habilidades del motor** y **7 son nuevas para el proyecto**: `moonlight_guard`, `colossus_engine`, `solar_lance`, `lunar_eclipse`, `life_sanctuary`, `dusk_reaper` y `astral_dream`.
- Hay **14 habilidades oficiales** usadas por especies que no están duplicadas en el catálogo propio del proyecto. Esto no impide usar sus símbolos upstream, pero debe quedar explícito en las validaciones de integración.
- **14 especies carecen de `description_es`** en el catálogo. Es un dato de Pokédex pendiente, no un bloqueo para compilar el struct por sí solo.

## Bloqueos para generar registros C fiables

1. **Metadatos de especie incompletos.** El catálogo propio no contiene de forma uniforme los datos que exige `SpeciesInfo`: ratio de captura, rendimiento de experiencia, EV yield, ratio de género, ciclos de huevo, amistad, curva de crecimiento, grupos huevo, categoría, altura/peso, color corporal, cry y parámetros de escala/desplazamiento.
2. **Gráficos inexistentes o no vinculados.** No hay referencias verificadas a front/back sprites, paletas, iconos, footprints, animaciones ni recursos de overworld finales para estas especies.
3. **Learnsets sin especificar.** Los 17 movimientos del catálogo no constituyen learnsets por especie. No se debe asignar movimientos al azar para completar punteros C.
4. **Siete habilidades personalizadas sin integración de motor.** Están descritas en el catálogo, pero necesitan símbolos C, definición de comportamiento, registro en el motor y pruebas de batalla.
5. **Tipos y movimientos personalizados requieren correspondencia exacta.** Hay que validar cada símbolo contra los enums reales de la revisión upstream fijada antes de generar inicializadores.
6. **Formas y evoluciones.** Los registros de forma requieren tablas de cambio y evolución válidas, además de sus sprites y condiciones; los IDs propuestos no bastan.

## Próximo orden de trabajo

1. Completar un manifiesto de metadatos para las 31 especies base personalizadas, con valores revisados y fuente/decisión documentada.
2. Resolver las siete habilidades nuevas y separar las habilidades oficiales del catálogo propio.
3. Crear learnsets explícitos por especie usando solo movimientos existentes o movimientos nuevos que también tengan implementación C.
4. Producir sprites, paletas, iconos y animaciones finales, y convertirlos al formato esperado por el motor.
5. Generar los inicializadores `SpeciesInfo` y compilar el checkout modificado.
6. Integrar y probar tablas de formas, evoluciones, Pokédex y encuentros en emulador.

## Estado honesto

Esta auditoría no representa integración C. No se añadieron entradas a `gSpeciesInfo`, no se cambió `include/constants/species.h`, no se generó una ROM modificada y no existe un parche BPS jugable. La asignación de 131 IDs sigue siendo una propuesta de planificación. La compilación upstream de referencia tampoco equivale a compilar Infinite Regions.
