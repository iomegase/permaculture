# PERMACULTURE — tome 10

Édition approfondie, 11 décembre 2026. Le PDF individuel est le document de référence. Le manuscrit Markdown contient les chapitres et les sept tableaux principaux ; annexes-detaillees.md complète la transcription du PDF. Les scripts et figures permettent la reproductibilité éditoriale.

- `modeles-calcul.xlsx` : 7 modèles avec formules + guide, entrées illustratives modifiables.
- `panier.csv`, `scenarios.csv`, `stock.csv`, `eau.csv`, `pv.csv`, `economie.csv`, `tresorerie.csv` : tableaux principaux.
- `reperes-nutritionnels.csv` : valeurs de référence ANSES (S10-03), non données mesurées.
- `sensibilite-eau.csv`, `batterie-journaliere.csv`, `travail-mensuel.csv`, `ateliers.csv` : simulations complémentaires.
- JSON : concepts, relations, assertions et provenance bibliographique. Couverture et audit : CSV/Markdown.

## Dictionnaire et conventions
Suffixes `_kg`, `_m2`, `_m3`, `_kwh`, `_eur`, `_h` : kilogrammes, mètres carrés, mètres cubes, kilowattheures, euros, heures. `_kcal` : kilocalories alimentaires. Les coefficients, taux et fractions sont des nombres décimaux sans unité. `surface_nette_m2` = surface productive ; `surface_fonciere_m2` = surface nette/fraction productive. `fraction_utile` inclut les pertes retenues dans le scénario ; `coefficient_transformation` exprime la masse finale par kg utile. Les teneurs `kcal_kg_final`, `proteines_g_kg_final`, `lipides_g_kg_final` portent sur le produit final et sont fictives. `deficit` désigne la demande non servie. `usage_local_max` est une borne supérieure mensuelle, non une mesure réelle d'autoconsommation. Les soldes de trésorerie négatifs signalent un besoin de financement. `resultat_economique` déduit le travail valorisé et l'amortissement, sans calcul fiscal. Les dates, prix et rendements de simulation n'ont pas de provenance empirique ; seuls les repères ANSES du CSV correspondant sont des données de référence externe.

Les CSV sont UTF-8 avec BOM pour faciliter l'ouverture dans un tableur. Les séparateurs sont des virgules ; les nombres décimaux utilisent un point. Les identifiants S10 relient les références. Exécuter `python model.py`, puis `python build.py` dans un environnement avec ReportLab, Matplotlib, Pillow et polices Lato pour regénérer le PDF et les données.
