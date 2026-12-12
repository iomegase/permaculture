# Dictionnaire
- `T06-xxx` : profil taxonomique de conception, cultivar et identifiants externes non résolus ; traits numériques de scénario, pas observations. Les `null` signifient non renseigné.
- `G-xx` : modèle de guilde ; coordonnées individuelles en mètres depuis l'angle sud-ouest ; `rayon_projection_scenario_m` est un gabarit, pas l'extension des racines.
- `E06-xxx` : assertion documentaire, contexte et niveau séparés.
- `R06-xx` : référence bibliographique ; DOI absent si non confirmé.
- `C06-xxx`, `REL06-xxx`, `F06-xx` : concepts, relations et fonctions candidates.
- `plant-interactions-candidates.json` : paires de conception non directionnelles pour géométrie ; ne pas injecter comme effets biologiques. `plant-interactions.json` : assertions directionnelles ou au niveau du système, avec contexte.
- `floraison_indicative_mois`, `recolte_indicative_mois` : numéros de mois 1–12, hémisphère nord tempéré, non observés. Vide dans CSV = non renseigné ou non applicable, à résoudre avant automatisation.
- `ph_min/max` : plages horticoles issues des guides pour Ribes et myrtillier cultivé uniquement. Autres pH non renseignés.
- Unités SI en priorité ; L, mois, % selon usage agronomique.
