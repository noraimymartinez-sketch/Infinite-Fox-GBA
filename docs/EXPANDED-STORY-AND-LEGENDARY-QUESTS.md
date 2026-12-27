# Historia ampliada y expediciones legendarias

Estado: diseño de contenido; no integrado todavía en el motor.

## Objetivos principales

El diario pasa a contener 19 objetivos principales. El arco de Kanto incorpora **El proyecto Mewtwo** entre la investigación del Team Rocket y la Liga. Mewtwo es el único Pokémon legendario de esta expansión incluido directamente en la historia principal. El encuentro narrativo es obligatorio para cerrar el arco, pero capturarlo no debe bloquear la progresión.

Se añaden además objetivos principales para el archivo de las Islas Sete, los ecos posteriores a las crisis de Johto y Hoenn, la frontera interregional, el atlas legendario y el circuito final de campeones.

La frontera interregional requiere completar los arcos principales de las tres regiones y la investigación de las Islas Sete. El atlas legendario abre expediciones opcionales, sin convertir la captura de legendarios en requisito para terminar la historia.

## Expediciones legendarias postgame

Se añaden veinte misiones independientes:
- Kanto: Articuno, Zapdos, Moltres y Mew.
- Johto: Lugia, Ho-Oh, Raikou, Entei, Suicune y Celebi.
- Hoenn: Regirock, Regice, Registeel, Latias, Latios, Jirachi, Deoxys, Groudon, Kyogre y Rayquaza.

Cada misión contiene dos objetivos, una localización temática, un encuentro/recompensa con el Pokémon correspondiente y objetos adicionales. Todas requieren main_postgame_legendary_atlas, son opcionales y no repetibles.

Mewtwo no tiene misión secundaria: está registrado exclusivamente en main_kanto_mewtwo_project.

## Validación y límites

El validador tools/validate_legendary_expeditions.py comprueba que Mewtwo permanezca en la historia principal, que no aparezca en misiones secundarias, y que existan las veinte expediciones con su recompensa y requisito postgame. El workflow project-data-check.yml ejecuta este validador.

Los nombres de localizaciones, eventos, encuentros y recompensas son contratos de diseño. Todavía deben crearse los mapas, NPC, diálogos, scripts, equipos, datos de encuentro, sprites, objetos funcionales y persistencia en el motor GBA. No se afirma que estas misiones ya puedan jugarse.
