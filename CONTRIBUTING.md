# Contribuer

- Modifier les tomes dans `encyclopedia/tomes/tome-NN/`, sans changer leur arborescence interne.
- Ne jamais modifier `data/raw/`. Après l'ajout d'un jeu de données, régénérer `data/manifests/raw.sha256`.
- Parcours des données : `raw` → `staging` → `canonical` (après validation) → `exports`.
- Citer une source pour chaque affirmation ou valeur ajoutée.
- Vérifier les droits avant de publier des données ou des photos de tiers.
- Lancer `sh tests/run_all.sh` et compléter `CHANGELOG.md`.
