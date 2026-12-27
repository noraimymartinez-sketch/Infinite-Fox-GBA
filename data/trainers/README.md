# Arquetipos de entrenadores

El catálogo `trainer-archetypes.json` define **64 clases de entrenador originales**, con ocho arquetipos distintos para cada una de las ocho regiones: Kanto, Johto, Hoenn, Islas Sete, Sinnoh, Teselia, Kalos y Alola. El catálogo no tiene un límite de 24; se ampliará cuando el contenido de nuevas rutas, ciudades, misiones y expansiones lo necesite.

Cada arquetipo tiene identidad narrativa, papel táctico, objetos característicos, nivel de dificultad, condición de desbloqueo y pauta de IA. Entre los nuevos perfiles hay pescadores costeros, restauradores de fósiles, exploradores del desierto, rastreadores de selva, patrulleros de nieve, conductores de metro, pintores duelistas y exploradores de brechas.

## Distribución obligatoria por rutas

La política `route-trainer-coverage-policy.json` exige al menos dos entrenadores por ruta normal u opcional, distribuidos en sectores diferentes. Las zonas cuyo acceso sea exclusivamente por misión quedan exentas de entrenadores normales de ruta; allí solo habrá personajes o combates especiales si la misión los justifica.

La política es una regla de diseño verificable. Todavía falta inventariar todas las rutas reales, asignar coordenadas y conectar equipos, IA, diálogos y recompensas con mapas y scripts del motor.

## Regla de equidad

Ningún entrenador puede usar Mega Evolución, movimientos Z, Dynamax, Gigamax o Teracristalización antes de que el jugador haya desbloqueado la mecánica correspondiente. También debe disponer de un Pokémon y objeto compatibles. Los equipos aumentan de complejidad con el progreso regional y el modo de dificultad.

**Estado:** catálogo y política de diseño. Los sprites generados son conceptos provisionales; las clases, equipos, IA, diálogos y encuentros todavía necesitan integración en el motor.
