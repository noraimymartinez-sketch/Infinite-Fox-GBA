# Contrato de integración de formas

## Objetivo

Preparar las 30 formas regionales y 20 convergentes del proyecto para su registro correcto en `pokeemerald-expansion`, sin simular que los datos de diseño ya son código de motor.

## Cómo se resuelven los datos regionales

Las formas regionales se registrarán como especies de motor independientes. Para evitar duplicar estadísticas y habilidades innecesariamente, el contrato actual indica que ambas se copian de la especie base al generar cada entrada `SpeciesInfo`. Esto es una política de generación de datos, no una supuesta herencia dinámica del motor.

- Si la forma tiene `types`, se usan esos tipos.
- Si no tiene `types`, se copian los tipos de la especie base.
- Estadísticas base y habilidades se copian de la especie base hasta que se apruebe un ajuste específico.

## Formas convergentes

Cada convergente ya tiene su propio registro en `data/pokedex/species.json`; ese registro proporciona nombre, tipos, estadísticas y habilidades. La integración aún debe asignar su constante de especie y conectarla con `gSpeciesInfo`.

## Correspondencia con pokeemerald-expansion

El tutorial oficial de especies describe el registro de constantes, `SpeciesInfo`, tablas de especies de formas y tablas de cambio de forma. El proyecto registra esos puntos en `data/project/form-engine-bindings.json`. No se asignan IDs `SPECIES_*` ni se escriben tablas C hasta disponer del checkout verificable del motor y comprobar que los IDs están libres.

Referencia técnica: https://github.com/rh-hideout/pokeemerald-expansion/blob/master/docs/tutorials/how_to_new_pokemon.md

## Bloqueos que siguen abiertos

1. No hay constantes de especie asignadas para estas formas en el código C del proyecto.
2. No se han generado registros `SpeciesInfo` ni tablas de formas/cambio de forma.
3. Existe un paquete de 80 conceptos gráficos (160 PNG y 80 paletas RGB555) generado por CI, pero no son ilustraciones finales, no contienen animaciones y aún no están instalados en el árbol `graphics/pokemon/` del motor.
4. No se han escrito pruebas de batalla dentro del motor para estas formas.
5. El repositorio todavía no contiene una ROM compilada ni un parche BPS.

La auditoría de preparación verifica que el contrato de datos sea completo, pero mantiene todas las formas en estado `design_only`.
