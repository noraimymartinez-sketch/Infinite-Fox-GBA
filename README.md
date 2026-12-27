# Pokémon Infinite Regions

Proyecto de ROM hack para Pokémon Emerald USA Rev 1.

## Objetivo

Crear una aventura Pokémon en español con Kanto como región principal y Johto y Hoenn como contenido posterior, incorporando especies de distintas generaciones y sistemas de juego ampliados.

## Especificación inicial

- **Base prevista:** Pokémon Emerald USA Rev 1.
- **Idioma:** español completo (textos, menús y documentación del proyecto).
- **Región principal:** Kanto, sustituyendo la estructura de Hoenn.
- **Contenido posterior:** Johto y Hoenn.
- **Pokémon:** especies de todas las generaciones, sujeto a compatibilidad técnica y derechos de uso.
- **Inspiración de diseño:** opciones de dificultad, profundidad estratégica y calidad de vida inspiradas en proyectos como Pokémon Elite Redux, sin copiar código ni recursos protegidos sin autorización.
- **IV:** los Pokémon tendrán IV perfectos según las reglas del proyecto.
- **EV:** el diseño solicitado permite hasta 252 EV en tres estadísticas (756 en total); requiere implementar y probar los cambios tanto para Pokémon del jugador como para entrenadores rivales.
- **Contenido adicional:** formas regionales, especies convergentes, habilidades y movimientos nuevos, y personajes/contenido inspirado en el anime, sujeto a permisos y sustituciones originales cuando sea necesario.

## Base técnica propuesta

Se evaluará **pokeemerald-expansion** como base de código de desarrollo. Esta base no es una ROM terminada y su integración, adaptación y compilación son tareas pendientes.

## Estado real

El repositorio contiene configuración, catálogos/esquemas, validadores, pruebas, prototipos de reglas y documentación técnica. La auditoría del upstream encontró 417 entradas de mapas FRLG agrupadas en 41 grupos, pero su compatibilidad con la compilación Emerald todavía debe demostrarse. Todavía no contiene una ROM compilada, un parche BPS ni una integración funcional de Kanto/Johto/Hoenn en el motor.

El orden previsto de los ocho gimnasios de Kanto y los requisitos de acceso a la Liga están documentados como borrador en [kanto-route-plan.json](data/regions/kanto-route-plan.json); un validador y pruebas automáticas comprueban la coherencia de esas puertas, sin afirmar que ya existan dentro del juego.\n\nConsulta [IMPLEMENTATION-STATUS.md](docs/IMPLEMENTATION-STATUS.md) para el estado por función, [KANTO-ASSET-AUDIT.md](docs/KANTO-ASSET-AUDIT.md) para los recursos de Kanto encontrados, [MAP-INTEGRATION-PLAN.md](docs/MAP-INTEGRATION-PLAN.md) para el plan técnico de integración y [UPSTREAM-BUILD-REQUIREMENTS.md](docs/UPSTREAM-BUILD-REQUIREMENTS.md) para preparar la compilación.

## Hoja de ruta

1. Preparar el entorno de compilación y verificar la revisión de la ROM base.
2. Incorporar y fijar una versión compatible de la base de código.
3. Configurar idioma, regiones, mapas, historia y progresión.
4. Implementar y probar las reglas de IV/EV y los sistemas de batalla.
5. Integrar especies, movimientos, habilidades, formas y entrenadores.
6. Añadir contenido narrativo original y revisar permisos de los recursos.
7. Compilar y probar una ROM de desarrollo.
8. Generar un parche BPS que distribuya únicamente las diferencias, para aplicarlo sobre una copia legal de la ROM base.

## Compilación y distribución

No se incluirán ROM comerciales ni archivos de juego con copyright en este repositorio. El parche final, cuando exista y haya sido probado, se distribuirá por separado y requerirá que cada usuario aporte su propia copia legal y compatible de la ROM base.

## Nota sobre el nombre del repositorio

El repositorio conserva el nombre **Infinite-Fox-GBA** elegido anteriormente. El contenido de este README documenta el proyecto **Pokémon Infinite Regions** solicitado en la conversación.