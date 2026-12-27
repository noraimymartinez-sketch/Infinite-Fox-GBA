# Auditoría de integración del motor

## Resultado de la revisión del repositorio

La rama principal de Infinite-Fox-GBA contiene carpetas `data/`, `docs/`, `tests/`, `tools/` y `.github/`, pero no contiene un árbol de código fuente del motor (`src/`) ni una copia de pokeemerald-expansion. El README documenta una revisión upstream prevista, pero una referencia fijada no equivale a tener el código fuente incorporado ni compilado.

## Decisión técnica

No se han creado parches C especulativos ni se han inventado nombres de funciones, estructuras o constantes de objetos. Para integrar Mega Evolución de forma real se necesita revisar en la revisión fijada:
- el registro de especies y formas;
- el catálogo de objetos y los objetos equipables;
- la comprobación de objetos/compatibilidad durante el turno;
- el flujo de selección de acciones y el cambio de forma;
- la carga de estadísticas, habilidad, tipos y sprites;
- los datos de entrenadores y la persistencia de banderas/objetos.

## Próximo punto de integración

El catálogo `data/systems/mega-stone-catalog.json` establece una relación verificable entre las 30 megaformas originales de la oleada 3 y sus piedras. Los IDs son claves de diseño y no constantes ITEM_ del motor. El validador impide que se confundan con IDs ya implementados.

## Criterio para declarar integración

Una función solo podrá marcarse como integrada cuando existan cambios en el código fuente upstream, compilación reproducible, pruebas de combate/guardado y una ROM de desarrollo resultante. Los validadores actuales comprueban datos de diseño; no demuestran funcionamiento dentro del juego.
