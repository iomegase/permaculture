# Dictionnaire des données — Tome 07
UTF-8 ; CSV séparé par virgules, guillemets standard ; dates ISO 8601 ; nombres en notation décimale à point. JSON : null = non renseigné ou non extrait, jamais zéro implicite. Identifiants préfixés par type et tome, stables au sein de cette livraison.

| Fichier | Clé et contenu |
|---|---|
| concepts.json | id C07 ; libellé, définition, chapitres |
| concept-relations.json | id ; subject_id, object_id, relation |
| ecological-functions.json | id F07 ; définition, concepts liés, limites |
| scientific-claims.json | id CL07 ; assertion, source_ids, niveau, contexte, limites |
| sources.json | id R07 ; auteurs, année, titre, publication, URL, DOI, accès et limites |
| quantitative-evidence.json | id Q07 ; source_id, indicateur, valeur, unité, nature, contexte, incertitude |
| cover-crop-candidates.json | id CC07 ; taxon, famille, fenêtre, fonction, vigilance ; dose inconnue |
| crop-plan-example.json | id bloc-planche-cycle ; dates, occupation, surface, hypothèse de récolte |
| amendment-scenarios.json | id AM07 ; unité physique, teneurs élémentaires, coefficient, coût hypothétiques |

P et K exprimés en éléments sauf mention explicite d’équivalents oxydes. MS = matière sèche ; KeqN = fraction hypothétique d’azote efficace sur le cycle. Les scénarios ne sont pas des analyses ni des données de marché. Les tables de suivi vides sont des gabarits de collecte, pas des observations.
