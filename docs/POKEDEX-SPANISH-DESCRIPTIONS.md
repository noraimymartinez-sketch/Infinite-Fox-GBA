# Descripciones de Pokédex en español

El catálogo contiene 49 especies. Se completaron las 14 descripciones que faltaban: ocho especies convergentes originales y seis legendarios asociados a los despertares.

Las entradas nuevas describen rasgos y comportamiento de forma breve, sin declarar que los sprites, eventos o efectos de combate estén implementados. La validación del catálogo ahora exige una descripción española de al menos 20 caracteres en cada especie.

Comprobación local:

```sh
python tools/validate_species_data.py
python -m unittest discover -s tests -p 'test_species_data.py' -v
```

Este cambio completa el texto de la Pokédex de datos, no la integración en el menú de la ROM.
