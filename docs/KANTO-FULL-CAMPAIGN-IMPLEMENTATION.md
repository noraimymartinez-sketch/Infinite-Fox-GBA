# Kanto: plan de integración de campaña completa

Este documento define el alcance de la ampliación de la beta actual. No declara que los mapas, eventos o sistemas enumerados estén implementados: cada bloque solo pasa a "completado" después de integrarse en los parches del motor, compilar y superar sus pruebas.

## Objetivo

Convertir Kanto en la primera campaña completa de Pokémon Infinite Regions sobre pokeemerald-expansion, conservando el guardado regional de Infinite Regions y dejando la estructura preparada para el postgame de las otras siete regiones.

## Reglas de integración

- Mantener como base el commit upstream fijado en `docs/UPSTREAM-BUILD-REQUIREMENTS.md`; no mezclar revisiones sin actualizar y probar el pin.
- Mantener el objetivo Emerald. No asumir que los mapas FRLG se pueden cargar directamente: adaptar de forma explícita el generador, layouts, tilesets, paletas, gráficos, conexiones, scripts, constantes y eventos.
- No reutilizar recursos protegidos fuera de las condiciones de licencia/autorización del upstream. Los recursos originales que falten se crearán para el proyecto.
- Mantener IDs únicos para mapas, flags, variables, entrenadores, objetos y scripts.
- Todo evento crítico debe poder completarse en una partida nueva y persistir correctamente tras guardar, cerrar y cargar.
- Cada entrega será un parche incremental aplicable después de los parches anteriores. El BPS final se generará únicamente desde una ROM base compatible y limpia.
- No marcar una función como jugable por tener solamente un catálogo JSON, una auditoría estática o un prototipo Python.

## Fase 1 — compatibilidad Kanto/Emerald

### 1.1 Inventario y contrato de mapas
- Crear un manifiesto de los mapas Kanto necesarios para la campaña, sus layouts, tilesets, paletas, metatiles, conexiones, warps, scripts, objetos y eventos.
- Resolver dependencias FRLG que no existan en Emerald.
- Reservar y validar grupos e identificadores de mapas sin colisiones.
- Extender los validadores para detectar conexiones y warps a mapas inexistentes, recursos ausentes y scripts sin símbolo.

### 1.2 Generador híbrido
- Adaptar el generador de mapas para incluir selectivamente los mapas Kanto y conservar los mapas Emerald requeridos por el motor.
- Asegurar que los layouts Kanto compatibles se compilen en el formato esperado por Emerald.
- No habilitar los 417 mapas FRLG indiscriminadamente: incluir primero solo los mapas requeridos y sus dependencias.
- Compilar un mapa de prueba por cada familia de recursos antes de ampliar el conjunto.

### 1.3 Pruebas de compatibilidad
- Verificar que las constantes y tablas generadas sean estables.
- Verificar mapas, colisiones, elevaciones, conexiones, warps y eventos.
- Compilar Emerald completo y comprobar que los mapas originales necesarios siguen funcionando.
- Registrar cualquier recurso que deba rehacerse en lugar de importarse.

**Puerta de salida:** generación híbrida reproducible, sin recursos faltantes ni colisiones, compilación completa y prueba manual de transiciones en emulador.

## Fase 2 — campaña principal por bloques

Los bloques se implementarán en orden de progresión. Cada uno debe incluir mapas exteriores e interiores, NPC, textos en español, objetos, entrenadores, encuentros, scripts, flags, bloqueos/desbloqueos y rutas de salida.

