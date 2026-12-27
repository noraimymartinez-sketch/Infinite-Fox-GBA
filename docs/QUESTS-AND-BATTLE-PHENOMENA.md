# Diario de misiones y fenómenos de combate

## Diario

El menú propuesto contiene tres apartados: objetivos de la historia principal, misiones secundarias y misiones completadas. Cada entrada muestra región, ubicación, requisitos, objetivos parciales, estado y recompensas. Las misiones principales y secundarias tienen cadenas de prerrequisitos independientes para que una recompensa opcional nunca bloquee la campaña.

Se han creado cuatro ejemplos de misiones secundarias:
- Kanto: investigación de una especie convergente del bosque.
- Johto: conservación que recompensa una forma regional nocturna.
- Hoenn: exploración que recompensa una especie convergente marina.
- Hoenn y postgame interregional: misiones opcionales que recompensan un legendario regional original y un legendario convergente original.

Los IDs de proyecto y de forma son reservas de diseño. Antes de crear encuentros o entregar Pokémon, deberán existir entradas completas en los catálogos de especies/formas, con estadísticas, tipos, habilidades, movimientos, sprites y validación de referencias. No se han añadido todavía esos Pokémon al motor.

## Fenómenos de combate

Se documentan Megaevolución, movimientos Z, Dynamax, Gigamax y Teracristalización. La propuesta limita a un fenómeno principal por combate de entrenador y evita apilar transformaciones en un mismo Pokémon. Los desbloqueos se distribuyen por regiones y postgame.

El registro propone dos megaevoluciones nuevas para especies existentes y dos para especies originales/convergentes. Son conceptos de diseño, no formas jugables: faltan piedras/objetos, estadísticas, habilidades, movimientos, gráficos, animaciones, efectos y código de batalla.

Dynamax/Gigamax y Teracristalización son especialmente grandes para el motor GBA: requieren definir cómo representar el cambio de PS/tamaño, movimientos especiales, tipos temporales y duración sin romper estructuras ni guardados. Se deben implementar por fases y probarse contra el límite de memoria y las rutinas de batalla.

## Estado de integración

Todo lo añadido en esta fase es diseño JSON, validadores y pruebas Python. No crea pantallas, misiones, recompensas ni transformaciones dentro de una ROM. El workflow de datos comprobará la coherencia de los contratos, no su ejecución en un emulador.
