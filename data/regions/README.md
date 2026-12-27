# Catálogo y campaña regional

El proyecto está diseñado como una aventura continua de ocho regiones: Kanto, Johto, Hoenn, Islas Sete, Sinnoh, Teselia, Kalos y Alola.

- `regions.json`: catálogo y orden regional.
- `progression-plan.json`: hitos y puertas de desbloqueo.
- `eight-region-campaign-plan.json`: estructura narrativa y orden de campaña.
- `expansion-zones.json`: zonas opcionales propuestas para las ocho regiones.
- `sevii-islands-plan.json`: diseño específico del archipiélago de las Islas Sete.
- `*-route-plan.json`: planes de ruta y gimnasios actualmente detallados para Kanto, Johto y Hoenn.

Todo lo anterior es diseño y datos validados. Los mapas, ciudades, interiores, encuentros, NPC, entrenadores, scripts, medallas, viajes y eventos de las ocho regiones todavía deben integrarse en el motor y probarse en una ROM.

Ejecuta `python tools/validate_regions_data.py` y `python tools/validate_progression_plan.py` para validar el catálogo y la progresión.
