# Requisitos de cobertura global y distribución de entrenadores

Estado: **requisito aprobado para el diseño; implementación pendiente**.
Proyecto: Pokémon Infinite Regions / Infinite Fox GBA.
Rama objetivo: `main`.

## 1. Pokédex completa

El objetivo de contenido es incorporar todas las especies Pokémon oficiales de todas las generaciones publicadas hasta el corte de contenido que se establezca para la versión del juego. La Pokédex no se considerará completa por tener únicamente una selección representativa ni por incluir solo las especies ya presentes en los datos actuales.

La cobertura debe contemplar:
- Todas las especies base oficiales, con sus evoluciones, preevoluciones y líneas evolutivas.
- Formas oficiales regionales, alternativas, de combate y otras formas reconocidas.
- Mega Evoluciones oficiales y Mega Evoluciones originales del proyecto.
- Formas Gigamax oficiales. Solo las especies que tienen una forma Gigamax oficial deben recibirla; no se debe etiquetar como Gigamax una forma Dynamax común.
- Formas regionales originales, formas convergentes originales y Mega Evoluciones regionales originales del proyecto.
- Formas originales adicionales que se aprueben en el catálogo, con identidad, tipos, estadísticas, habilidades, métodos de obtención y recursos gráficos definidos.

Cada forma debe tener identidad de especie/forma inequívoca. No se deben duplicar especies por error ni sustituir la forma base por una variante. Los datos deben registrar su procedencia como oficial u original del proyecto.

## 2. Catálogo y control de integridad

La finalización de la Pokédex requiere:
1. Un inventario maestro de especies y formas por generación.
2. Identificadores de motor únicos y estables para cada especie/forma que se implemente.
3. Datos completos compatibles con la estructura `SpeciesInfo` del motor.
4. Métodos de evolución, cambio de forma, Mega Evolución y Gigamax definidos.
5. Movimientos, habilidades, learnsets, cries, sprites, paletas, iconos y demás recursos necesarios.
6. Pruebas que detecten IDs duplicados, formas huérfanas, referencias inexistentes y especies ausentes.
7. Una auditoría de cobertura que compare el inventario del proyecto con el inventario maestro aprobado.

No se declarará completa la Pokédex hasta que la auditoría de cobertura y las comprobaciones de integración del motor pasen. Un registro JSON o una lista de IDs reservados no equivale a una especie jugable integrada.

## 3. Regiones y distribución de Pokémon

Las regiones planificadas deben tener encuentros variados y coherentes con su progresión. Cada región combinará Pokémon de distintas generaciones, formas regionales, convergentes y especies originales cuando corresponda; no se limitará a Pokémon originarios de esa región.

La distribución debe respetar:
- Progresión de historia, nivel y dificultad.
- Hábitat, clima, bioma y contexto narrativo.
- Frecuencia, rareza y disponibilidad de cada especie.
- Acceso temprano, medio y tardío a las líneas evolutivas.
- Encuentros especiales, nocturnos, de clima, pesca, cuevas y zonas opcionales.
- Evitar que especies raras o poderosas aparezcan demasiado pronto sin una razón narrativa.

Regiones objetivo actuales: Kanto, Johto, Hoenn, Islas Sete, Sinnoh, Teselia/Unova, Kalos y Alola. La arquitectura de datos debe permitir ampliar el proyecto a otras regiones sin rehacer el sistema de encuentros.

## 4. Entrenadores: cantidad y variedad

El límite de 24 arquetipos deja de ser una meta suficiente. El proyecto debe contar con una plantilla amplia y ampliable de clases, personajes y equipos, con variedad visual, narrativa y táctica.

La plantilla debe incluir, entre otros:
- Clases clásicas reinterpretadas y nuevas clases originales.
- Entrenadores especializados por tipo, clima, terreno, estrategia y estilo de combate.
- Exploradores, investigadores, deportistas, artistas, viajeros, guardabosques y personajes propios de cada región.
- Reclutas, administradores y líderes de organizaciones antagonistas.
- Rivales, compañeros, mentores, líderes de gimnasio, miembros del Alto Mando y campeones.
- Entrenadores de retos opcionales, torneos, instalaciones y posjuego.

Cada entrenador importante debe tener identidad, clase, retrato/sprite cuando corresponda, diálogo, equipo, IA y recompensa definidos. Los equipos deben escalar según el progreso del jugador y el modo de dificultad, sin limitarse a repetir la misma plantilla de Pokémon.

La cifra de arquetipos debe crecer según las necesidades reales de las ocho regiones y sus expansiones; no se impondrá un techo de 24. Los catálogos deben distinguir entre arquetipos reutilizables y personajes únicos con nombre.

## 5. Regla obligatoria de entrenadores por ruta

**Cada ruta normal y explorable de cada región debe tener varios encuentros con entrenadores distribuidos a lo largo de su recorrido.** No basta con poner un único entrenador al inicio o dejar rutas enteras sin combates.

Criterios de colocación:
- Distribuir entrenadores en distintos tramos y desvíos de la ruta.
- Alternar clases, equipos, niveles y estilos de combate.
- Ajustar cantidad y dificultad a la longitud, accesibilidad y función de la ruta.
- Incluir entrenadores opcionales y, cuando tenga sentido, combates de progresión obligatoria.
- Evitar aglomeraciones, bloqueos injustos y combates consecutivos sin espacio para recuperarse.
- Revisar la distribución en mapas y scripts, no solo en una tabla de planificación.

### Excepción: zonas exclusivas de misión

Las zonas que solo se pueden acceder al activar o avanzar una misión quedan excluidas de la obligación de colocar entrenadores normales de ruta. Su contenido debe responder a la misión: encuentros narrativos, personajes relevantes, guardianes o combates especiales solo cuando estén justificados por la historia.

La excepción no debe utilizarse para dejar rutas normales vacías: solo se aplica a áreas cuyo acceso esté realmente condicionado por una misión.

## 6. Datos de auditoría por ruta

Cada ruta debe tener un registro de planificación con:
- Región, mapa y nombre de ruta.
- Tipo de acceso: normal, opcional o exclusivo de misión.
- Tramos o sectores del mapa.
- Entrenadores asignados y posición aproximada.
- Clase, equipo, nivel previsto, IA y recompensa.
- Encuentros salvajes previstos por sector.
- Justificación de progresión y dificultad.

La validación debe detectar rutas normales sin entrenadores, entrenadores sin mapa asignado, mapas inexistentes y zonas exclusivas de misión mal clasificadas. Las excepciones deben quedar declaradas explícitamente.

## 7. Criterios de aceptación

El requisito se considerará satisfecho solo cuando:
- La auditoría confirme la cobertura de todas las especies oficiales del corte de contenido elegido y todas las formas acordadas.
- Las Mega Evoluciones, Gigamax y formas originales tengan datos y recursos completos.
- El motor reconozca las especies y formas sin colisiones de IDs.
- Cada ruta normal de cada región tenga entrenadores distribuidos en varios tramos.
- Las zonas exclusivas de misión estén marcadas y no reciban entrenadores normales por obligación.
- Los equipos, sprites, diálogos, mapas, recompensas y scripts estén conectados y probados.
- La compilación del juego y las pruebas automatizadas pasen.

## 8. Estado actual y límites

Este documento fija el alcance, pero **no afirma que el contenido ya esté implementado**. El catálogo actual de especies es parcial; las reservas de IDs, especificaciones de sprites, registros de formas y arquetipos de entrenadores son trabajo preparatorio. Se debe avanzar por lotes verificables: inventario, datos completos, recursos, integración C, mapas/scripts, pruebas y compilación.
