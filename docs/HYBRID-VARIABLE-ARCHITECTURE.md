# Arquitectura de variables para el modo híbrido Emerald + FRLG

## Estado

**Bloqueador confirmado en el enlace del prototipo (2026-12-27).** La compilación MAP_VERSION=hybrid incluye scripts y tablas de mapas FRLG, pero falla al enlazar porque los mapas FRLG hacen referencia a variables VAR_* que no están declaradas en la configuración Emerald.

## Causa técnica

En el upstream fijado 2821e2c716f1052d1b58e3b8180cd43a30b8b103, include/constants/vars.h selecciona el conjunto de variables según IS_FRLG:

- En modo FRLG incluye constants/vars_frlg.h.
- En modo Emerald declara el conjunto de variables de Emerald.

El prototipo híbrido compila el ejecutable Emerald, por lo que IS_FRLG sigue siendo falso. Haber habilitado los scripts y los mapas FRLG no hace que sus variables estén disponibles. El enlazador informa referencias no definidas como VAR_MAP_SCENE_VIRIDIAN_CITY_GYM_DOOR, VAR_MAP_SCENE_PEWTER_CITY y VAR_MAP_SCENE_CERULEAN_CITY_RIVAL.

## Por qué no se debe aplicar un alias rápido

No basta con incluir vars_frlg.h sin más. Los dos juegos tienen conjuntos de variables de historia propios y sus identificadores pueden ocupar las mismas posiciones numéricas con significados distintos. Asignar alias indiscriminadamente podría hacer que una escena de Kanto altere el estado de una ciudad de Hoenn, o viceversa. También podría dañar partidas guardadas y causar bloqueos narrativos.

## Trabajo requerido antes de volver a compilar

1. Extraer del upstream fijado todos los VAR_* usados por mapas y scripts FRLG.
2. Extraer las definiciones de variables Emerald y FRLG y construir una tabla nombre/ID.
3. Detectar colisiones numéricas y comprobar el rango real de variables disponible en el sistema de guardado.
4. Diseñar un espacio de variables híbrido no solapado, o adaptar los eventos FRLG a un sistema de estado de mapa propio.
5. Auditar los accesos en scripts, código C, mapas y datos de guardado.
6. Añadir pruebas que demuestren que avanzar una escena FRLG no modifica ninguna variable de historia Emerald.
7. Solo entonces reactivar la compilación híbrida y probar guardado/carga y recorridos de ida y vuelta.

## Alternativa de alcance reducido

Para un primer prototipo jugable, integrar primero una sola localidad de Kanto con eventos mínimos propios y variables nuevas verificadas, en lugar de enlazar todos los eventos FRLG y sus dependencias de historia de una vez.

## Evidencia

La ejecución de GitHub Actions 52053047545 completó compilación de objetos y llegó al enlazador, pero terminó con referencias FRLG VAR_* no definidas. No se generó ni verificó una ROM híbrida. El archivo upstream sin modificar sigue siendo independiente de este prototipo.
