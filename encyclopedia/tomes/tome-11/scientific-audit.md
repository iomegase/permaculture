# Audit du tome 11
- 22 chapitres développant les thèmes précédemment convenus. Les sous-items exacts du programme initial de la partie 17 n'ont pas été retrouvés : la matrice suit le plan éditorial reconstitué.
- 24 références documentaires identifiées à partir de résultats web institutionnels et notices d'articles. Ce n'est pas une revue systématique, ni un audit intégral de chaque publication. Les informations scientifiques ne sont pas garanties pour tous les taxons.
- 25 tests unitaires exécutés avec succès après correction de l'attendu de l'optimum : A+C+D consomme 19 m², 60 € et 9 unités d'eau fictives. Les trois alternatives admissibles sont calculées séparément. Le test de placement est indépendant. Aucun test de performance à 5 000 taxons ni validation empirique.
- Contrats JSON Schema validés par jsonschema sur les sept fiches synthétiques et le scénario ; le contrat OpenAPI est documentaire et non testé contre un serveur. Le schéma SQLite a été exécuté en mémoire et les clés étrangères contrôlées.
- Modèles, poids, marges et rôles sont des hypothèses. Les unités d'eau sont abstraites et ne sont pas des litres. Les scores ne sont pas des probabilités. Les données réelles restent à acquérir et valider avant production.
- Limites du code : énumération limitée à 18 candidats, contrôles JSON séparés de l'exécutable, géométrie circulaire plane seulement, aucune intégration Next.js, PostgreSQL, API externe ou IA opérationnelle.

- PDF : 31 pages rendues et examinées sur planches contact, 29 signets, 67 liens internes aux destinations valides, 25 liens externes non testés individuellement. Aucun débordement de bloc détecté.
