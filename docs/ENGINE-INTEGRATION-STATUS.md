# Estado de integración del motor

El mapa ejecutable `data/project/engine-integration-map.json` rastrea las 30 megaformas originales de la oleada 3 y las 40 formas regionales/convergentes nuevas. Cada una figura explícitamente como no integrada.

## Por qué aún no se genera código C

El repositorio de proyecto no contiene el código fuente de pokeemerald-expansion. Tampoco se ha confirmado localmente que el commit configurado en los scripts pueda resolverse mediante Git. Crear constantes de especies u objetos sin inspeccionar el checkout exacto podría producir colisiones o datos incompatibles. Por eso la etapa actual automatiza el seguimiento de integración, no fabrica código fuente especulativo.

## Orden de integración

1. Verificar el commit fijado con Git y obtener el árbol fuente exacto.
2. Confirmar los puntos de extensión de Mega Evolución y cambio de formas.
3. Asignar IDs libres de especies y objetos.
4. Generar los registros C de especies, formas, piedras, habilidades y movimientos.
5. Crear sprites delanteros/traseros, paletas y animaciones 4bpp.
6. Añadir pruebas de combate, formas, guardado y progresión.
7. Compilar y probar una ROM de desarrollo con una base compatible propiedad del usuario.

El validador `tools/validate_engine_integration_map.py` evita que el catálogo de diseño se presente accidentalmente como contenido integrado.
