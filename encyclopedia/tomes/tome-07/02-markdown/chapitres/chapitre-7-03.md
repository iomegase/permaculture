# 7.03 — Planches permanentes, ergonomie et infrastructure

## Dimensionnement de la surface réellement cultivée

Soient n planches, de largeur b et longueur L, séparées par une allée de largeur a. Avec n−1 allées internes, une marge latérale m de chaque côté et une tournière t à chacune des extrémités, la surface nette est Aₙ = n × b × L ; l'emprise du bloc est Aᵦ = [n × b + (n−1) × a + 2m] × (L + 2t). La fraction cultivée est Aₙ/Aᵦ. Ces dimensions doivent être compatibles avec le matériel, le transport des caisses et le rayon de braquage, ainsi qu'avec les besoins d'accès en cas d'urgence.

Exemple de plan : 10 planches de 1,20 m × 20 m, allées de 0,45 m, marges de 0,50 m, tournières de 2 m. La largeur totale est 17,05 m, la longueur totale 24 m, l'emprise 409,2 m² et la surface nette 240 m², soit 58,65 %. Sans marges ni tournières, on obtiendrait 321 m² et 74,77 %. Les deux pourcentages sont valides pour des dénominateurs différents. Pour un bilan d'exploitation, ajouter serre, stockage, lavage, pépinière, compostage, voies d'accès et haies. La surface nette ne représente pas l'ensemble du système.

![Figure 7.02 — Bloc de dix planches à l'échelle](../05-illustrations/svg/figure-07-02.svg)

*Source et lecture : Plan original calculé, hypothèses de 1,20 m, 0,45 m, marges 0,50 m et tournières 2 m. Les cotes sont en mètres ; nord illustratif.*

## Organisation de l'activité

Un système efficient réduit les manutentions inutiles. Le flux des plants part de la pépinière vers la parcelle ; le flux des récoltes va vers le lavage, le conditionnement et la zone fraîche. Les matières brutes et les effluents suivent un circuit séparé des produits prêts à la vente. Les itinéraires d'irrigation doivent éviter des traversées de chemins dangereuses ou gênantes. Prévoir des zones de retournement, un point d'eau et des outils regroupés près des surfaces à intervention fréquente.

La largeur de la planche résulte de la portée de l'opérateur depuis les allées et de la largeur de travail des outils. Une planche trop large encourage le piétinement ; une planche trop étroite augmente la proportion d'allées. Une longueur uniforme facilite les bâches, tuyaux et enregistrements, mais ne doit pas imposer des tracés favorisant le ruissellement ou ignorer le relief. Sur terrain en pente, suivre le diagnostic hydrologique (tome 4), prévoir une évacuation contrôlée des eaux et ne pas créer de barrage non dimensionné.

Les allées peuvent être enherbées, couvertes de matériaux organiques ou maintenues sur un sol stabilisé. Le choix dépend du passage, de l'humidité, du risque de propagation des herbes et des besoins de tonte. Une allée enherbée apporte du carbone et peut protéger le sol mais concurrence éventuellement les bordures. Des copeaux épais peuvent gêner le déplacement des petites roues. Les allées ne doivent pas devenir des chemins d'écoulement concentré. Maintenir une traçabilité des matières importées.

## Calcul de densité et de capacité

Pour r lignes de semis de longueur utile Lᵤ et un espacement intra-rang e, le nombre théorique est r × Lᵤ/e ; arrondir en fonction des extrémités et du dispositif réel. Exemple : trois rangs de laitues sur 20 m, 0,30 m entre plants, donnent environ 198 plants si chaque rang comprend 66 emplacements, hors marges. Avec 90 % de réussite jusqu'à récolte et une masse commercialisable moyenne de 0,30 kg par plant, production indicative = 53,46 kg (2,23 kg/m² de planche). Ce résultat est calculé et non mesuré ; adapter à la variété et à la saison.

**Protocole.** Tester d'abord un bloc, chronométrer les opérations, vérifier passage du chariot chargé, accès au milieu de la planche, compatibilité du semoir et position de la ligne d'eau. Mesurer les distances réelles avant de commander bâches, goutteurs ou voiles. Prévoir une nomenclature stable : bloc B01, planche P01, culture et cycle. Chaque enregistrement associe date, surface physique, surface récoltée et quantité. Le fichier `planification-cultures.csv` illustre une traçabilité par planche.

**Références :** R07-05, R07-06, R07-07 ; voir tomes 4 et 10. Les modèles géométriques de ce chapitre sont des constructions originales.
