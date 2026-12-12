# PERMACULTURE — tome 11
Édition approfondie, 11 décembre 2026. Partie 17 : bases de données, modélisation informatique et algorithmes.

## Reproduire les calculs
Python 3, bibliothèque standard : `python engine.py` puis `python -m unittest -v test_engine`. Le fichier `scenario.json` ne contient que des candidats abstraits fictifs. L'objectif minimise les consommations normalisées et pénalise le manque d'adéquation ; les seuils ne sont pas validés agronomiquement. Les trois alternatives admissibles sont consignées dans alternatives.csv. Le résultat ne garantit aucun placement spatial : le test géométrique est un module distinct.

`schema.sql` est un prototype SQLite ; ne pas l'appliquer à PostgreSQL sans adaptation. `openapi.json` est un contrat non déployé ; les schémas JSON sont des contrats de démonstration. `make_data.py` requiert jsonschema pour la validation ; aucun appel réseau. Le prototype ne comprend pas une application Next.js complète, ni un catalogue réel de 5 000 taxons, ni un solveur de polygones. Les modèles ne constituent pas une prescription botanique.

La bibliographie fournit des références ciblées repérées sur leurs notices/pages de documentation, sans audit systématique du texte intégral. Le plan de 22 chapitres est une expansion éditoriale des thèmes convenus ; le détail textuel du plan original de la partie 17 n'a pas été retrouvé. Le tome 13 reste réservé au cas de la ferme.
