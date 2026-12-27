# Auditoría de preparación para integrar formas

El script tools/build_form_integration_readiness.py compara formas, Pokédex propio, catálogo Mega, enlaces de motor y manifiesto visual.

Genera inventario y comprobaciones de:
- formas regionales, convergentes y especiales;
- resolución de convergentes y formas especiales contra el Pokédex personalizado;
- especies base regionales y Mega que deben verificarse contra el código upstream;
- diferencias entre enlaces documentados y conceptos gráficos.

No asigna IDs de motor ni genera C. Las especies base ausentes del Pokédex personalizado deben resolverse contra el checkout upstream fijado; no se marcan automáticamente como errores porque pueden existir ya en el motor. El informe no demuestra compilación ni integración.
