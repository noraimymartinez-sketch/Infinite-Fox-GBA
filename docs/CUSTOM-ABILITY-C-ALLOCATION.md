# Propuesta de IDs C y registros AbilityInfo

La auditoría del enum upstream fijado encontró que la última habilidad es `ABILITY_SPECIAL_ORDER = 320` y que `ABILITIES_COUNT_GEN9` ocupa el siguiente valor. Por eso se reserva, solo como propuesta, el rango 321–327 para las siete habilidades personalizadas usadas actualmente por especies del proyecto.

## Fragmentos generados

- `data/project/abilities-custom-enum.proposal.inc`: símbolos e IDs.
- `data/project/abilities-custom-info.proposal.inc`: nombres y descripciones en español y valor provisional de IA.

Los fragmentos son material de revisión y **no están incluidos por el motor**. Los ratings de IA son valores provisionales. Los handlers de batalla siguen sin existir. No debe modificarse el enum upstream hasta que los efectos estén aprobados, implementados y probados.

## Regenerar y comprobar

```sh
python tools/render_custom_ability_engine_proposals.py --write
python tools/render_custom_ability_engine_proposals.py --check
python -m unittest discover -s tests -p 'test_custom_ability_engine_allocation.py' -v
```

## Siguiente bloqueo técnico

Después de aprobar el balance, añadir los símbolos al enum, agregar registros a `gAbilitiesInfo`, implementar cada handler en los hooks de batalla correspondientes y crear pruebas de combate. Este paquete solo comprueba que la asignación propuesta es coherente y reproducible.
