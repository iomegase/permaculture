# Dictionnaire des données

Encodage UTF-8. Identifiants stables dans ce lot ; ne pas recycler un identifiant supprimé.

| Entité | Clé primaire | Champs |
|---|---|---|
| concepts | id | nom, definition, synonymes (liste), chapitre, source_ids (liste de clés sources) |
| sources | id | auteurs, annee, titre, publication, doi, url, type, acces, limites, date_verification, licence |
| scientific-claims | id | concept_id, source_id, affirmation, niveau_preuve, valeur, unite, statut, conditions, incertitude, acces |
| concept-relations | triplet source_concept, relation, target_concept | statut |

Modèle relationnel : `concept(id PK, ...)`, `source(id PK, ...)`, `concept_source(concept_id FK, source_id FK, PK composite)`, `synonyme(concept_id FK, libelle, PK composite)`, `claim(id PK, concept_id FK, ...)`, `claim_source(claim_id FK, source_id FK, PK composite)`, `concept_relation(source_concept FK, relation, target_concept FK, PK composite)`. Les listes JSON doivent être normalisées lors de l'import. Un futur schéma pourra séparer étude, observation et méthode analytique.

Une valeur null signifie non renseignée ou non applicable selon le contexte ; une chaîne vide dans les métadonnées signifie non extraite. Pour les pourcentages, la valeur 25 signifie 25 %, pas 0,25. Mg = mégagramme = tonne. Les unités agronomiques usuelles (ha, mm, dS/m, cmolc/kg) sont conservées et doivent être normalisées dans l'application cible.

`donnees-agronomiques.csv` contient les résultats quantitatifs de synthèse effectivement extraits ; pas un jeu de données primaires. Les exemples fictifs figurent dans les chapitres et le classeur, pas dans les observations publiées.

## Édition approfondie
`calculs-approfondissement.csv` : chapitre, indicateur, valeur_calculée (numérique), unité, formule lisible, statut (exemple fictif). `sources.json` : verification_lot indique la provenance de la consultation. Les identifiants SOL existants sont conservés ; SOL-036 à SOL-049 complètent les concepts.
