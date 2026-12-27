# Propuesta de asignación de IDs personalizados

El archivo data/project/custom-species-id-allocation.json reserva de forma determinista los IDs que necesitaría la primera integración completa de formas propias, basándose en el commit upstream fijado.

## Propuesta

El último ID upstream de especie en el commit fijado es 1572 (SPECIES_GLIMMORA_MEGA). Se propone:

| Grupo | Cantidad |
|---|---:|
| Especies propias | 31 |
| Formas regionales | 30 |
| Formas de despertar | 17 |
| Mega formas propias | 53 |
| **Total** | **131** |

- Primer ID propuesto: 1573.
- Último ID propuesto: 1703.
- Valor que quedaría para SPECIES_CUSTOM_END: 1704.

Se verificó que los 131 símbolos propuestos no colisionan con los 1671 símbolos de especie presentes en el encabezado upstream consultado.

## Qué significa y qué no significa

Esta es una propuesta de planificación, no una modificación de include/constants/species.h. No debe tratarse como una ROM compilable ni como IDs ya registrados. Antes de aplicar la asignación hay que revisar si todas las formas especiales requieren una entrada de especie separada, adaptar el registro SpeciesInfo, enlazar tablas de forma/cambio de forma y compilar el motor.

El script tools/build_custom_species_id_allocation.py permite reconstruir la propuesta desde los catálogos y verificar que el archivo no quede desactualizado.
