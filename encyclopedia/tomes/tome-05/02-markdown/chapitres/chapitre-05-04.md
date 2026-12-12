# 5.04 — Lumière, interception et microclimat

## 5.04.1 — Mesures radiométriques et modèles

Le rayonnement photosynthétiquement actif (PAR) correspond conventionnellement à la bande spectrale 400–700 nm. Le PPFD exprime le flux photonique incident dans cette bande, en µmol m⁻² s⁻¹. L'intégrale lumineuse journalière (DLI) est la somme sur une journée, en mol m⁻² j⁻¹. Mesurer des lux avec un téléphone renseigne imparfaitement le PAR, car la sensibilité de l'œil n'est pas celle des pigments végétaux et les spectres sont modifiés sous couvert. Un capteur quantique est préférable ; utiliser un capteur de référence simultané au-dessus ou à proximité du couvert.

DLI = Σ(PPFDᵢ × Δtᵢ)/10⁶, avec Δt en secondes. Si 400 µmol m⁻² s⁻¹ sont reçus en moyenne pendant 12 h, DLI = 17,28 mol m⁻² j⁻¹. Ce calcul ne suppose pas un flux constant dans la réalité : la moyenne doit intégrer les variations de la journée.

Le modèle de Monsi et Saeki, traduction de 2005 d'un travail de 1953, relie l'atténuation lumineuse à la quantité de feuilles (R05-08) :

I/I₀ = exp(−k × LAI).

k est un coefficient d'extinction sans dimension ; il dépend notamment de l'architecture foliaire et des conditions radiatives. Avec k = 0,55 et LAI = 3 (hypothèses), la fraction transmise vaut 0,192. Pour un DLI incident de 30, la transmission simplifiée donne 5,76 mol m⁻² j⁻¹. Sous un couvert réel, les trouées, les taches de soleil, la lumière diffuse et les changements de direction du soleil empêchent l'application uniforme de ce résultat à toute la parcelle.

![Figure 5.03 — Sensibilité de la transmission au LAI](../../05-illustrations/svg/figure-05-03.svg)

*Source et lecture : calcul original du modèle exponentiel de R05-08, pour trois coefficients fictifs. L'abscisse est le LAI et non la hauteur du couvert.*

## 5.04.2 — Ombres portées et orientation des rangs

Sur terrain horizontal, la longueur de l'ombre d'un point situé à hauteur H sous un soleil d'élévation α vaut L = H/tan(α). Pour H = 6 m et α = 30°, L = 10,39 m. À 60°, L = 3,46 m. La direction de l'ombre est opposée à l'azimut solaire. Une cime n'est pas un point : le volume de la couronne produit une zone de pénombre et le profil change au cours de la journée. Sur pente, il faut intersecter le rayon avec le terrain et non appliquer la formule sur plan horizontal sans correction.

Dans l'hémisphère Nord aux latitudes tempérées, des rangs orientés nord-sud distribuent souvent l'ombre entre les deux côtés au fil de la journée ; les rangs est-ouest peuvent entretenir un côté plus ombragé lorsque le soleil est au sud. Cette tendance n'est pas une prescription absolue. La pente, le vent dominant, les accès, l'érosion, l'azimut saisonnier et les contraintes de mécanisation peuvent justifier d'autres orientations. Un rang nord-sud ne garantit pas une bonne quantité quotidienne de lumière : les arbres rapprochés et hauts peuvent affecter les deux côtés.

![Figure 5.04 — Ombres géométriques d'un arbre de 6 m](../../05-illustrations/svg/figure-05-04.svg)

*Source et lecture : calcul trigonométrique sur sol horizontal, élévations solaires de 30° et 60° choisies à titre illustratif. Ce n'est pas une simulation climatique.*

## 5.04.3 — Photosynthèse des plantes d'ombre et de lumière

L'assimilation nette ne varie pas linéairement avec le PPFD jusqu'à une intensité arbitraire. À très faible lumière, la respiration peut dépasser l'assimilation ; le point de compensation est atteint quand l'échange net devient nul. Au-delà, la photosynthèse augmente avant de tendre vers une saturation dépendante de l'espèce, de la feuille, de l'état hydrique, de la température et du CO₂. L'ombre modifie aussi le rapport rouge/rouge lointain, qui peut déclencher des réponses de recherche de lumière : allongement, réallocation de biomasse ou réduction de ramification.

Une feuille acclimatée à l'ombre peut avoir une faible respiration et exploiter efficacement un éclairement réduit sans qu'une plante entière conserve un rendement élevé en fruits. Une espèce tolérante à l'ombre en phase végétative n'est pas forcément productive sous couvert fermé. Les besoins de lumière pour l'induction florale, la nouaison, le remplissage des fruits et la constitution des réserves doivent être évalués séparément. Préférer une mesure de récolte annuelle à un jugement fondé sur l'apparence verte.

## 5.04.4 — Protocole d'évaluation du couvert

Tracer des transects perpendiculaires aux rangées, comprenant une mesure proche des troncs, en bordure de couronne, dans l'allée et dans une zone ouverte comparable. Noter le type de capteur, la hauteur, la date, le ciel et le stade foliaire. Enregistrer plusieurs journées par saison (avant feuillaison, pleine feuillaison, après récolte) et répéter les mesures sur plusieurs rangées. Calculer le DLI et son rapport au témoin. Relever parallèlement les rendements et les températures, car un couvert peut réduire un stress thermique tout en limitant le carbone assimilé.

En cas de budget réduit, un quadrillage de photographies hémisphériques calibrées, complété par des mesures ponctuelles simultanées, peut renseigner la géométrie des ouvertures. Il ne remplace pas l'intégration radiométrique quotidienne si l'on souhaite quantifier finement la disponibilité lumineuse. Conserver les données brutes et les métadonnées. Le tome 4 fournit les méthodes générales de cartographie solaire, le tome 3 la physiologie de l'assimilation.

