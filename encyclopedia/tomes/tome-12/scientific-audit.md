# Audit du tome 12

- 120 profils candidats (114 plantes, 6 champignons), 12 groupes, 30 sources générales identifiées.
- 64 pages générées.
- 120 validations JSON Schema; identifiants uniques, références de sources existantes.
- 0 identifiant externe résolu; 0 profil vérifié champ par champ; 0 profil éligible au moteur.
- 2 repères horticoles contextuels. Les valeurs d’exemple ne sont pas importées.
- Revue documentaire ciblée, pas de validation indépendante, ni de vérification individuelle de toutes les assertions.
- SQL non exécuté sur PostgreSQL. Plan reconstruit à partir des thèmes connus.

- Contrôle visuel des 64 pages par planches contact; 174 annotations de lien et 25 signets; destinations internes valides. Tous les identifiants de fiches figurent dans le PDF et les exports CSV/JSON.
- 6 assertions documentaires ciblées supplémentaires, distinctes des profils candidats. 120 enregistrements JSONL de staging préparés sans connexion à une base.
