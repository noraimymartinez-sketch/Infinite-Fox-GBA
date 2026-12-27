# Resolución de especies contra pokeemerald-expansion

## Fuente consultada

El mapa de data/project/upstream-species-symbol-map.json se ha contrastado con include/constants/species.h del commit:

2821e2c716f1052d1b58e3e8180cd43a30b8b103

Fuente: https://github.com/rh-hideout/pokeemerald-expansion/blob/2821e2c716f1052d1b58e3e8180cd43a30b8b103/include/constants/species.h

## Resultados

- Las 30 formas regionales resuelven a un símbolo e ID de especie base existentes.
- Las 20 formas convergentes tienen registros propios del proyecto; requieren sus propias constantes de especie.
- Las 17 formas especiales resuelven su especie base en el motor o en el Pokédex propio.
- Mega Mossling y el Wyrm del Horizonte ya tienen registros de especie propios. Se añadió la entrada de Wyrm del Horizonte con clave ir_legendary_horizon_wyrm; su balance y diseño siguen siendo provisionales.
- De 101 Mega-registros, 99 resuelven su especie base a símbolos upstream. Los dos casos que requieren especie base propia son Mega Mossling y Mega Horizon Wyrm.
- Los 48 Mega objetivos oficiales/retornantes tienen símbolos e IDs de forma presentes en el species.h de esa revisión.
- Los 53 objetivos Mega restantes requieren constantes de forma propias del proyecto.

## Importante: los IDs no son intercambiables

Un ID de especie base (por ejemplo, SPECIES_RAICHU) no es el ID de una forma regional ni de una Mega. El mapa solo vincula las formas con sus especies base y reconoce los IDs de Mega que ya existen upstream. No reutiliza el ID base como ID de forma ni inserta registros C.

Las formas regionales propias, las especies convergentes y las Mega originales todavía necesitan:
1. asignación ordenada de nuevos IDs dentro de la región custom del motor;
2. datos completos de SpeciesInfo;
3. tablas de formas y cambios de forma;
4. gráficos y animaciones;
5. compilación y pruebas en juego.

tools/validate_upstream_species_symbol_map.py y su prueba automática comprueban que el mapa siga coincidiendo con los catálogos del proyecto. No descargan ni compilan el motor.


## Asignación de IDs propuesta

La siguiente etapa prepara 131 IDs candidatos, sin insertarlos todavía en C. Consulta [CUSTOM-SPECIES-ID-ALLOCATION.md](CUSTOM-SPECIES-ID-ALLOCATION.md) y el manifiesto [custom-species-id-allocation.json](../data/project/custom-species-id-allocation.json).
