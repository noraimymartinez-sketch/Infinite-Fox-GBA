# Entrenadores y equipos competitivos

El catálogo `trainer-archetypes.json` contiene **96 arquetipos originales**, doce para cada una de las ocho regiones: Kanto, Johto, Hoenn, Islas Sete, Sinnoh, Teselia, Kalos y Alola. Se ha eliminado el antiguo techo de 24 y la validación exige al menos 96.

Cada clase posee identidad narrativa, función táctica, progresión y pauta de IA. Los personajes se distribuyen entre especialistas de clima, terreno, estados, velocidad, dobles, objetos, Mega Evolución, movimientos Z, apoyo y control del campo.

## Equipos individuales por dificultad

`trainer-team-presets.json` contiene **288 variantes de equipo**: un equipo Normal, uno Difícil y uno Experto para cada uno de los 96 arquetipos. Los equipos escalan en número de integrantes con la progresión regional y cada integrante define especie, movimientos candidatos, habilidad nativa candidata, naturaleza, EV, objeto y función táctica.

- **Normal:** equipos temáticos más pequeños, sin EV competitivos para el rival y una IA estándar.
- **Difícil:** más integrantes, EV orientados al rol, objetos competitivos y cambios tácticos.
- **Experto:** equipos más completos, predicción, coberturas, sinergias y mayor profundidad táctica.

Las variantes se diseñan para ser exigentes pero justas: no deben usar contenido bloqueado para el jugador en esa etapa. El modo Nuzlocke y el Randomizer se tratan como modificadores de partida, no como sustitutos de la dificultad elegida.

## Inspiración en Elite Redux

El objetivo funcional es acercarse a la experiencia de Elite Redux sin copiar sus recursos: habilidades múltiples (hasta tres seleccionables y tres innatas como capacidad objetivo), equipos personalizados para todos los entrenadores, IA que evalúa daño/cambios/inmunidades/sinergias, editor rápido de EV/naturaleza/habilidades, IV por defecto perfectos, nivelación sin farmeo excesivo, curación opcional, DexNav ampliado e información de combate (prioridad, orden de velocidad y estimación de daño).

La capacidad de seis ranuras de habilidad es una meta de diseño, no una función integrada todavía. La compatibilidad de cada movimiento, habilidad, objeto, Mega y fenómeno debe verificarse contra el registro de especies y el motor antes de usar los equipos en la ROM.

## Distribución por rutas

La política `route-trainer-coverage-policy.json` exige al menos dos entrenadores por ruta normal u opcional, en sectores diferentes. Las zonas accesibles exclusivamente mediante misiones no tendrán entrenadores normales de ruta; solo encuentros o guardianes que justifique esa misión.

## Estado técnico

Los catálogos de arquetipos y equipos son datos de diseño, no integración jugable. Los movimientos y objetos candidatos requieren auditoría de legalidad por especie y contra el motor; también faltan coordenadas, equipos conectados a mapas, scripts, diálogos, IA C y pruebas en emulador. Los sprites son conceptos provisionales.
