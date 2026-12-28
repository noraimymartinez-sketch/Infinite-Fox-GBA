# Bloque 2 de Kanto: Ruta 2, Bosque Verde y Ciudad Plateada

**Estado:** mapas, scripts y equipos de entrenadores añadidos al parche 0009; aplicación consecutiva, compilación y prueba en emulador pendientes.  
**Rama objetivo:** `feature/kanto-full-campaign`.  
**Base del motor:** `rh-hideout/pokeemerald-expansion` en `2055c608d21511b5937f73c437a899497ea6ff08`.

Este documento registra las decisiones técnicas previas al parche incremental 0008. No afirma que las zonas estén implementadas ni que sean jugables.

## Alcance del bloque

1. Extender la conexión desde Ciudad Verde hacia Ruta 2.
2. Crear el primer tramo de Bosque Verde, con salida de regreso a Ruta 2.
3. Crear Ciudad Plateada y sus conexiones con Ruta 2.
4. Crear el Museo de Ciudad Plateada (planta baja y planta alta).
5. Crear el Gimnasio de Ciudad Plateada, con entrenador auxiliar y combate contra Brock.
6. Guardar la primera medalla de Kanto en el estado regional propio, sin reutilizar la bandera de medalla de Hoenn/Emerald.

## Mapas propios previstos

Todos los mapas nuevos usarán nombres terminados en `_InfiniteRegions` y constantes `MAP_INFINITE_REGIONS_*`. Así continúan dentro de la excepción explícita del generador híbrido ya añadida en el parche 0005, sin habilitar indiscriminadamente los mapas FRLG.

| Mapa del proyecto | Layout provisional de Emerald | Función |
|---|---|---|
| `Route2_InfiniteRegions` | `LAYOUT_ROUTE104` | Conecta Ciudad Verde, Bosque Verde y Ciudad Plateada. |
| `ViridianForest_InfiniteRegions` | `LAYOUT_PETALBURG_WOODS` | Zona boscosa, entrenadores y salida a Ruta 2. |
| `PewterCity_InfiniteRegions` | `LAYOUT_RUSTBORO_CITY` | Ciudad, cartel, NPC, museo y gimnasio. |
| `PewterCity_Museum1F_InfiniteRegions` | `LAYOUT_RUSTBORO_CITY_DEVON_CORP_1F` | Exposición y NPC de investigación. |
| `PewterCity_Museum2F_InfiniteRegions` | `LAYOUT_RUSTBORO_CITY_DEVON_CORP_2F` | Segunda planta y exposiciones. |
| `PewterCity_Gym_InfiniteRegions` | `LAYOUT_RUSTBORO_CITY_GYM` | Entrenador auxiliar y Brock. |

Los layouts son bloques provisionales para validar conexiones, eventos y scripts. No equivalen al arte final ni a la geometría definitiva de Kanto.

## Auditoría de compatibilidad FRLG/Emerald

Los mapas originales FRLG de estas zonas existen en el upstream, pero sus scripts no se deben activar directamente en la campaña Emerald. La revisión encontró referencias a estado global que no debe gobernar la progresión regional de Infinite Regions:

- Variables de escena como `VAR_MAP_SCENE_PEWTER_CITY` y `VAR_MAP_SCENE_PEWTER_CITY_MUSEUM_1F`.
- Banderas globales como `FLAG_BADGE01_GET`, `FLAG_DEFEATED_BROCK`, `FLAG_GOT_TM39_FROM_BROCK`, `FLAG_GOT_OLD_AMBER`, `FLAG_GOT_HM05` y `FLAG_DID_MIMIEN_TRADE`.

Por tanto, los parches 0008 y 0009 separan el estado regional de la creación de mapas y scripts propios. El parche 0008 añade las banderas regionales; el 0009 crea los seis mapas y sus eventos. No debe copiar los scripts FRLG de Ciudad Plateada, del museo ni del gimnasio. Tampoco debe asignar variables de historia Emerald/FRLG para recordar la medalla, recompensas o progreso de Kanto.

## Estado regional de Kanto

El parche 0007 ya reserva el índice 0 para la elección del inicial. El parche 0008 debe ampliar el enum regional, sin cambiar el índice existente:

| Índice | Evento |
|---:|---|
| 0 | Inicial de Kanto elegido (existente). |
| 1 | Medalla de Ciudad Plateada obtenida. |
| 2 | Recompensa secundaria del museo reclamada. |
| 3 | Evento opcional del Bosque Verde completado. |
| 4–7 | Reservados para hitos posteriores de Kanto. |

Los scripts usarán especiales propios que llamen a `InfiniteRegions_SetEventFlag` y `InfiniteRegions_GetEventFlag` con la región Kanto. No se usarán `FLAG_BADGE01_GET` ni `FLAG_DEFEATED_BROCK` para registrar la medalla de esta campaña.

## Entrenadores previstos

Los identificadores nuevos deben continuar después de los dos entrenadores ya registrados en Ruta 1. El límite actual de entrenadores Emerald deja siete posiciones disponibles antes de `MAX_TRAINERS_COUNT_EMERALD`; el bloque debe mantenerse dentro de ese margen o ampliar formalmente el sistema de flags de entrenadores antes de añadir más.

- Ruta 2: dos entrenadores de tramo inicial.
- Bosque Verde: tres entrenadores de tipo Bicho.
- Gimnasio: un entrenador auxiliar.
- Gimnasio: Brock como combate de líder.

Los equipos, niveles, objetos, movimientos y recompensas se definirán en `src/data/trainers.party` y se verificarán contra los IDs del motor. No basta con declarar los nombres en un JSON.

## Conexiones y warps requeridos

- Ruta 1 debe seguir llegando a Ciudad Verde.
- Ciudad Verde debe conectar hacia Ruta 2.
- Ruta 2 debe conectar hacia Ciudad Plateada y tener una entrada/salida persistente hacia Bosque Verde.
- Ciudad Plateada debe conectar hacia Ruta 2; la salida hacia Ruta 3 quedará cerrada hasta el siguiente bloque.
- Ciudad Plateada debe tener warps emparejados para el museo y el gimnasio.
- Las dos plantas del museo deben tener warps de ida y vuelta correctamente emparejados.
- El gimnasio debe regresar a Ciudad Plateada sin alterar el mapa de origen del guardado.

## Puertas de validación de los parches 0008–0009

1. Los seis mapas propios aparecen en el grupo de mapas Kanto de Infinite Regions y tienen scripts incluidos en `data/event_scripts.s`.
2. Cada conexión y cada warp apunta a un mapa existente y a un índice de warp válido.
3. Ningún script nuevo utiliza las variables de escena o banderas globales FRLG/Emerald enumeradas en la auditoría.
4. La medalla y los eventos secundarios se guardan en los flags regionales de Kanto y sobreviven a guardar/cerrar/cargar.
5. Los siete entrenadores nuevos, si se usan todos, no exceden el límite de IDs disponible.
6. Los parches 0001–0009 se aplican consecutivamente al commit upstream fijado.
7. La compilación completa y los tests automatizados pasan.
8. Se prueba manualmente en emulador la ruta Ciudad Verde → Ruta 2 → Bosque Verde → Ruta 2 → Ciudad Plateada, incluyendo museo, gimnasio y persistencia de la medalla.

Hasta superar esas puertas, este bloque se considera **diseñado y auditado**, no contenido jugable terminado.
