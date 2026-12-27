# Borrador de progresión regional

**Estado:** diseño inicial. No representa mapas, eventos ni desbloqueos ya implementados en el motor.

## Estructura acordada

- **Kanto:** región principal y escenario de la aventura inicial.
- **Johto:** contenido posterior, desbloqueado al completar la Liga de Kanto.
- **Hoenn:** contenido posterior, también desbloqueado tras completar la historia principal.

## Progresión propuesta

1. Llegada a Kanto y presentación de los sistemas.
2. Primer bloque de gimnasios y exploración.
3. Segundo bloque de gimnasios y preparación para la Liga.
4. Liga Pokémon y cierre de la historia principal.
5. Desbloqueo del acceso al contenido posterior.
6. Aventura de Johto.
7. Aventura de Hoenn.

El orden de Johto antes de Hoenn es una decisión de organización del proyecto, no una limitación técnica.

## Antes de crear mapas

No se deben inventar IDs de mapas ni asumir que los mapas de Hoenn pueden reutilizarse directamente como Kanto. Primero hay que inspeccionar las tablas, límites, scripts, conexiones y recursos del motor elegido. Después se preparará una tabla de correspondencias y se implementarán los mapas por bloques pequeños.

## Pruebas obligatorias

- El jugador empieza en Kanto.
- No se puede acceder a Johto ni Hoenn antes del desbloqueo.
- Completar la Liga habilita las rutas de postgame.
- Cada transición conserva correctamente equipo, objetos, progreso y posición.
- Ningún evento obligatorio deja al jugador sin salida.
- Se completa el recorrido principal y las dos regiones posteriores en pruebas de juego.

El archivo `data/regions/progression-plan.json` contiene esta estructura en formato legible por herramientas.