# Estado de integración del motor

El mapa ejecutable `data/project/engine-integration-map.json` rastrea las 30 megaformas originales de la oleada 3 y las 40 formas regionales/convergentes nuevas. Cada una figura explícitamente como no integrada.

## Por qué aún no se genera código C

El repositorio de proyecto no contiene el código fuente de pokeemerald-expansion. La referencia `master` del upstream apunta al commit fijado `2821e2c716f1052d1b58e3e8180cd43a30b8b103`, y se han comprobado en esa rama los archivos y símbolos principales de Mega Evolución. Algunos endpoints de GitHub responden de forma inconsistente al consultar el SHA directamente; por eso se añadió un workflow independiente que hace checkout del SHA exacto y audita el árbol real. Hasta que ese workflow pase, no se considera verificado el checkout de CI ni se genera código C especulativo.

## Orden de integración

1. Verificar el commit fijado con Git y obtener el árbol fuente exacto.
2. Confirmar los puntos de extensión de Mega Evolución y cambio de formas.
3. Asignar IDs libres de especies y objetos.
4. Generar los registros C de especies, formas, piedras, habilidades y movimientos.
5. Crear sprites delanteros/traseros, paletas y animaciones 4bpp.
6. Añadir pruebas de combate, formas, guardado y progresión.
7. Compilar y probar una ROM de desarrollo con una base compatible propiedad del usuario.

El validador `tools/validate_engine_integration_map.py` evita que el catálogo de diseño se presente accidentalmente como contenido integrado.
## Auditoría de preparación de datos

`tools/audit_form_engine_readiness.py` revisa ahora los catálogos reales antes de permitir pasar a registros C. La auditoría distingue tres grupos:

- **20 formas regionales:** todavía no declaran estadísticas base ni habilidad propia en `forms.json`; deben decidirse y balancearse antes de registrar sus formas en el motor.
- **20 especies convergentes:** sus claves apuntan a registros independientes del catálogo de especies, con estadísticas y habilidades disponibles; aún requieren integración como especies y sus recursos gráficos.
- **30 Mega Evoluciones originales:** cada entrada incluye una distribución de +100 puntos de estadísticas, habilidad y piedra conceptual; los identificadores de piedra siguen pendientes de convertirse en constantes de objeto reales.

El inventario visual contiene 70 conjuntos previstos (40 formas alternativas y 30 Mega Evoluciones), pero sus sprites, paletas y animaciones siguen marcados como no creados. La auditoría se ejecuta en CI y reporta estos bloqueos sin fingir que el motor ya los soporta.
