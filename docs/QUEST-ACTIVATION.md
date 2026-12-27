# Contrato de activación de misiones

Estado: especificación y simulador de referencia; todavía no integrado en el motor C de Emerald.

## Máquina de estados

- **Bloqueada:** falta al menos una condición previa, el evento de desbloqueo o el acceso a la región.
- **Disponible:** todas las condiciones se cumplieron; se muestra el marcador o aviso, pero no se inicia automáticamente una misión secundaria.
- **Activa:** el jugador aceptó una misión secundaria en su ubicación exacta, o el acontecimiento de historia activó una misión principal.
- **Completada:** todos los objetivos requeridos se registraron y, para una misión legendaria, también se venció al jefe. La recompensa se reclama una sola vez.

## Misiones principales

Se activan automáticamente al recibir su evento de desbloqueo y cuando **todos** los objetivos previos están completados. No necesitan aceptar un encargo. La primera misión comienza con `new_game_started`; las siguientes se enlazan al evento `quest_completed_<id>`. Las ramas de Johto, Hoenn e Islas Sete pueden abrirse en paralelo cuando se cumplen sus propios requisitos. La convergencia interregional exige todas sus ramas indicadas, no solo la última completada.

## Misiones secundarias normales

El diario muestra una pista disponible cuando se han completado todos los requisitos y la región está accesible. El jugador debe hablar con el NPC o examinar el objeto indicado en `start_location_key`; solo entonces se dispara `activation_event` y se activa el primer objetivo. Entrar en el mapa no acepta la misión.

## Misiones legendarias

Además de los requisitos anteriores, requieren que el Atlas legendario esté completado. La interacción con la pista/santuario en la ubicación indicada acepta la expedición. Cada objetivo de investigación se registra con su evento exacto. El jefe solo comienza después de completar todas las pruebas; su despertar se activa durante la introducción de ese combate y dura hasta que termina. Capturar al Pokémon no es requisito para completar el encargo. Las recompensas únicas se conceden una vez por partida.

## Guardado y protección contra duplicados

Guardar al aceptar, después de cada objetivo y al completar. Rechazar eventos fuera de orden, eventos repetidos, interacciones en ubicaciones incorrectas y recompensas ya reclamadas. Tras cargar partida, reconstruir los marcadores a partir de los estados guardados; no volver a activar misiones completadas.

## Implementación pendiente

El runtime Python incluido es un simulador de reglas para validar el contrato. No está conectado a NPC, scripts, mapas, flags, menús ni al guardado real del juego. La integración GBA deberá mapear estas claves lógicas a eventos C y variables de guardado auditadas, con migración versionada y pruebas en emulador.
