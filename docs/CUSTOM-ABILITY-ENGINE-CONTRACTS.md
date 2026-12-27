# Contratos propuestos para siete habilidades personalizadas

Se identificaron siete habilidades usadas por especies del proyecto que no tienen símbolo en el enum de habilidades del commit upstream fijado. Este documento traduce sus descripciones a propuestas de comportamiento comprobables y registra qué especies las usan.

## Importante

Los disparadores, porcentajes y duración son **propuestas de balance**, no reglas aprobadas ni código funcional. En particular, la detección de noche en combate debe comprobarse en el motor antes de aceptar Guardia lunar. Las siete habilidades siguen sin símbolos/handlers C, registro en el motor ni pruebas de batalla reales.

## Auditoría

Ejecutar:

```sh
python tools/validate_custom_ability_contracts.py
python -m unittest discover -s tests -p 'test_custom_ability_contracts.py' -v
```

El validador compara los contratos con el catálogo de habilidades y las especies que los declaran. No valida ni simula los efectos en combate.

## Decisiones pendientes

- Aprobar o ajustar los valores propuestos.
- Verificar si cada efecto puede expresarse con los hooks de batalla existentes.
- Añadir símbolos al enum y handlers C solo después de aprobar el diseño.
- Crear pruebas unitarias de batalla para cada interacción, incluyendo sustitutos, protección, cambios de forma, turnos y cambios de estado.
