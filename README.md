# Pokémon Infinite Regions

Proyecto de ROM hack para Pokémon Emerald USA Rev 1.

## Objetivo

Crear una aventura Pokémon en español que conecte Kanto, Johto, Hoenn, las Islas Sete, Sinnoh, Teselia, Kalos y Alola en una sola campaña, incorporando especies de distintas generaciones y sistemas de juego ampliados.

## Especificación inicial

- **Base prevista:** Pokémon Emerald USA Rev 1.
- **Idioma:** español completo (textos, menús y documentación del proyecto).
- **Región principal:** Kanto, sustituyendo la estructura de Hoenn.
- **Contenido posterior previsto:** Islas Sete, Johto, Hoenn, Sinnoh, Teselia, Kalos y Alola.
- **Pokémon:** especies de todas las generaciones, sujeto a compatibilidad técnica y derechos de uso.
- **Inspiración de diseño:** opciones de dificultad, profundidad estratégica y calidad de vida inspiradas en proyectos como Pokémon Elite Redux, sin copiar código ni recursos protegidos sin autorización.
- **IV:** los Pokémon tendrán IV perfectos según las reglas del proyecto.
- **EV:** máximo de 252 EV por estadística y 510 EV totales por Pokémon; requiere implementar y probar las reglas tanto para Pokémon del jugador como para entrenadores rivales.
- **Contenido adicional:** formas regionales, especies convergentes, habilidades y movimientos nuevos, y personajes/contenido inspirado en el anime, sujeto a permisos y sustituciones originales cuando sea necesario.

## Base técnica propuesta

La base de desarrollo es **pokeemerald-expansion** fijada al commit 2055c608d21511b5937f73c437a899497ea6ff08. La serie beta aplica parches originales sobre un checkout externo; no se modifica ni se distribuye una ROM comercial.

## Estado real

El repositorio contiene configuración, catálogos, validadores, pruebas y una primera serie de parches del motor Emerald. La beta inicial incorpora el registro de ocho regiones, estado regional persistente en SaveBlock3 con migración versionada, guía de viajes con Kanto como único destino desbloqueado, Pueblo Paleta, Ruta 1, Ciudad Verde, laboratorio del Profesor Lirio y selección de Bulbasaur, Charmander o Squirtle, además de dos entrenadores. Los mapas usan layouts Emerald temporales (Littleroot Town, Route 104 y Oldale Town); faltan los gráficos y layouts Kanto definitivos. El harness C y la compilación de la serie están pendientes de confirmación CI; las pruebas en emulador siguen pendientes; todavía no existe una ROM modificada ni un BPS distribuible, y las ocho regiones completas no están integradas.

El orden previsto de los ocho gimnasios de Kanto, Johto y Hoenn está documentado en planes de ruta. La campaña conectada de las ocho regiones está descrita en [eight-region-campaign-plan.json](data/regions/eight-region-campaign-plan.json) y [progression-plan.json](data/regions/progression-plan.json). Los planes y validadores comprueban coherencia de datos, no crean mapas ni eventos jugables.

El diario de diseño contiene 47 objetivos principales y 191 misiones secundarias con recompensas, repartidas entre las ocho regiones. El catálogo añade ahora 30 formas regionales y 20 especies convergentes propuestas, además de 30 megaevoluciones originales nuevas (todas en estado de diseño, pendientes de integración y recursos gráficos). Se añadió un inventario visual GBA para 80 conjuntos de formas: 50 regionales/convergentes y 30 Mega, cada uno con sprite frontal, trasero, paleta y secuencia de animación previstos; se generó un primer paquete conceptual descargable con 160 PNG indexados y 80 paletas RGB555; el arte final y su integración en el motor siguen pendientes. Se añadió un prototipo Python para comprobar elegibilidad de megaevolución, piedra compatible, límite de una transformación por combate y aplicación de estadísticas, sin conexión todavía al motor GBA. También se incorporó un catálogo verificable para las 30 megapiedras de la oleada 3, con fuentes regionales y un intercambio final para completar las faltantes. El repositorio incluye seis parches beta para el motor Emerald: registro de ocho regiones, progreso persistente en SaveBlock3 con migración versionada, API de viajes y especial de guía regional, equipos de Tomás y Miguel, Pueblo Paleta y Ruta 1, Ciudad Verde, laboratorio del Profesor Lirio con elección entre Bulbasaur/Charmander/Squirtle, y compatibilidad de mapjson. Los mapas y el laboratorio usan layouts Emerald temporales. El harness C de guardado y la compilación de los seis parches deben pasar CI; las transiciones y combates todavía requieren pruebas en emulador. El catálogo de entrenadores incluye 24 arquetipos originales (tres por región), con estilos tácticos distintos y una regla que impide usar mecánicas de combate antes de que el jugador las desbloquee. Consulta [el diario de misiones](data/systems/quest-journal.json) y [los arquetipos de entrenadores](data/trainers/trainer-archetypes.json).

