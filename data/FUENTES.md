# Fuentes de los pesos por raza

## razas_perro.json (kg)
- AKC Breed Weight Chart: https://www.akc.org/expert-advice/nutrition/breed-weight-chart/ (libras convertidas a kg).
  Correcciones de errores de la tabla según las fichas AKC: beagle (hasta 30 lb), bóxer (machos 65-80, hembras ~15 lb menos), caniche estándar (machos 60-70, hembras 40-50).
  Las filas con el mismo valor mínimo y máximo se muestran como "≈"; chihuahua, maltés, yorkshire, bulldog francés, pequinés, toy ruso y manchester toy como "hasta".
- Razas españolas: estándares FCI (fci.be/Nomenclature/Standards/…-es.pdf) y RSCE (rsce.es/images/rsce/RREE/…). Presa canario: FCI 346.
  Sin peso en el estándar: galgo español, podenco canario, perdiguero de Burgos, sabueso español, gos d'atura, villano de las Encartaciones (BOPV 2018).

## razas_gato.json (kg)
- Fichas de raza TICA (tica.org/breed/…), recuadro "At a Glance" (Adult males / Adult females). En Maine Coon y Ocicat se usa la unión del recuadro y el texto de la ficha, que no coinciden. Serengeti: valores del texto.
- Si TICA no da cifra: fichas GCCF (gccfcats.org/getting-a-cat/choosing/cat-breeds/…).
- Complexiones (en pages/peso_ideal_gato.py): Kienzle y Moik, Br J Nutr 2011;106 Suppl 1:S113-5 (medias de gatos con condición corporal 5).
