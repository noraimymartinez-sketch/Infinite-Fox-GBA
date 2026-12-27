# Dirección artística moderna para Game Boy Advance

## Objetivo visual

Infinite Regions buscará una presentación de aventura de 16 bits pulida: pixel art dibujado para su resolución final, siluetas claras, sombreado por planos, paletas deliberadas, escenarios con profundidad y una interfaz de batalla coherente. No se usarán escalados borrosos ni recursos de estilos incompatibles.

## Límites reales de GBA

- Pantalla: 240 x 160 píxeles.
- Tiles base: 8 x 8; metatiles habituales: 16 x 16.
- Sprites de Pokémon del contrato actual: lienzos 64 x 64.
- Sprites de Pokémon: paleta indexada de hasta 16 colores contando transparencia.
- Colores de hardware: RGB de 15 bits, almacenados habitualmente como BGR555.
- Las animaciones deben respetar presupuestos de OAM, VRAM, paletas y ciclos de CPU.

La modernización debe venir del diseño y de la calidad del pixel art, no de prometer resolución HD o efectos 3D que el hardware no ofrece.

## Dirección de arte por capas

1. **Pokémon:** silueta reconocible, contorno consistente, iluminación principal clara y detalle concentrado en cara, ojos, placas, alas y rasgos distintivos. Las formas despertadas deben tener una silueta diferente, no limitarse a cambiar el color.
2. **Escenarios:** fondo distante, capa media, objetos interactivos y primer plano. Diferenciar biomas mediante paletas y motivos arquitectónicos; limitar parallax a capas ligeras.
3. **Personajes:** proporciones consistentes, animación breve de espera y pasos legibles. Los personajes importantes reciben paletas y poses distintivas.
4. **Combate:** HUD compacto, barras de PS legibles, iconos de estado reconocibles, selección clara y presentación propia para Mega, Z, Dinamax y Teracristalización.
5. **Menús:** tipografía pixel legible, márgenes regulares, iconos coherentes y selección marcada tanto por forma como por color.

## Perfil de producción

- Sprites frontales/traseros: PNG indexado, 64 x 64, máximo 16 colores con transparencia.
- Tilesets y hojas de interfaz: PNG indexado, dimensiones múltiplos de 8, tiles de 8 x 8.
- Mantener archivos fuente editables y generar los formatos binarios mediante las herramientas del upstream fijado.
- No insertar PNG directamente en la ROM ni asumir que un PNG válido ya está optimizado para el motor.

## Validación

Ejecutar:

\`\`\`sh
python tools/validate_gba_visual_assets.py
python -m unittest discover -s tests -p 'test_gba_visual_assets.py' -v
\`\`\`

El validador comprueba firma PNG, profundidad, color indexado, dimensiones y límite de paleta. Por defecto informa los recursos pendientes sin bloquear el proyecto; con \`--strict\` exige que todos los archivos declarados existan.

## Estado honesto

La dirección artística, los perfiles y las pruebas de validación están preparados. Los sprites, tilesets, retratos, iconos y animaciones reales todavía no están dibujados ni convertidos. El validador no crea arte ni integra recursos en el motor. Cada recurso se considerará terminado después de incorporarlo al sistema gráfico, compilarlo y comprobarlo en emulador.