1. **Inicio:** Pueblo Paleta, laboratorio, elección única de inicial, rival, Ruta 1 y Ciudad Verde.
2. **Bosque y primera medalla:** Ruta 2, Bosque Verde, Ciudad Plateada, museo y gimnasio de Brock.
3. **Monte Moon y Ciudad Celeste:** rutas intermedias, Monte Moon, Puente Pepita, rival, Misty y medalla.
4. **Ciudad Carmín:** rutas y acceso a Ciudad Carmín, S.S. Anne, medalla de Lt. Surge y acceso de la cueva Diglett.
5. **Lavanda y Azulona:** Pueblo Lavanda, Torre Pokémon, Torre Pokémon y eventos de la Poké Flauta, Ciudad Azulona, Casino/Escondite Rocket y gimnasio de Erika.
6. **Azafrán:** acceso progresivo a Ciudad Azafrán, Silph S.A., rescate y combate contra Giovanni, gimnasio de Sabrina.
7. **Fucsia y rutas marítimas:** rutas, Zona Safari, objetos clave, gimnasio de Koga y conexiones hacia las zonas marítimas.
8. **Isla Canela:** Mansión Pokémon, llaves y pistas de la historia, gimnasio de Blaine y eventos asociados.
9. **Regreso a Ciudad Verde:** último gimnasio, combate final de Giovanni y medalla de Tierra.
10. **Calle Victoria y Liga:** pruebas de acceso, laberinto, Alto Mando, Campeón y secuencia de cierre de la campaña.

Los nombres de personajes, diálogos y escenas se adaptarán a una narrativa propia de Infinite Regions cuando no se disponga de autorización para reproducir material narrativo protegido. La progresión conservará los hitos reconocibles de Kanto sin depender de textos copiados.

## Fase 3 — sistemas y equilibrio de la aventura

- Integrar entrenadores y equipos en datos reales del motor; comprobar especies, movimientos, objetos, habilidades, niveles y recompensas.
- Integrar líderes de gimnasio, equipos, insignias, rematches si están previstos y puertas de progresión.
- Implementar encuentros salvajes por zona, horarios o métodos solo si existen y están probados; controlar rareza y curva de niveles.
- Añadir objetos ocultos, objetos clave, tiendas, intercambios y recompensas.
- Integrar las MO según los requisitos del proyecto: olvidables desde el menú de movimientos y acciones de campo disponibles al obtener la MO, sin exigir enseñarla ni medallas.
- Conectar el diario de misiones con flags y variables persistentes. Cada misión debe tener inicio, condiciones, objetivos, resolución y recompensa verificables.
- Revisar economía, experiencia, niveles, disponibilidad de objetos y composición de equipos para que no existan bloqueos ni saltos injustificados de dificultad.
- Comprobar que los IV/EV y las habilidades personalizadas solo se anuncien como activos cuando estén integrados en el motor.

## Fase 4 — postgame de Kanto

- Desbloquear contenido posterior al Campeón mediante flags persistentes.
- Integrar la búsqueda y el acceso a Mewtwo, legendarios y zonas opcionales que se definan para Kanto.
- Añadir misiones secundarias, cadenas de NPC, recompensas únicas, objetos y combates opcionales.
- Asegurar que el postgame no impida viajar después a las regiones futuras.

## Fase 5 — verificación y entrega BPS

### Pruebas automatizadas
- Aplicación secuencial de todos los parches sobre el commit upstream fijado.
- Validación de mapas, símbolos, scripts, conexiones, warps, entrenadores, encuentros, objetos y flags.
- Harness C para guardado, migración, desbloqueos y persistencia regional.
- Compilación limpia del motor y revisión de warnings/errores.
- Prueba de aplicación BPS y verificación de CRC de origen/destino.

### Pruebas manuales obligatorias
- Partida nueva desde Pueblo Paleta.
- Recorrido completo de las diez medallas y todos los bloqueos de historia.
- Todos los gimnasios y la Liga, incluida la secuencia de Campeón.
- Guardar/cerrar/cargar en hitos de cada bloque.
- Verificación de que no hay softlocks, warps rotos, scripts repetidos ni recompensas duplicadas.
- Prueba de postgame y retorno a la progresión regional.

**Criterio de entrega:** no se declarará Kanto completo ni se publicará un BPS como versión final hasta que las pruebas automatizadas y el recorrido manual completo hayan pasado. El BPS debe aplicarse a la revisión de ROM limpia indicada en sus metadatos.

## Continuidad de las ocho regiones

Kanto es la primera campaña, no el final del proyecto. Tras completar su historia y postgame se integrarán Johto, Hoenn, Islas Sete, Sinnoh, Teselia, Kalos y Alola. El estado regional, las misiones, las recompensas y los desbloqueos deberán conservarse entre regiones. Las 47 misiones principales y 191 secundarias del catálogo actual son objetivos de diseño hasta que cada una tenga scripts y pruebas funcionales.
