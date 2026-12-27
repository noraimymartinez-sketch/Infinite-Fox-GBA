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
