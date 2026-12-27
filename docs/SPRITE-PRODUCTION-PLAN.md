# Producción de sprites — Infinite Regions

## Estado real

El paquete de CI genera 80 conjuntos conceptuales: 30 formas regionales, 20 convergentes y 30 Mega formas originales. Cada conjunto tiene PNG frontal y trasero de 64×64, indexado a 16 entradas con índice 0 transparente, y una paleta RGB555 de 16 colores.

Estos PNG siguen siendo bocetos geométricos genéricos. No deben instalarse como sprites finales ni confundirse con ilustraciones fieles a cada especie. No contienen animaciones de batalla y todavía no están enlazados al motor.

## Qué añade el flujo de revisión

1. Genera PNG y paletas desde el inventario visual.
2. Construye una lámina frontal/trasera para revisar todos los diseños juntos.
3. Produce `sprite-art-review.json` con ficha por activo: especie, forma, región, tipos, rutas, límites de silueta, colores usados y métricas de píxeles opacos.
4. Produce `SPRITE-ART-REVIEW.md` con guías de silueta y dirección artística para cada entrada.
5. Valida que los 80 registros coincidan exactamente con los 160 PNG y 80 paletas; detecta archivos faltantes, sobrantes, duplicados de clave, errores de transparencia y fichas incompletas.

## Criterios de aprobación artística

Cada sprite definitivo debe pasar revisión humana para:

- Reconocimiento inmediato de la especie y rasgos anatómicos propios.
- Diferencia visible respecto a la forma base sin perder su identidad.
- Coherencia entre frontal y trasero: volumen, extremidades, marcas y accesorios.
- Lectura de la silueta a tamaño real de batalla.
- Paleta limitada y consistente; índice 0 reservado a transparencia.
- Contorno limpio, sin píxeles sueltos ni recortes en los bordes.
- Pruebas en fondo de batalla claro y oscuro.

## Animaciones y recursos aún pendientes

- Animaciones de entrada, reposo, ataque, daño, derrota y retorno.
- Fotogramas y anclajes específicos por especie; no basta con desplazar el PNG.
- Sprites de entrenadores, protagonistas, NPC y criaturas del mapa.
- Iconos de equipo, objetos, estados, Mega Evolución y efectos de combate.
- Conversión a los formatos exactos del motor fijado y asociación con sus tablas.
- Pruebas de compilación y visualización en emulador.

## Artefactos

El workflow publica el paquete de conceptos, la lámina y las fichas como artefacto de GitHub Actions. Un resultado verde certifica las comprobaciones automáticas del paquete conceptual, no la calidad artística final ni su integración en una ROM.

## Especificación de animaciones de combate

Se añadió `data/visuals/battle-sprite-animation-spec.json` con seis estados requeridos por criatura: entrada, reposo, ataque, daño, debilitamiento y retorno. Define número de fotogramas, duración, bucle, lienzo, paleta y controles de aprobación. Es una especificación de producción: los fotogramas siguen sin existir. El workflow valida su consistencia antes de publicar el paquete conceptual.

## Personajes, entrenadores y gráficos de combate

Se añadió `data/visuals/trainer-and-character-graphics-spec.json` como inventario de producción para protagonistas, clases de entrenadores, NPC, personajes del mapa e interfaz/efectos de combate. Es una especificación pendiente; no se han creado todavía esos sprites. Los tamaños de mapa indicados son objetivos iniciales que deberán confirmarse contra el motor.

También se añadió `tools/validate_sprite_asset_manifest.py`, que cruza el inventario de 80 sprites con los registros de formas y Mega Evoluciones, comprueba 50 + 30 entradas y exige 240 rutas únicas para 160 PNG y 80 paletas. El workflow ejecuta esta comprobación antes de publicar el paquete conceptual.

## Nueva fase: bocetos por familia anatómica y estudios de movimiento

El generador de criaturas se amplió para dibujar siluetas originales por familias anatómicas (mamíferos, aves, insectos, plantas, reptiles, criaturas acuáticas, espectros, armaduras, etc.) y añadir motivos regionales o adornos de Mega Evolución. También recupera los tipos base desde la Pokédex cuando una ficha de forma no los declara.

Se generan además estudios de movimiento de 18 fotogramas por vista (frontal y trasera) para cada uno de los 80 diseños. Son transformaciones automáticas de escala, posición y deformación para evaluar ritmo y encuadre; **no son animaciones finales dibujadas a mano** y no se deben importar al motor como producto terminado.

Se generan 24 clases de entrenador y dos conceptos de protagonista, cada uno con vista frontal, trasera y una miniatura de mapa. Son siluetas conceptuales para revisar dirección visual; todavía no representan diseños definitivos de personajes ni sprites ajustados al motor.

El workflow publica tres artefactos independientes:
- `infinite-regions-concept-sprites`: criaturas, paletas, lámina y fichas de revisión.
- `infinite-regions-animation-motion-studies`: láminas de movimiento para las 80 criaturas.
- `infinite-regions-character-concepts`: clases de entrenador, protagonistas e índice visual.

Los resultados automáticos certifican que los archivos se generaron y tienen dimensiones/formatos previstos. La aprobación artística humana, las animaciones definitivas, los NPC concretos, los iconos/efectos de interfaz y la integración con el motor siguen pendientes.

## Personajes no jugables e interfaz visual

El generador de personajes también produce 16 conceptos de NPC distribuidos por las ocho regiones (profesor, guardabosques, archivista, artesano, meteoróloga, buzo, capitana, conservador, arqueólogo, guía, periodista, técnico, investigadora, florista, sanadora, entre otros). Cada concepto tiene dos vistas de combate y una miniatura de mapa. Sumados a las 24 clases de entrenador y los dos protagonistas, el paquete contiene 42 conjuntos conceptuales.

Se añadieron 37 iconos de interfaz/combate: 18 tipos, 8 estados alterados, 5 fenómenos de combate y 6 efectos visuales de movimientos. Se publican como un artefacto separado para que puedan revisarse sin mezclarlos con los sprites de criaturas.

Estos recursos siguen siendo prototipos originales de baja resolución. No son los NPC narrativos definitivos, no contienen retratos finales ni han sido adaptados a las dimensiones y estructuras exactas del motor.


## Exportación preliminar a carpetas fuente del motor

Se añadió `tools/export_engine_sprite_sources.py`. A partir de los 80 conceptos, prepara un paquete con 160 PNG indexados (frontal/trasero) y 80 paletas `normal.pal` de 15 tripletas RGB visibles. El índice de salida conserva las claves de forma y enumera los recursos ausentes por especie.

El paquete `infinite-regions-engine-source-drafts` es un borrador para revisión, no un paquete listo para copiar al motor. Siguen faltando paletas shiny aprobadas, iconos, huellas, sprites frontales animados, asignaciones de especie/forma y registros en tablas C. La sintaxis de paleta y la conversión deben verificarse contra las herramientas del commit upstream fijado antes de compilar. La guía de estructura gráfica del upstream está enlazada en [ENGINE-SPRITE-SOURCE-EXPORT.md](ENGINE-SPRITE-SOURCE-EXPORT.md).
