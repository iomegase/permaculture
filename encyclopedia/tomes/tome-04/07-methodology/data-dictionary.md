# Dictionnaire

- concepts.json : id, libelle, définition si présente, chapitres (référence textuelle), sources (liste d’IDs), statut, niveau_preuve si applicable.
- concept-relations.json : id, source_id et cible_id (clés de concepts), relation textuelle directionnelle.
- scientific-claims.json : id, sujet, affirmation, niveau_preuve, sources (clés), limites.
- ecological-functions.json : id, libellé, mécanisme, limites, sources.
- sources.json : id, auteurs, année (null si non confirmée), titre, URL, DOI (null si non confirmé), type, niveau d’accès, licence, date de consultation.
- donnees-agronomiques.csv : variable, entité, valeur, unité, bornes, incertitude, type, contexte, taille de l’échantillon, provenance; cellule vide = non disponible/non applicable, jamais zéro implicite.
- simulation-stockage.csv : série fictive, volumes en m³, pluie en mm, conservation contrôlée.
- coverage-matrix.csv : une entrée par sujet initial des parties 5 et 6; le nombre de sources identifiées est celui des références associées au chapitre, pas celui d’une revue exhaustive par sujet.

Normalisation relationnelle : tables concepts, sources, assertions, relations, fonctions; tables de liaison concept_source, claim_source et fonction_source. Ne pas fusionner automatiquement les synonymes entre tomes sans table d’alignement.
