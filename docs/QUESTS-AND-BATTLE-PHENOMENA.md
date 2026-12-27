# Diario de misiones y fenómenos de combate

## Diario de aventuras

El menú propuesto contiene tres apartados: objetivos de la historia principal, misiones secundarias y misiones completadas. Cada entrada muestra región, ubicación, requisitos, objetivos parciales, estado y recompensas. Las cadenas secundarias nunca deben bloquear la campaña.

La historia principal ahora incluye objetivos para Kanto, el conflicto del Equipo Rocket, la Liga, la investigación de los guardianes de Johto, la crisis de Hoenn y un arco interregional de campeones.

Las misiones secundarias se amplían con investigaciones, exploración, conservación, desafíos de combate y misterios legendarios. Sus recompensas incluyen formas regionales, especies convergentes, legendarios regionales/convergentes y megapiedras. Las recompensas de Pokémon y megapiedras son opcionales, únicas por partida y no necesarias para terminar la historia.

Los IDs de especies y formas originales son reservas de diseño. Antes de entregar estas recompensas deberán existir entradas completas en los catálogos, con estadísticas, tipos, habilidades, movimientos, gráficos y validación de referencias.

## Megaevoluciones oficiales de Legends: Z-A

El registro diferencia las formas oficiales de las originales del proyecto. Incluye 26 megaevoluciones del juego base y 21 entradas de Mega Dimension, con las variantes X/Y/Z y las formas alternativas de Tatsugiri y Magearna registradas por separado cuando corresponde.

Las megaevoluciones oficiales registradas son:
- Juego base: Mega Clefable, Victreebel, Starmie, Dragonite, Meganium, Feraligatr, Skarmory, Froslass, Emboar, Excadrill, Scolipede, Scrafty, Eelektross, Chandelure, Chesnaught, Delphox, Greninja, Pyroar, Floette, Malamar, Barbaracle, Dragalge, Hawlucha, Zygarde, Drampa y Falinks.
- Mega Dimension: Mega Raichu X/Y, Chimecho, Absol Z, Staraptor, Garchomp Z, Lucario Z, Heatran, Darkrai, Golurk, Meowstic, Crabominable, Magearna (incluida la variante de color original), Zeraora, Scovillain, Glimmora, Tatsugiri (Curly/Droopy/Stretchy) y Baxcalibur.

Fuentes de comprobación:
- [Anuncio oficial de Mega Chesnaught, Delphox y Greninja](https://legends.pokemon.com/en-us/news/mega-stones)
- [Listado de nuevas megaevoluciones del juego base](https://www.serebii.net/legendsz-a/megaevolutions.shtml)
- [Listado de Mega Dimension](https://www.serebii.net/legendsz-a/dlc-megaevolutions.shtml)

Las formas se registran como identidades de diseño para adaptación; no se copian sprites, ilustraciones, código ni recursos del juego original. Deben construirse o conseguirse recursos con autorización adecuada.

## Megaevoluciones originales de Infinite Regions

Se conservan propuestas originales para Noctowl, la especie convergente Mossling y el legendario Horizon Wyrm. Mega Venusaur se marca como forma oficial que regresa, no como una nueva mega creada por Infinite Regions.

## Otros fenómenos de combate

Se documentan movimientos Z, Dynamax, Gigamax y Teracristalización. La propuesta limita a un fenómeno principal por combate de entrenador y evita apilar transformaciones en un mismo Pokémon. Los desbloqueos se distribuyen por regiones y postgame.

Dynamax/Gigamax y Teracristalización son especialmente grandes para el motor GBA: requieren definir cómo representar el cambio de PS/tamaño, movimientos especiales, tipos temporales y duración sin romper estructuras ni guardados. Se deben implementar por fases y probarse contra el límite de memoria y las rutinas de batalla.

## Estado de integración

Todo lo añadido en esta fase es diseño JSON, validadores y pruebas Python. No crea pantallas, misiones, recompensas ni transformaciones dentro de una ROM. Las entradas oficiales requieren todavía datos de forma, megapiedras, estadísticas, habilidades, gráficos y código de batalla compatibles con el motor. El workflow comprueba la coherencia de los contratos, no su ejecución en un emulador.


## Islas Sete (Sevii Islands)

Las Islas Sete son una región postgame propia, desbloqueada después de la Liga de Kanto. La campaña secundaria incluye Isla 1 (faro), Isla 2 (mercado y artesanos), Isla 3 (bosque), Isla 4 (caverna helada), Isla 5 (prado y pilares), Isla 6 (ruinas y cámaras), Isla 7 (valle antiguo y almacenes), además de Cueva Punteada, Bosque Baya, Laberinto Acuático, Torre de Entrenadores y el centro de comunicaciones. Una segunda trama investiga los restos del Team Rocket.

Se añaden 19 misiones secundarias específicas de las Islas Sete y 6 desafíos de megaevolución adicionales en Kanto, Johto y Hoenn. Cada misión tiene objetivos y una recompensa explícita; las megapiedras son recompensas opcionales únicas. Las localizaciones son claves de diseño que deberán enlazarse con mapas reales durante la integración.

## Nuevas megaevoluciones originales

Se añaden 12 propuestas originales: Mega Ninetales, Mega Butterfree, Mega Marowak, Mega Aerodactyl (variante de proyecto), Mega Arbok, Mega Pinsir (variante de proyecto), Mega Tauros, Mega Kingdra, Mega Flygon, Mega Milotic, Mega Vileplume y Mega Donphan. Son conceptos originales de Infinite Regions, no megaevoluciones oficiales anunciadas. Sus estadísticas, habilidades, movimientos, sprites y balance siguen pendientes.


## Segunda expansión de misiones, formas y rivales

Se incorporan 16 misiones secundarias adicionales en Kanto, Johto, Hoenn, Islas Sete y el arco interregional. Incluyen investigaciones de hábitats, conservación, desafíos de megapiedras y una prueba de Teracristalización. Todas tienen objetivos y recompensas explícitas; los Pokémon y objetos especiales son recompensas opcionales.

Se añaden ocho propuestas de megaevolución originales: Mega Gardevoir (variante Infinite Regions), Mega Rapidash, Mega Umbreon, Mega Lapras, Mega Dragonite (variante del proyecto), Mega Machamp, Mega Jolteon y Mega Flygon Tormenta. Las variantes de especies que ya poseen una mega deben tener piedra, identidad visual y datos de combate separados.

El catálogo suma diez formas regionales originales de Kanto, Johto, Hoenn e Islas Sete. Se incorporan ocho especies convergentes: Solbloom, Wispine, Coralisk, Tideclaw, Lunale, BrasaTopo, Nubarraya y Mossling. Sus datos son una primera propuesta y requieren equilibrio, movimientos, habilidades y recursos gráficos.

### Rivales y mecánicas desbloqueables

El contrato rival-mechanics-progression.json establece que los rivales solo usan una mecánica después de que el jugador active su evento de desbloqueo. La Megaevolución aparece en revanchas de Kanto; los movimientos Z en Johto; Dynamax y Gigamax en arenas e investigaciones de Hoenn; y la Teracristalización en el postgame interregional. Los jefes y campeones pueden usarlas con más frecuencia que los entrenadores normales, pero todos respetan el límite de una mecánica principal por combate. La IA debe elegir el momento por estrategia, no por automatismo.

Todo sigue en estado de diseño: no implica que las formas, recompensas o rivales estén activos dentro de una ROM.
