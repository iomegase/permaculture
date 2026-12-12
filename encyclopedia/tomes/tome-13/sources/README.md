# PERMACULTURE — Tome 13 : La Ferme des Amandèches

Édition de conception, 12 décembre 2026. Le PDF constitue l'ouvrage principal. Ce dossier contient les hypothèses, modèles reproductibles et registres de collecte nécessaires à l'intégration dans l'application PERMACULTURE.

## Utilisation
- Lire `tome-13-ferme-des-amandeches.pdf` : 30 chapitres, annexes et bibliographie.
- Ouvrir `tome13-modeles-calcul.xlsx` : modifier les paramètres de simulation (en bleu) ; les résultats sont calculés. Les feuilles Sources et Hypotheses expliquent leur provenance. Les valeurs sont des hypothèses et non des données terrain.
- Modifier `hypotheses.json`, puis lancer `python modeles.py` depuis le répertoire des sources. Le script régénère `resultats.json` et six CSV. Les six assertions sont des tests de régression du scénario initial : adapter les résultats de référence si les entrées sont modifiées.
- `manuscrit.md` : source rédactionnelle. `generate.py` : source de génération du PDF (nécessite reportlab et polices DejaVu Sans installées, non fournies).
- `parcelles.csv` : registre initial déclaratif, pas de géométrie ni bornage.
- Les sept registres `observations-*` et `suivi-*` sont des modèles vides à renseigner, non des observations déjà effectuées.
- `sources.json`, `references.bib`, `coverage-matrix.csv` et `scientific-audit.md` : provenance et limites.

Aucune autorisation administrative, étude technique d'exécution ou validation agronomique indépendante n'est produite. Le modèle financier ne comprend pas toutes les charges nécessaires à une décision bancaire.
