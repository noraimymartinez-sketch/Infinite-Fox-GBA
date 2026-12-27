# Estado de implementación

Este archivo diferencia lo que está realmente guardado en el repositorio de lo que todavía no existe dentro del videojuego.

| Área | Estado actual | Evidencia / siguiente puerta |
|---|---|---|
| Configuración del proyecto | Implementada como datos | `data/project/project-config.json` |
| Reglas EV | Prototipo Python independiente | `tools/ev_rules.py`; falta integrar con datos de Pokémon, guardado y combate |
| Auditoría IV/EV del motor | Puntos de creación y estructura de datos inspeccionados en el upstream fijado | `docs/ENGINE-IV-EV-INTEGRATION-AUDIT.md`; se identificaron rutas adicionales que sobrescriben IV después de la creación; no hay parche de motor aplicado |
| IV perfectos | Especificación | Falta implementar inicialización en todos los generadores |
| Catálogos Pokémon/movimientos/habilidades/formas | Esquemas y catálogos vacíos | Poblar y validar con fuentes y permisos adecuados |
| Regiones Kanto/Johto/Hoenn | Configuración y validador | Falta integrar progresión al motor |
| Progresión regional | Borrador general validado; recorrido de los ocho gimnasios de Kanto definido y validado automáticamente | `data/regions/progression-plan.json`, `data/regions/kanto-route-plan.json`, `tools/validate_kanto_route_plan.py`; falta integrar mapas, conexiones, eventos y pruebas en juego |
| Mapas Kanto upstream | Auditor estático y prototipo de modo híbrido añadidos | `tools/audit_hybrid_map_assets.py` revisa mapas/layouts/conexiones/warps; `tools/prepare_hybrid_mapjson.py` parchea el generador solo en el checkout externo; compilación experimental pendiente |
| Motor upstream | Compilación limpia del upstream fijado confirmada por GitHub Actions | `pokeemerald.gba` generado y verificado; SHA-256 `583d23dd3a6d11f49e4d0506eefc61115c411e271c89fd74041a46c3cb507496`; es el motor original sin cambios de Infinite Regions |
| Traducción española | Objetivo definido | Falta traducir y probar textos del juego |
| Parche BPS | No creado | Requiere una ROM construida y una base compatible verificada |

## Criterio para declarar una función implementada

Una función solo se marcará como implementada cuando exista código dentro del motor, compile en el objetivo seleccionado y tenga pruebas funcionales o evidencia reproducible. Los esquemas, documentos y prototipos no cuentan como integración en la ROM.
