# PERMACULTURE / Tome 12

Catalogue de préconception de 120 entrées (114 plantes, 6 champignons). Les fiches sont des repères éditoriaux à valider, et non des données de traits vérifiées individuellement. Les deux observations numériques sont des repères horticoles RHS liés au porte-greffe, non des mesures de terrain.

- `catalogue.json` et `catalogue.csv` : mêmes entrées, identifiants internes stables.
- `catalogue.schema.json` : schéma du catalogue candidat, distinct du modèle synthétique du tome 11.
- `traits-observations.json` : observations contextuelles de démonstration documentée; aucun transfert automatique dans les profils.
- `sources.json`, `references.bib` : liens vers les sources et périmètre de consultation.
- `taxon-review.csv`, `coverage-matrix.csv`, modèles de suivi : enrichissement et audit.
- `validate.py`, `staging.sql` : contrôle local et proposition de stockage de préproduction.

Exécuter `python validate.py` après installation de jsonschema. Ne pas importer dans le moteur du tome 11 sans validation des traits, risques et paramètres du scénario. Aucun enregistrement n'est éligible.

`prepare_import.py` produit `staging.jsonl` (lot de préproduction); `scientific-claims.json` contient six assertions ciblées, sans validation globale des fiches.
