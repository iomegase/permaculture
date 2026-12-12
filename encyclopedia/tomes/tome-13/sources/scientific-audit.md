# Audit scientifique et technique — Tome 13

## Périmètre et provenance
- 30 chapitres, 8 sections d'annexes (A, A.2, B, C, D, E, E.2, F), 27 entrées de provenance dont 25 références web publiques et deux dossiers internes.
- Rapport officiel PLUi du 11 novembre 2026, publié le 16 novembre : consultation ciblée du texte et captures des pages imprimées 33-34 (YDE/7). Conclusions motivées : extrait page 11. Aucun acte final d'approbation ou avis CDPENAF individuel n'a été vérifié.
- Méthode de revue ciblée et non systématique. Publications scientifiques consultées à partir des résumés/notices ; aucune expertise scientifique indépendante.
- Pas de relevé topographique ni de géométrie parcellaire, pas de résultats d'analyse de sol, pas de débit mesuré ou d'essai de pompage, pas de données de station climatique extraites, pas de devis contractuels. Les cartes sont remplacées par un schéma de flux non géographique. Surfaces déclarées et estimations distinctes.

## Contrôles effectués
- PDF : 43 pages, 40 signets, 66 annotations de liens ; planches contact examinées sur toutes les pages. Le sommaire est interactif. Les références externes ont été identifiées dans les résultats de recherche, sans test de toutes les URLs depuis le PDF.
- Modèle Python : six assertions de régression du scénario de référence ; simulations eau, fourrage, alimentation, économie et tourisme exportées en JSON/CSV.
- XLSX : huit feuilles (Hypotheses, Foncier, Eau, Panier, Fourrage, Economie, Tourisme, Sources). 187 cellules numériques des blocs de résultats comparées aux résultats Python sans écart au seuil de 1e-6 ; scan des erreurs de formule négatif sur les valeurs de base. Aperçu de la feuille Eau contrôlé. Pas de test exhaustif des entrées invalides ou des autres logiciels tableurs.
- Foncier : 130 000 m² dans le scénario de répartition ; 30 000 m² agricoles bruts, zone humide hypothétique comprise. Périmètre touristique non ajouté. Parcelles inconnues conservées sans valeur.

## Limites d'interprétation
Le scénario ne démontre ni autonomie complète ni viabilité économique. Il exclut recettes touristiques dans la base et ne calcule pas une trésorerie bancaire intégrale. Valeurs de rendement, prix, coûts, composition nutritionnelle et besoin d'eau illustratives ; pas de prescriptions de ration, d'assainissement, de construction ou de traitement thermique. Les décisions restent conditionnées aux validations professionnelles et aux documents opposables.