Consulta [la lista de pruebas manuales en emulador](docs/BETA-EMULATOR-QA.md) y [IMPLEMENTATION-STATUS.md](docs/IMPLEMENTATION-STATUS.md) para el estado por función, [KANTO-ASSET-AUDIT.md](docs/KANTO-ASSET-AUDIT.md) para los recursos de Kanto encontrados, [MAP-INTEGRATION-PLAN.md](docs/MAP-INTEGRATION-PLAN.md) para el plan técnico de integración y [UPSTREAM-BUILD-REQUIREMENTS.md](docs/UPSTREAM-BUILD-REQUIREMENTS.md) para preparar la compilación.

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

## Seguimiento de integración del motor

El mapa `data/project/engine-integration-map.json` registra los puntos de extensión del motor para las 30 nuevas megaformas y las 50 formas regionales/convergentes. El validador correspondiente se ejecuta en CI. El mapa mantiene todas estas formas marcadas como no integradas hasta que existan registros C, gráficos GBA y pruebas reales. El script `tools/audit_upstream_source.py` comprueba el commit, los archivos y los símbolos clave de Mega Evolución en un checkout local; el workflow `Upstream source audit` repite esa auditoría con el SHA upstream fijado. Esta auditoría no equivale a compilar ni a integrar contenido jugable. El workflow [Generate GBA concept sprites](https://github.com/noraimymartinez-sketch/Infinite-Fox-GBA/actions/runs/52112262954) produce un paquete provisional de 160 PNG indexados y 80 paletas RGB555; los diseños no son arte final. El nuevo informe `tools/audit_form_engine_readiness.py` verifica las políticas de datos de las 30 formas regionales, las 20 especies convergentes y las 30 Mega Evoluciones, y señala que los 80 conjuntos tienen arte conceptual de prueba, pero aún no están integrados como recursos finales. El contrato de enlace `data/project/form-engine-bindings.json` y su especificación en [FORM-ENGINE-BINDING-SPEC.md](docs/FORM-ENGINE-BINDING-SPEC.md) documentan cómo preparar las entradas `SpeciesInfo` y tablas de formas sin inventar IDs de especie ni afirmar que existe integración C. Los cambios C se mantienen como parches revisables en `patches/beta/` y se aplican a un checkout externo y fijado de `pokeemerald-expansion` durante la compilación. La serie todavía debe superar la compilación CI antes de considerarse validada.

## Preparación técnica de especies y formas

- [Resolución de símbolos contra pokeemerald-expansion](docs/UPSTREAM-SPECIES-RESOLUTION.md)
- [Propuesta de asignación de 131 IDs personalizados](docs/CUSTOM-SPECIES-ID-ALLOCATION.md)
- [Esquema C de integración de especies y formas](docs/SPECIES-C-INTEGRATION-SCHEMA.md)
- [Fragmento C propuesto para los IDs personalizados](docs/CUSTOM-SPECIES-C-ENUM-PROPOSAL.md)
- [Manifiesto de asignación](data/project/custom-species-id-allocation.json)

Estos IDs son una propuesta de planificación; aún no están registrados en el motor C ni forman parte de una ROM compilada.
