# Fragmento C propuesto para IDs personalizados

El archivo `data/project/species-custom-enum.proposal.inc` se genera desde `data/project/custom-species-id-allocation.json` mediante `tools/render_custom_species_enum.py`.

## Qué contiene

- 31 registros de especies originales/convergentes que requieren ID propio.
- 30 formas regionales.
- 17 formas de despertar.
- 53 formas Mega personalizadas.
- IDs consecutivos 1573–1703 y marcador final 1704, tomando como base el último ID upstream 1572.

Los sufijos de los símbolos se normalizan para evitar nombres redundantes como `_IR_IR`.

## Cómo verificar

```sh
python tools/build_custom_species_id_allocation.py --check
python tools/render_custom_species_enum.py --check
python -m unittest discover -s tests -p 'test_custom_species_id_allocation.py' -v
python -m unittest discover -s tests -p 'test_render_custom_species_enum.py' -v
```

Para regenerar el fragmento de revisión:

```sh
python tools/build_custom_species_id_allocation.py --write
python tools/render_custom_species_enum.py --write
```

## Advertencia de integración

El archivo `.proposal.inc` es deliberadamente independiente y no está incluido en ningún archivo C del motor. No se debe copiar al enum hasta completar las entradas correspondientes de `SpeciesInfo`, los learnsets, los gráficos y las tablas de formas/cambios. La existencia de este fragmento no convierte las especies en utilizables ni demuestra que el motor modificado compile.
