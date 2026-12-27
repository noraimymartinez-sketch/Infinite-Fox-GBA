# Tríada del Dragón Supremo: Reshiram, Kyurem, Zekrom y Dracósmico

**Estado:** diseño y catálogos validados; todavía no integrado en el motor GBA.

## Estructura de la misión

- ID de misión: `side_legendary_dracosmico`.
- Región: Teselia (Unova).
- Desbloqueo: después de completar `main_postgame_legendary_atlas`.
- Localización final: Aguja del Origen de Teselia.
- Participantes: Reshiram (`pokemon_reshiram`), Kyurem (`pokemon_kyurem`) y Zekrom (`pokemon_zekrom`).
- Resultado único: Dracósmico (`pokemon_dracosmico`).
- Reliquia: Núcleo Dracónico (`NUCLEO_DRACONICO`).

## Secuencia narrativa y de combate

1. El jugador investiga las leyendas y recupera los sellos gemelos.
2. Supera la prueba de Reshiram y obtiene el Sello de la Verdad.
3. Supera la prueba de Zekrom y obtiene el Sello de los Ideales.
4. Encuentra a Kyurem y supera la prueba de la Cámara del Vacío.
5. En el altar, ambos sellos convergen simultáneamente sobre Kyurem. Kyurem absorbe la energía de Reshiram y Zekrom a la vez: no se crean dos formas alternativas ni se ofrece una elección de fusión.
6. Nace Dracósmico, el Dragón Supremo. El combate final activa automáticamente `awakening_dracosmico` y mantiene el despertar durante todo el combate.
7. Al completar la misión, el jugador recibe a Dracósmico con el Núcleo Dracónico equipado; la recompensa de objeto queda registrada como única.

## Datos de combate existentes

La forma de despertar utiliza tipo Dragón/Fuego, estadísticas 135/160/130/160/130/125 (PS/Ataque/Defensa/Ataque Especial/Defensa Especial/Velocidad), habilidad Núcleo Dracónico Trino y movimiento exclusivo Convergencia Dracónica. La ficha de especie base de Dracósmico y las fichas de los tres participantes están en `data/pokedex/species.json`.

Las habilidades base registradas para los participantes son Turbollama, Presión y Terravoltaje. Estas entradas de catálogo permiten resolver las referencias de especie; no equivalen por sí solas a código de batalla integrado.

## Integridad y límites

- El validador de reliquias comprueba que las tres especies participantes existan en el catálogo, que la misión apunte a los tres IDs canónicos y que la regla sea una fusión simultánea sin bifurcación.
- El plan de expediciones describe las seis fases narrativas y la recompensa.
- La misión, el evento de fusión, las animaciones, los sprites y la batalla siguen siendo diseño/datos. No hay todavía sprites GBA compilados, animación binaria, evento ejecutable ni rutina C de fusión.
- No existe una ROM modificada ni un parche BPS final generado a partir de esta misión.
