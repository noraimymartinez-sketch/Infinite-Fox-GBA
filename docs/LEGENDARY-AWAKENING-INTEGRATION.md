# Prototipo de despertares legendarios

El catálogo de formas, habilidades y movimientos define los datos de combate para los siete despertares nuevos. tools/legendary_awakening_runtime.py implementa una máquina de estados de referencia comprobable: activa el despertar al comenzar un combate de jefe, permite activación con reliquia equipada en un combate compatible y revierte la forma al finalizar.

Este módulo es una simulación Python para verificar reglas y no está conectado al motor C de pokeemerald-expansion. El repositorio contiene herramientas y datos, pero no el árbol de código fuente del motor. Por ello no se han modificado las rutinas reales de batalla ni se ha generado una ROM.

Los sprites y animaciones tienen una especificación GBA de 4bpp, lienzos de 64x64, paletas de 16 colores y secuencias de entrada, reposo, ataque y reversión. Los PNG, paletas y datos binarios de animación todavía deben producirse y convertirse al formato del motor.
