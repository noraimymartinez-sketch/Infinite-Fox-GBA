# Diseño de estado aislado para eventos de Kanto

## Objetivo

Permitir un primer mapa de Kanto en el ejecutable basado en Emerald sin importar en bloque el espacio de variables de historia de FireRed/LeafGreen (FRLG).

Este documento es una decisión de arquitectura y una lista de puertas de implementación. No afirma que el estado aislado ya esté programado.

## Restricciones confirmadas

- Emerald y FRLG asignan significados distintos a varios IDs del rango de variables del juego.
- Los scripts FRLG existentes esperan nombres y semánticas de FRLG; declarar alias hacia IDs Emerald puede cambiar banderas de historia que no tienen relación.
- Un mapa que compila no demuestra que sus eventos funcionen ni que el guardado sea seguro.
- El prototipo debe limitarse a una localidad y a eventos nuevos controlados por el proyecto.

## Diseño recomendado

1. **No importar scripts FRLG completos.** Crear scripts propios para la localidad de prueba. Reutilizar únicamente recursos de mapa cuya licencia y compatibilidad se hayan verificado.
2. **Definir un registro de estado propio.** Mantener los indicadores del prototipo Kanto en una estructura dedicada del proyecto, con campos nombrados y tipos explícitos. No asignar todavía IDs numéricos de variables globales.
3. **Versionar el registro.** Incluir una versión de esquema y valores iniciales deterministas. La rutina de carga debe reconocer una estructura ausente o antigua y migrarla sin modificar los datos Emerald existentes.
4. **Centralizar el acceso.** Los scripts/eventos deben leer y escribir mediante funciones de acceso del proyecto; no deben manipular directamente offsets del guardado.
5. **Separar regiones.** Los indicadores Kanto no pueden reutilizar flags, variables ni índices de eventos Emerald. El estado de Johto y Hoenn también deberá tener su propio espacio lógico.
6. **Persistencia comprobable.** Guardar, apagar/reiniciar, cargar y comprobar que los eventos completados siguen igual. Repetir con una partida Emerald previa y con una partida nueva.
7. **Viajes y regresos.** Entrar y salir de Kanto repetidamente no debe reiniciar ni adelantar eventos de otra región.

## Primer prototipo funcional propuesto

- Una sola localidad Kanto.
- Un evento de entrada y un evento interactivo original.
- Un indicador persistente propio para registrar que el evento se completó.
- Un punto de salida/retorno controlado.
- Sin líderes, gimnasios, scripts FRLG masivos ni cambios de historia Emerald en esta primera prueba.

## Puertas obligatorias antes de ampliar

- [ ] Estructura de estado documentada en código y con tamaño/offsets verificados.
- [ ] Rutinas de inicialización, lectura, escritura y migración implementadas.
- [ ] Pruebas unitarias de valores iniciales, persistencia y migración.
- [ ] Prueba de guardado/carga en emulador.
- [ ] Prueba de que el progreso Emerald no cambia al completar el evento Kanto.
- [ ] Compilación reproducible y ROM de prueba verificada.
- [ ] Solo después: ampliar a otras localidades Kanto y diseñar los estados de Johto/Hoenn.

## Criterio de aceptación

El prototipo solo se considerará integrado cuando el código del motor compile y las pruebas de guardado/carga demuestren que los estados de Kanto y Emerald permanecen independientes. Este documento, por sí solo, no crea mapas ni una ROM jugable.

## Auditoría adicional del sistema de guardado upstream

Referencia consultada: `include/global.h`, `include/save.h`, `src/save.c` y `src/load_save.c` en el commit upstream fijado `2821e2c716f1052d1b58e3b8180cd43a30b8b103`.

Hallazgos del diseño de guardado:

- `SaveBlock3` se almacena mediante fragmentos de 116 bytes por sector de guardado; el máximo estructural documentado es 1.624 bytes (14 fragmentos).
- `src/save.c` contiene una aserción de compilación que exige que `sizeof(struct SaveBlock3)` no supere ese máximo.
- El mismo código copia fragmentos de SaveBlock3 a cada sector al guardar y los restaura al cargar. Por tanto, ampliar SaveBlock3 cambia el formato persistente que usa la compilación y debe evaluarse con la configuración exacta.
- `SaveBlock3` ya contiene campos condicionales según opciones de compilación. El espacio libre real no se puede deducir del máximo teórico; hay que medir `sizeof(struct SaveBlock3)` en el build de configuración elegido y comprobar las opciones habilitadas.
- No se debe reservar ni escribir un offset fijo dentro del bloque a ciegas. El estado Kanto debe añadirse como campo tipado, inicializarse explícitamente y mantenerse dentro de la aserción de tamaño.

### Puertas nuevas para elegir almacenamiento

- [ ] Medir el tamaño real de SaveBlock3 en la configuración final y registrar el margen restante.
- [ ] Confirmar que el campo nuevo no desplaza datos incompatibles ni excede los 116 bytes por sector agregado.
- [ ] Implementar inicialización/migración versionada para partidas nuevas y existentes.
- [ ] Probar guardado normal, carga, guardado alterno y recuperación de una copia previa.
- [ ] Probar que el progreso Emerald y el resto de SaveBlock3 no cambian al escribir estado Kanto.
- [ ] Verificar la compilación con todas las opciones de SaveBlock3 activas que vaya a usar el proyecto.

Esta auditoría reduce la incertidumbre sobre dónde persiste SaveBlock3, pero no demuestra que exista espacio libre suficiente ni que el estado Kanto esté integrado. No se ha modificado el formato de guardado del motor.
