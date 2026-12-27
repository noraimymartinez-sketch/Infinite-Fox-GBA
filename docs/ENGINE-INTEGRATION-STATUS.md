# Estado de integración del motor

El mapa ejecutable `data/project/engine-integration-map.json` rastrea las 30 megaformas originales de la oleada 3 y las 50 formas regionales/convergentes nuevas. Cada una figura explícitamente como no integrada.

## Por qué aún no se genera código C

El repositorio de proyecto no contiene el código fuente de pokeemerald-expansion. La referencia `master` del upstream apunta al commit fijado `2821e2c716f1052d1b58e3e8180cd43a30b8b103`, y se han comprobado en esa rama los archivos y símbolos principales de Mega Evolución. Algunos endpoints de GitHub responden de forma inconsistente al consultar el SHA directamente; por eso se añadió un workflow independiente que hace checkout del SHA exacto y audita el árbol real. Hasta que ese workflow pase, no se considera verificado el checkout de CI ni se genera código C especulativo.

## Orden de integración

1. Verificar el commit fijado con Git y obtener el árbol fuente exacto.
2. Confirmar los puntos de extensión de Mega Evolución y cambio de formas.
3. Asignar IDs libres de especies y objetos.
4. Generar los registros C de especies, formas, piedras, habilidades y movimientos.
5. Crear sprites delanteros/traseros definitivos, paletas y animaciones 4bpp. Ya existe un primer paquete de arte conceptual generado por CI, todavía no apto para considerarse arte final ni integrado.
6. Añadir pruebas de combate, formas, guardado y progresión.
7. Compilar y probar una ROM de desarrollo con una base compatible propiedad del usuario.

El validador `tools/validate_engine_integration_map.py` evita que el catálogo de diseño se presente accidentalmente como contenido integrado.
## Auditoría de preparación de datos

`tools/audit_form_engine_readiness.py` revisa ahora los catálogos reales antes de permitir pasar a registros C. La auditoría distingue tres grupos:

- **20 formas regionales:** todavía no declaran estadísticas base ni habilidad propia en `forms.json`; deben decidirse y balancearse antes de registrar sus formas en el motor.
- **20 especies convergentes:** sus claves apuntan a registros independientes del catálogo de especies, con estadísticas y habilidades disponibles; aún requieren integración como especies y sus recursos gráficos.
- **30 Mega Evoluciones originales:** cada entrada incluye una distribución de +100 puntos de estadísticas, habilidad y piedra conceptual; los identificadores de piedra siguen pendientes de convertirse en constantes de objeto reales.

El inventario visual contiene 80 conjuntos previstos (50 formas regionales/convergentes y 30 Mega Evoluciones). El workflow `Generate GBA concept sprites` produjo un artefacto descargable con 160 PNG indexados de 64×64 y 16 colores, además de 80 paletas RGB555. Son bocetos geométricos originales para validar formato y flujo; no son ilustraciones finales fieles a cada Pokémon, no incluyen animaciones y todavía no están instalados en `graphics/pokemon/` ni enlazados a `SpeciesInfo`.

## Integración C pendiente

Se inspeccionaron los puntos de extensión públicos del upstream, incluidos `include/constants/species.h`, `src/data/pokemon/species_info.h`, `src/data/pokemon/form_species_tables.h` y `src/data/pokemon/form_change_tables.h`. Sin embargo, este repositorio no contiene un checkout de trabajo del motor ni una compilación de referencia. No se han escrito ni aplicado cambios C: asignar IDs o clonar registros sin verificar cada especie, habilidad, movimiento, piedra y tabla de forma podría producir un parche que no compila o corrompa datos. La integración C sigue pendiente y debe hacerse sobre un checkout reproducible del SHA fijado, con pruebas y compilación.

Artefacto de conceptos: https://github.com/noraimymartinez-sketch/Infinite-Fox-GBA/actions/runs/52112262954 (artefacto `infinite-regions-concept-sprites`, disponible durante 30 días).

## Mejoras recientes del flujo de sprites

Se añadieron `tools/build_sprite_contact_sheet.py` y `tools/validate_generated_sprite_pack.py`. El workflow ahora genera una lámina de comparación frontal/trasera y valida que existan los 80 registros, 160 PNG de 64×64 en modo indexado, 80 paletas RGB555 de 32 bytes y la vista previa. El generador marca explícitamente el índice de transparencia PNG como índice 0, y el validador exige esa condición antes de publicar el artefacto. Estas comprobaciones verifican el paquete conceptual y sus formatos; no sustituyen la revisión artística, la conversión final del motor ni las pruebas en hardware/emulador.

