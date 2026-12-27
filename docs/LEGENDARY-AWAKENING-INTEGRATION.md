# Prototipo de despertares legendarios

El catálogo de formas, habilidades y movimientos define los datos de combate para los siete despertares nuevos. tools/legendary_awakening_runtime.py implementa una máquina de estados de referencia comprobable: activa el despertar al comenzar un combate de jefe, permite activación con reliquia equipada en un combate compatible y revierte la forma al finalizar.

Este módulo es una simulación Python para verificar reglas y no está conectado al motor C de pokeemerald-expansion. El repositorio contiene herramientas y datos, pero no el árbol de código fuente del motor. Por ello no se han modificado las rutinas reales de batalla ni se ha generado una ROM.

Los sprites y animaciones tienen una especificación GBA de 4bpp, lienzos de 64x64, paletas de 16 colores y secuencias de entrada, reposo, ataque y reversión. Los PNG, paletas y datos binarios de animación todavía deben producirse y convertirse al formato del motor.


## Fichas de combate registradas

Las estadísticas se expresan en el orden PS/Ataque/Defensa/Ataque Especial/Defensa Especial/Velocidad. Son valores de diseño para revisar el equilibrio, no estadísticas ya cargadas por el motor.

| Forma | Stats de despertar | Habilidad | Movimiento exclusivo | Reliquia |
|---|---:|---|---|---|
| Forma Titánica | 120/180/150/100/150/100 | Motor del Coloso | Golpe Tectónico (110 ground) | RELIQUIA_COLOSO |
| Forma Corona Solar | 137/157/127/143/99/117 | Lanza Solar | Lanza del Cenit (120 steel) | RELIQUIA_SOLAR |
| Forma Eclipse Lunar | 137/123/99/157/127/117 | Eclipse Lunar | Marea del Eclipse (120 ghost) | RELIQUIA_LUNAR |
| Forma Árbol de Vida | 136/141/115/151/118/109 | Santuario Vital | Pulso de la Vida (110 fairy) | RELIQUIA_VITAL |
| Forma Ala del Ocaso | 136/151/105/151/108/119 | Segador del Ocaso | Ala del Ocaso (115 dark) | RELIQUIA_CREPUSCULAR |
| Forma Sueño Astral | 130/90/140/105/150/105 | Sueño Astral | Sueño de Luz Estelar (95 psychic) | RELIQUIA_ONIRICA |
| Forma Dragón Supremo | 135/160/130/160/130/125 | Núcleo Dracónico Trino | Convergencia Dracónica (130 dragon) | NUCLEO_DRACONICO |

## Alcance actual de los recursos visuales

`data/visuals/legendary-awakening-assets.json` fija el formato de producción para GBA: sprites frontal y posterior de 64x64, 4bpp, paleta de 16 colores y secuencias de introducción, reposo, ataque y reversión. Todavía no hay PNG indexados, paletas `.pal`, archivos de animación ni datos comprimidos listos para el motor.

## Alcance del código de combate

`tools/legendary_awakening_runtime.py` es un prototipo de referencia Python con activación de jefe, activación mediante reliquia, efectos deterministas de las siete habilidades y reversión al terminar el combate. No sustituye ni modifica las rutinas C del motor. Para integración real hace falta incorporar estos datos al árbol de pokeemerald-expansion, añadir la serialización de forma y objeto equipado, conectar los disparadores del combate y compilar/probar la ROM híbrida.
