# 6.09 — Moteur de compatibilité multicritère : modèle explicable

## Architecture et principe de séparation

Un moteur de recommandation végétale doit séparer quatre objets : (1) admissibilité du taxon sur une zone, (2) compatibilité géométrique et hydrique d'un assemblage, (3) interactions biologiques documentées, (4) utilité pour l'utilisateur. Une note élevée d'utilité ne doit jamais être interprétée comme une démonstration de bénéfice biologique. Les contraintes éliminatoires ne sont pas moyennées. Une donnée absente ne vaut ni zéro ni un. Une étude de niveau A sur les bandes fleuries ne rend pas les 150 couples de ce corpus de niveau A ; les liens entre plantes, insectes et résultats doivent être conservés à leur niveau de granularité.

Pour chaque critère j, définir une utilité u_j dans [0;1], une pondération w_j positive et une qualité documentaire q_j séparée. Les critères envisagés comprennent lumière, eau, pH/sol, climat, espace, production, phénologie, pollinisation, services souhaités, travail et risque d'expansion. Les fonctions de transformation doivent être versionnées : par exemple une préférence trapézoïdale avec intervalle optimal [a,b] et tolérance [l,h], u=0 hors [l,h], u=1 dans [a,b], interpolation linéaire sur les marges. La tolérance et l'optimum ne peuvent pas être inventés pour un taxon ; s'ils sont inconnus, la note reste nulle au sens informatique (null), pas égale à zéro.

Score descriptif sur critères connus : S_connu = Σ_known(w_j u_j)/Σ_known(w_j). Couverture C = Σ_known w_j/Σ_all w_j. Borne basse S_min = Σ_known(w_j u_j)/Σ_all w_j ; borne haute S_max = S_min+(1−C). Ces bornes représentent les extrêmes possibles si les utilités inconnues sont comprises entre 0 et 1, non un intervalle de confiance statistique. Si aucun critère n'est connu, S_connu est indéfini, C=0 et l'intervalle est [0;1]. Pour un filtre essentiel inconnu, le statut reste en attente indépendamment du score. Les poids sont des préférences de projet, pas des constantes scientifiques.

### Exemple calculé

| Critère | Poids | Utilité A | Utilité B |
|---|---:|---:|---:|
| Lumière | 0,25 | 0,8 | 0,7 |
| Eau | 0,25 | 0,6 | 0,8 |
| Sol | 0,20 | 0,9 | 0,7 |
| Production | 0,20 | 0,9 | 0,6 |
| Travail | 0,10 | inconnue | 0,8 |

A : numérateur connu 0,71 ; couverture 0,90 ; S_connu=0,789 ; intervalle [0,71;0,81]. B : score 0,715, couverture 1 et intervalle ponctuel [0,715;0,715]. A peut être meilleur ou moins bon que B ; le classement robuste est indéterminé car les intervalles se recouvrent. La mesure du travail peut départager. Si A échoue à un filtre dur (par exemple espèce interdite dans la zone), il est exclu même si son intervalle paraît favorable. Ces valeurs sont fictives et servent à vérifier le calcul.

## Paires, groupes et interactions d'ordre supérieur

Le moteur ne doit pas supposer que la compatibilité de A avec B et de B avec C implique A avec C, ni que les effets des six paires d'une guilde de quatre espèces s'additionnent. Les ressources partagées créent des interactions non linéaires ; un effet dépend de la densité totale et de la distribution. Le moteur peut calculer la distance minimale entre individus, l'enveloppe des couronnes et le nombre d'espèces demandant la même hydrozone. Les scores d'interaction biologique restent indépendants et ne sont ajoutés que lorsque l'étude correspond à la cible, au contexte et au résultat recherché. Le fichier des interactions documentées comporte des références spécifiques ; le fichier des 150 couples candidats ne contient aucune fausse relation démontrée.

## Optimisation et contraintes

Pour un ensemble de sites discrets z et candidats i, une variable x_iz vaut 1 si i est implanté en z. Les contraintes imposent au plus un candidat par site, une enveloppe géométrique acceptable, l'eau disponible, le budget, l'accès et les pollinisateurs nécessaires. Deux sites incompatibles peuvent être soumis à x_iz+x_jw≤1. Les objectifs peuvent maximiser les utilités connues et la couverture de fonctions, tout en minimisant le coût, l'eau et les incertitudes. Une somme pondérée est une option, mais un front de Pareto (variantes non dominées) permet de montrer les compromis entre objectifs. Ne pas compter deux fois une fonction liée à un même processus, par exemple couverture et suppression des adventices si l'une sert d'indicateur à l'autre. Le prototype Python livré implémente le score borné, les filtres, le jeu de couronnes et la compatibilité temporelle ; il ne prétend pas résoudre une optimisation spatiale complète ou prédire les rendements.

