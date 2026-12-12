# 4.01 — Concevoir un système agricole : objectifs et diagnostic initial

## Résumé scientifique

Le design permaculturel est une démarche de conception et de gestion adaptative, non une technologie dont l'efficacité serait intrinsèque. Il associe la connaissance du milieu, l'organisation spatiale, la gestion des ressources et le suivi des résultats. L'eau est une contrainte transversale : son cheminement détermine en partie les risques d'érosion, les possibilités d'irrigation et la conservation des habitats. L'objectif est de produire un système vérifiable par des mesures, économiquement réalisable et écologiquement acceptable. Les méthodes de conception décrites au tome 1 sont ici transformées en opérations de terrain.

## Définir les frontières du système

Le périmètre cadastral ne correspond ni au bassin d'alimentation d'une source ni au bassin versant topographique. Distinguer quatre frontières : foncière (propriété et servitudes), physique (écoulements, relief, flux de vent), opérationnelle (trajets, accès, équipements) et écologique (continuité des habitats, dépendance aux ressources externes). Un aménagement dans une parcelle peut modifier le débit ou la qualité de l'eau en aval. La responsabilité ne s'arrête donc pas à la limite du plan.

Une conception robuste commence par un cahier d'objectifs exprimés en unités : kg de produits commercialisables/an, m³ d'eau prélevés/an, heures de travail/mois, euros d'investissement, taux de couverture du sol, surface d'habitat préservée. Les critères non négociables sont examinés séparément : sécurité, droits d'accès, protection des milieux, disponibilité de la ressource, qualité sanitaire et obligations réglementaires. Il n'est pas admissible de compenser une interdiction ou un risque grave par une meilleure note économique.

## Inventaire préalable

| Couche | Acquisition | Décision associée |
|---|---|---|
| Foncier | Cadastre, bornage si nécessaire, titres, servitudes | Surface utilisable, accès, limites |
| Relief | MNT, nivellement, profils, points bas | Écoulement, circulation, terrassement |
| Sol | Fosses, horizons, granulométrie, compaction, analyses | Cultures, infiltration, réserve utile |
| Eau | Pluies, sources, puits, exutoires, débit, niveau piézométrique | Ressource, stockage, contraintes |
| Climat | Séries météo, vent, gel, rayonnement, humidité | Implantation, protection, saisonnalité |
| Végétation | Inventaire d'espèces, dimensions, état, habitats | Conservation, ombre, biomasse |
| Usage | Trajets, engins, récoltes, compost, déchets | Ergonomie, dimensionnement |
| Risques | Inondation, instabilité, pollution, réseaux enterrés | Zones d'exclusion ou expertise |

Le relevé doit indiquer la date, la précision, le système de coordonnées, l'instrument, l'auteur, les limites d'accès et les valeurs manquantes. Une carte sans métadonnées peut devenir dangereuse lorsqu'on la transforme en plan d'exécution. En France, les référentiels IGN RGE ALTI et MNT LiDAR HD fournissent une base altimétrique (R04-05, R04-06). Le pas d'une grille n'est pas la précision verticale de chaque point. Les ouvrages, fossés étroits et remblais récents exigent un contrôle de terrain.

## Protocole d'observation

1. Délimiter les unités homogènes selon le relief, les sols, l'usage et la végétation ; attribuer un identifiant à chaque unité.
2. Consigner les infrastructures existantes et leurs conditions d'entretien. Photographier les points fixes avec direction et date, sans confondre photographie et mesure.
3. Visiter le site après une pluie modérée puis, sans s'exposer aux crues, après un événement intense. Repérer traces de ruissellement, dépôts, zones saturées, sorties de drains et exutoires.
4. Effectuer un relevé de pente et des profils représentatifs ; localiser les incertitudes et demander une intervention spécialisée si la topographie commande un ouvrage à risque.
5. Décrire les sols par horizon, puis échantillonner séparément les unités. Voir tome 2 pour les méthodes de prélèvement et de diagnostic.
6. Établir un calendrier : mesures de débit et de température toute l'année, observation des ombres aux saisons extrêmes, état des accès en période humide, pics de travail à la récolte.
7. Établir une carte des contraintes avant tout plan d'implantation. Préserver les habitats sensibles et les arbres structurants tant que leur gestion n'a pas été étudiée.

**Exemple calculé.** Une parcelle fictive de 100 × 80 m couvre 8 000 m² (0,8 ha). En excluant une bande écologique de 800 m², des accès de 600 m² et une zone humide de 900 m² sans chevauchement, la surface restante est de 5 700 m². Ce n'est pas encore la surface productive : les chemins internes, les structures et les zones de sécurité seront déduits ultérieurement. Un SIG doit calculer l'union des surfaces exclues et non additionner des polygones qui se recouvrent.

**Preuves et limites.** Les techniques de relevé et de calcul géométrique sont établies. La hiérarchie des objectifs reste une décision humaine. Il n'existe pas de preuve générale qu'un protocole de design donné surpasse tous les autres. Le résultat doit être apprécié sur des indicateurs de performance comparables avant et après intervention.

# 4.02 — Cartographie, topographie et hydrologie spatiale

## Représentations du terrain

Un modèle numérique de terrain (MNT) représente l'altitude du sol, tandis qu'un modèle numérique de surface peut inclure végétation et constructions. Une orthophotographie est une image corrigée des déformations géométriques ; une carte cadastrale renseigne le parcellaire mais ne remplace pas un bornage juridique. Utiliser un système projeté métrique adapté au territoire, consigner le référentiel vertical, puis superposer les couches en vérifiant leur alignement. La pente, l'exposition et les courbures sont des dérivés du MNT : leurs erreurs augmentent lorsque l'on calcule des différences sur des cellules très petites ou bruitées.

La pente est le rapport entre dénivelé et distance horizontale. Elle s'exprime en pourcentage ou en angle, mais les deux valeurs ne sont pas interchangeables.

> pente (%) = 100 × Δz / L ; angle (°) = arctan(Δz / L) × 180 / π.

Sur 40 m horizontaux, une différence d'altitude de 2 m donne 5 %, soit environ 2,86°. La distance mesurée sur la pente vaut √(40² + 2²) = 40,05 m. Sur une carte à l'échelle 1:500, 1 cm représente 5 m ; 40 m occupent 8 cm. Un plan imprimé redimensionné peut perdre cette propriété : ajouter systématiquement une échelle graphique.

## Courbes de niveau, crêtes et talwegs

Les courbes de niveau unissent les points d'altitude identique. Un espacement faible indique généralement une pente plus forte à équidistance constante. Les lignes de crête séparent les bassins topographiques ; les talwegs correspondent aux lignes basses où convergent les écoulements. Le plus fort gradient descend perpendiculairement aux courbes de niveau, dans un terrain lisse. Ce raisonnement ne suffit pas lorsqu'un fossé, un muret, une buse ou une route impose un chemin différent.

La surface contributive d'une cellule désigne l'aire située en amont qui peut y envoyer de l'eau. Un algorithme D8 affecte un écoulement à l'un des huit voisins selon la descente maximale ; un algorithme à directions multiples distribue l'écoulement. Remplir numériquement les dépressions peut être utile pour éliminer les erreurs de terrain, mais efface aussi de vraies zones de rétention. Conserver un MNT brut et un modèle hydrologiquement corrigé ; documenter les modifications. Ne pas traiter une simulation d'accumulation comme une mesure de débit : infiltration, stockage, état du sol et pluie sont absents d'un modèle de relief seul.

## Mesure et implantation

Un niveau optique ou laser, une mire, un niveau à eau ou un cadre en A calibré permettent des relevés locaux. Pour une implantation à faible pente, fermer le cheminement sur un repère stable et comparer le dénivelé obtenu à la tolérance recherchée. Une erreur de 5 cm sur 10 m équivaut déjà à 0,5 % de pente ; elle est conséquente pour une noue presque horizontale. Les téléphones et les récepteurs GNSS non différentiels ne garantissent pas la précision verticale requise. L'emploi d'un GNSS RTK, d'une station totale ou d'un géomètre peut être justifié.

## Fiche cartographique de conception

Créer au minimum : plan de situation, plan des contraintes, carte de pentes, carte d'exposition, carte d'écoulement potentiel, carte d'ombre saisonnière, carte de végétation, plan d'organisation des usages, plan de réseau hydraulique et plan de phasage. Chaque carte précise l'échelle, le nord, la date, les unités, les sources et une légende. Une coupe longitudinale expose les altitudes des prises d'eau, réservoirs et émetteurs ; une coupe transversale sert à comprendre les couches de sol et la section des ouvrages. Ce sont deux fonctions distinctes.

![Figure 4.01 — Plan topographique pédagogique à l'échelle graphique.](../05-illustrations/svg/figure-04-01.svg)

*Source et lecture : Construction originale sur relief synthétique. Échelle graphique et axes en mètres.*

**Limites.** Le relief détermine une part importante des écoulements superficiels, mais le bassin hydrogéologique peut être différent en présence de roches fracturées, de karst ou de réseaux artificiels. Les cartes de risque et les études techniques restent indispensables pour les ouvrages sensibles. Références R04-05, R04-06 et R04-09.

# 4.03 — Rayonnement, exposition, vent et microclimats

## Bilan radiatif et température

Le microclimat est le climat à l'échelle d'un milieu local. Le bilan d'énergie au niveau d'une surface peut s'écrire Rn = H + LE + G + ΔQ, avec Rn le rayonnement net, H le flux de chaleur sensible, LE le flux latent lié à l'évaporation, G le flux de chaleur dans le sol et ΔQ le stockage résiduel, tous exprimés en W/m² pour une situation instantanée. Le couvert, l'albédo, l'humidité du sol et le vent modifient la répartition des flux. Un sol humide peut refroidir par évaporation ; une couverture végétale peut modifier à la fois rayonnement et transpiration. La réponse en température dépend de la période et des conditions.

La hauteur solaire α dépend de la latitude φ, de la déclinaison δ et de l'angle horaire ω : sin α = sin φ sin δ + cos φ cos δ cos ω. Au midi solaire, sur terrain horizontal sans obstacle, α = 90° − |φ − δ|. À 46° N, avec δ = −23,44° au solstice d'hiver, α est approximativement 20,56°. À l'équinoxe : 44°. Au solstice d'été : 67,44°. L'heure solaire diffère de l'heure légale ; l'azimut et les ombres latérales évoluent durant la journée.

La longueur d'ombre d'un obstacle vertical de hauteur h est L = h/tan α sur terrain plat. Un arbre de 6 m projette ainsi une ombre de 16,0 m au midi du solstice d'hiver et de 2,5 m au midi du solstice d'été, selon les hypothèses précédentes. Une couronne réelle n'est pas un mur opaque ; sa largeur, son architecture et la chute des feuilles modifient le rayonnement transmis. Une pente tournée vers le soleil change l'angle d'incidence. Pour dimensionner un jardin-forêt, mesurer ou simuler la lumière sur la journée entière, à la hauteur du couvert concerné (tomes 3 et 5).

![Figure 4.02 — Géométrie simplifiée des ombres saisonnières.](../05-illustrations/svg/figure-04-02.svg)

*Source et lecture : Calcul géométrique original, latitude 46° N, arbre de 6 m; axes en mètres.*

## Gel, humidité et circulation de l'air

Lors de nuits claires et peu venteuses, le sol perd de l'énergie par rayonnement infrarouge ; l'air proche se refroidit et peut s'accumuler dans les dépressions. Une inversion thermique est une augmentation locale de température avec l'altitude, contrairement au gradient moyen de l'atmosphère libre. Une haie dense en travers d'un trajet d'air froid peut aggraver une poche de gel. Un gel advectif, lié à l'arrivée d'une masse d'air froide et souvent venteuse, a un mécanisme différent ; des solutions efficaces contre le gel radiatif peuvent alors être inefficaces.

L'humidité relative dépend de la température. Comparer les déficits de pression de vapeur (VPD) plutôt que la seule humidité relative pour interpréter la demande atmosphérique. Une approximation du VPD de l'air est es(T) × (1 − HR/100), où es(T) = 0,6108 exp[17,27T/(T+237,3)] en kPa et T en °C. À 25 °C et 50 % d'humidité relative, le VPD vaut environ 1,58 kPa ; à 30 °C et 50 %, environ 2,12 kPa. Il ne s'agit pas du VPD exact feuille-air si la température foliaire diffère. Voir tome 3.

## Vent et haies brise-vent

Une haie transforme le champ de vitesses par frottement, déplacement des lignes de courant et turbulence. Sa hauteur, sa porosité, sa continuité et son orientation déterminent l'étendue de la zone protégée. Une barrière complètement opaque peut provoquer des turbulences fortes sous le vent. Une haie vivante peut réduire certaines pertes d'eau, tout en augmentant la concurrence racinaire et l'ombre à proximité. Les systèmes tempérés nord-américains étudiés dans la revue de Brandle, Hodges et Zhou (2004, R04-07) illustrent ces compromis ; ils ne fournissent pas un multiplicateur universel de rendement.

Pour évaluer une haie, mesurer la vitesse simultanément en amont et en aval à plusieurs distances exprimées en multiples de sa hauteur H. Pour une hauteur de 4 m, les stations à 1H, 3H, 5H et 10H se trouvent à 4, 12, 20 et 40 m. Ce sont des points de mesure proposés, pas des distances garanties de protection. Noter la direction du vent, la hauteur du capteur et le stade de feuillaison. La réduction relative s'écrit 100 × (Uamont − Uaval)/Uamont ; de 6 à 3,6 m/s elle vaut 40 % pour cet instant fictif.

## Zones de rusticité : ce qu'elles mesurent réellement

La carte américaine USDA 2023 s'appuie sur la moyenne des minima annuels extrêmes de 1991 à 2020 (R04-08). Chaque zone entière couvre 10 °F, soit environ 5,56 °C, chaque demi-zone environ 2,78 °C. Ce n'est ni la température absolue record, ni la date du dernier gel, ni un indicateur de besoin de froid, de sécheresse ou de tolérance aux fortes chaleurs. Une zone attribuée à une espèce peut varier selon cultivar, porte-greffe, endurcissement et état physiologique. Pour un territoire hors États-Unis, calculer une métrique comparable à partir d'une série locale, sans prétendre que la carte USDA couvre ce territoire.

| Indicateur | Méthode de terrain | Décision |
|---|---|---|
| Minimum nocturne | Enregistreur sous abri, pas 10–30 min | Risque de gel et zones de repli |
| VPD | Température et humidité sous abri | Stress et stratégie d'irrigation |
| Vent | Anémomètre, hauteur consignée | Haies, ancrages, abris |
| Lumière | Capteur PAR ou relevé d'ombre, plusieurs saisons | Strates et implantation |
| Température du sol | Sonde à profondeur fixe | Semis, enracinement |

**Protocole.** Placer au moins un capteur de référence et des capteurs comparatifs dans les zones contrastées. Les étalonner côte à côte avant installation. Un capteur exposé directement au soleil peut surestimer la température de l'air ; un capteur proche d'un mur renseigne un microclimat particulier. Comparer les distributions, non uniquement les moyennes, et prolonger le suivi lors d'un printemps et d'un été complets au minimum pour le diagnostic saisonnier. Les années inhabituelles nécessitent une interprétation par rapport aux séries régionales.

# 4.04 — Secteurs, zones 0 à 5, lisières et flux

## Analyse des secteurs

Les secteurs représentent les influences directionnelles ou spatiales qui traversent le site : trajectoires du soleil, vents dominants et vents extrêmes, ruissellement externe, bruit, pollutions potentielles, propagation du feu, corridors faunistiques et accès. Une flèche sur une carte doit préciser la saison et si elle provient d'une mesure ou d'une hypothèse. Une rose des vents annuelle peut masquer un vent saisonnier décisif au moment de la floraison. Un secteur de ruissellement n'est pas simplement un angle radial ; il correspond au réseau des surfaces contributives.

Les zones 0 à 5 constituent un outil heuristique de gestion des fréquences de visite (R04-03). Elles ne sont ni un modèle écologique universel ni une réglementation. Une disposition en bandes, en mosaïque ou en réseau peut être plus efficace que des cercles concentriques.

| Zone | Fonction typique | Exemples et critères |
|---|---|---|
| 0 | Activité centrale | Habitat, atelier, conditionnement, gestion |
| 1 | Visites très fréquentes | Plants, herbes fraîches, cultures sensibles, outils |
| 2 | Visites régulières | Maraîchage, petits fruits, poulailler selon besoins réels |
| 3 | Activités périodiques | Verger, cultures de conservation, pâturage |
| 4 | Gestion extensive | Bois, biomasse, espaces semi-gérés |
| 5 | Conservation et observation | Habitats non cultivés, suivi écologique |

Les besoins animaux peuvent imposer des visites quotidiennes même pour un pâturage éloigné. Un accès permanent à l'eau, un abri et une surveillance doivent être assurés ; le classement en zone ne change pas les obligations de bien-être (tome 9). La zone 5 peut également nécessiter de la gestion écologique, notamment pour des habitats ouverts menacés de fermeture ou des espèces invasives. La notion d'absence totale d'intervention ne constitue pas un objectif universel.

## Mesurer les flux et organiser les circulations

Pour chaque lien entre deux postes, mesurer la fréquence f et la distance aller-retour d. Un coût de déplacement simple est C = Σ fᵢ dᵢ ; ajouter ensuite la masse transportée, la pente, les temps de chargement, la saison et les contraintes de manutention. Le graphe orienté des flux de matières peut distinguer eau, récoltes, compost, outils, emballages, déchets et circulation animale. Une proximité spatiale pertinente n'implique pas que deux flux doivent emprunter la même voie ; séparer les zones sales et propres, éviter les croisements de véhicules et prévoir les secours.

**Exemple calculé.** Déplacer un point d'outillage de 45 m à 15 m d'un espace de travail économise 60 m par aller-retour. Pour six allers-retours/jour et 180 jours/an : 64,8 km/an. À une vitesse hypothétique de 4 km/h sans charge, cela représente 16,2 h/an de marche. Ce calcul ne quantifie ni la fatigue, ni le temps de préparation, ni les tâches pouvant être regroupées. Mesurer les trajets réels sur une semaine représentative avant de déplacer un bâtiment.

Pour les circulations motorisées, dimensionner à partir du gabarit maximal, du rayon de braquage, de la charge à l'essieu et de la portance en sol humide. Une voie de 3 m peut être suffisante ou insuffisante selon le véhicule et les accotements. Éviter les prescriptions universelles. Un chemin ne doit pas devenir un collecteur d'eau incontrôlé : analyser le profil transversal, les traversées d'eau et les exutoires. Maintenir les accès aux organes de sécurité et d'entretien des ouvrages.

## Effets de bordure

Une interface entre deux habitats modifie lumière, vent, humidité, température et interactions biologiques. Une lisière diversifiée peut fournir des ressources florales, abris et sites de chasse, mais une bordure peut aussi faciliter la dispersion d'adventices, de ravageurs ou d'espèces invasives. L'augmentation du périmètre n'est pas toujours souhaitable : elle peut fragmenter un habitat intérieur ou augmenter le temps de maintenance. Distinguer richesse locale, diversité à l'échelle du paysage et qualité de l'habitat.

Un rectangle de 20 × 50 m et un carré de même surface ont tous deux 1 000 m². Le premier a 140 m de périmètre, le second environ 126,5 m. Si une bande de lisière de 2 m est appliquée à l'intérieur des deux figures, la surface de bordure vaut 264 m² pour le rectangle et environ 237 m² pour le carré. Cette différence géométrique ne présume pas d'une différence de biodiversité. Le type d'espèces, l'âge de la lisière, le contexte paysager et la gestion sont déterminants.

**Indicateurs.** Distance parcourue par tâche, temps de déplacement, nombre de traversées de zones sensibles, surface d'habitat intérieur, longueur de lisière fonctionnelle, disponibilité d'accès en hiver. Associer à chaque indicateur une méthode reproductible. Voir tomes 1 et 8.

# 4.05 — SADIMET, OBREDIMET, Keyline et décision multicritère

## Deux cadres itératifs

Les méthodes SADIMET et OBREDIMET sont des démarches pédagogiques de design, dont les traductions et acronymes peuvent varier. Les formulations utilisées ici sont documentées par la Permaculture Association et Nordic Permaculture (R04-03, R04-04). Leur intérêt est organisationnel ; une preuve expérimentale comparative de leur supériorité est insuffisante.

| SADIMET | Travail attendu et pièce produite |
|---|---|
| Survey — relevé | Inventaire spatial, sols, climat, ressources |
| Analysis — analyse | Diagnostic, contraintes, bilan des flux |
| Design — conception | Scénarios, plans, quantités, arbitrages |
| Implementation — réalisation | Lots, budget, réception technique |
| Maintenance — entretien | Calendrier et responsabilités |
| Evaluation — évaluation | Mesures et comparaison aux cibles |
| Tweak — ajustement | Corrections documentées et nouvelle boucle |

OBREDIMET décompose l'amont en Observation, Boundaries (limites), Resources (ressources) et Evaluation (analyse de l'information). Viennent ensuite Design, Implementation, Maintenance, Evaluation, Tweak. Il est particulièrement utile pour séparer explicitement ce que le système possède de ce qu'il peut légalement ou matériellement utiliser. Le choix du cadre importe moins que la qualité du relevé et la capacité à réviser le projet.

![Figure 4.03 — Boucle de conception et de vérification.](../05-illustrations/svg/figure-04-03.svg)

*Source et lecture : Schéma original, d’après les étapes de R04-03 et R04-04.*

## Keyline Design : origine, mécanisme et prudence

P. A. Yeomans développe le Keyline dans le contexte agricole australien des années 1950 (R04-10). Il met l'accent sur l'organisation du paysage, la forme des versants et l'eau. Le keypoint est un point de transition du profil d'un vallon primaire, où la pente change ; la keyline de référence est associée à ce point. Des lignes de travail dérivées visent à modifier la distribution de l'eau sur le versant, notamment de certains axes de concentration vers des parties plus sèches. Les formes de relief réelles peuvent être complexes, sans keypoint identifiable de manière simple.

Il faut séparer trois interventions souvent confondues : le travail du sol suivant un motif Keyline, les baissières de rétention proches des courbes de niveau, et les canaux ou drains à pente définie. Une ligne travaillée n'est pas nécessairement une tranchée de stockage, et une ligne de niveau ne garantit pas une redistribution latérale. Un ouvrage mal implanté peut concentrer les écoulements, saturer un versant, créer une ravine ou affecter un habitat. Le mécanisme recherché est plausible lorsque le relief et les propriétés du sol le permettent ; les résultats universels de fertilité, recharge ou rendement souvent attribués au Keyline ne sont pas établis. Données scientifiques insuffisantes pour fixer un gain généralisable à tous les sols.

**Protocole de comparaison.** Sur des unités semblables et sans risque pour l'aval, comparer une gestion végétalisée sans terrassement à une intervention réversible et documentée. Mesurer l'infiltration, le ruissellement et la stabilité structurale avant et après, avec répétitions et plusieurs pluies. Le choix d'une intervention mécanique dépend aussi de l'état hydrique du sol, du risque de compaction et de l'érosion. Toute modification d'écoulement importante nécessite une étude spécifique, indépendante de la méthode de design choisie.

## Modèle multicritère et robustesse

Une méthode simple consiste à appliquer d'abord les contraintes éliminatoires, puis à normaliser les indicateurs sur une échelle commune. Pour un indicateur à maximiser, s = (x − xmin)/(xmax − xmin), borné entre 0 et 1 ; pour un coût à minimiser, inverser le sens. Si xmin = xmax, le critère n'est pas discriminant. Fixer les bornes par rapport à des cibles pertinentes et les conserver lors de la comparaison. Le score S = Σ wᵢsᵢ avec wᵢ ≥ 0 et Σ wᵢ = 1 est un outil d'aide à la décision, non une mesure scientifique de la qualité globale.

| Critère | Poids | Scénario A | Scénario B | Scénario C |
|---|---:|---:|---:|---:|
| Robustesse hydrique | 0,40 | 0,80 | 0,60 | 0,90 |
| Temps de travail | 0,25 | 0,50 | 0,85 | 0,40 |
| Habitat préservé | 0,20 | 0,75 | 0,65 | 0,90 |
| Coût initial | 0,15 | 0,55 | 0,80 | 0,25 |
| Score calculé | 1,00 | 0,6775 | 0,7025 | 0,6775 |

Ces valeurs sont des hypothèses illustratives. B ne dépasse A que de 0,025 ; une erreur de notation de 0,1 sur l'eau modifie le score de 0,04. Le classement n'est donc pas robuste. Recalculer avec plusieurs jeux de poids et scénarios hydriques, tester l'incertitude des mesures, et présenter les solutions non dominées (front de Pareto) plutôt que d'imposer un seul classement. Un scénario est dominé si un autre est au moins aussi bon sur tous les critères et strictement meilleur sur l'un d'eux.

## Planification pluriannuelle

Année de diagnostic : relever les contraintes, définir les indicateurs, restaurer les pratiques de base sans engager d'ouvrage irréversible. Première année de production : tester les cultures et la distribution d'eau à échelle pilote. Deuxième année : adapter surfaces, stockage et accès au débit et au temps de travail observés. Années suivantes : étendre les systèmes dont les performances sont confirmées, suivre les arbres et les coûts d'entretien. Installer les infrastructures difficiles à déplacer avant les plantations qui les bloqueraient, mais ne pas engager de terrassement avant les études nécessaires. L'ordre est dicté par les dépendances, non par un calendrier rigide.

# 4.06 — Cycle de l'eau, bassin versant et infiltration

## Stocks, flux et échelles

L'eau circule entre atmosphère, surfaces, sol, végétation, nappes et cours d'eau. Les précipitations se répartissent entre interception, infiltration et écoulement. Une fraction de l'eau interceptée s'évapore ; une autre atteint le sol par égouttement ou écoulement le long des troncs. L'eau infiltrée peut être absorbée par les racines, rejoindre un écoulement latéral ou percoler vers un aquifère. La recharge est l'eau qui atteint effectivement la zone saturée, pas toute l'eau qui traverse la surface du sol. Le temps de résidence peut varier considérablement selon les milieux (R04-09, R04-11).

Sur une période donnée, à l'échelle d'un bassin sans apport anthropique : ΔS = P − ET − Qs − Qg, si Qs et Qg représentent les sorties nettes superficielle et souterraine et si les frontières ont été correctement définies. En présence d'apports souterrains ou d'irrigation externes, les ajouter. Tous les termes doivent partager la même unité de lame d'eau (mm) ou de volume (m³). Un bilan annuel équilibré peut cacher une pénurie estivale et une crue hivernale. Les problèmes de dimensionnement exigent des séries journalières ou infrajournalières selon la dynamique étudiée.

![Figure 4.04 — Stocks et flux d'un bassin versant.](../05-illustrations/svg/figure-04-04.svg)

*Source et lecture : Schéma original, d’après R04-09 et R04-11; non à l’échelle.*

## Deux mécanismes de ruissellement

Le ruissellement par dépassement de capacité d'infiltration (dit hortonien) apparaît lorsque l'intensité de la pluie excède la capacité instantanée d'absorption, indépendamment de la saturation profonde. Le ruissellement par saturation se produit lorsque le stockage accessible est plein, parfois après remontée de nappe ou convergence latérale. Un sol peut donc ruisseler malgré une bonne conductivité intrinsèque. Les zones compactées, les chemins et les croûtes de battance favorisent la première situation ; les fonds de vallée saturés favorisent la seconde. Les deux mécanismes peuvent coexister pendant un même épisode. Référence historique : Horton (1933, R04-12), notice et texte partiellement accessibles.

La conductivité hydraulique K mesure la capacité du milieu à transmettre l'eau sous un gradient de charge. La loi de Darcy (R04-28), pour un flux unidimensionnel, s'écrit q = −K dh/dl, avec q et K en m/s, h la charge hydraulique en m et l la distance en m. Dans un sol non saturé, K dépend fortement de la teneur en eau et la charge comprend le potentiel matriciel. Une conductivité de laboratoire saturée ne doit pas être confondue avec un taux d'infiltration mesuré sur un sol naturel. Les macropores, racines et fissures peuvent créer des écoulements préférentiels et transporter rapidement des solutés.

## Modèle simplifié d'infiltration

Le modèle de Horton (voir R04-27) représente une capacité décroissante f(t) = fc + (f0 − fc)e^(−kt), où f0 et fc sont en mm/h, t en heures et k en h⁻¹. Il est empirique et doit être ajusté à des observations locales. Pour f0 = 50, fc = 12 mm/h et k = 1,2 h⁻¹, f(1 h) = 23,45 mm/h et f(3 h) = 13,04 mm/h. Sous une pluie toujours supérieure à la capacité, sans stockage de surface, l'infiltration cumulée à t s'écrit F = fc t + (f0 − fc)(1 − e^(−kt))/k. Si la pluie est inférieure à la capacité, l'infiltration réelle est limitée par l'eau disponible ; il ne suffit pas d'intégrer f(t) sans cette contrainte. Les périodes sèches, changements de structure et conditions initiales rendent le modèle encore plus incertain.

Le modèle Green-Ampt (R04-27) suppose un front humide net et un sol homogène. Pour une infiltration sous charge superficielle négligeable, f = Ks[1 + ψf(θs − θi)/F], où Ks est la conductivité saturée, ψf la succion positive au front, θs et θi les teneurs volumiques à saturation et initiale, F l'infiltration cumulée. Utiliser des unités cohérentes, par exemple mm et h. Ce modèle est physiquement interprétable mais ne représente pas spontanément les horizons superposés ou les macropores. Les paramètres doivent être mesurés ou explicitement estimés. Référence historique Green et Ampt (1911), signalée dans R04-13 ; texte original non dépouillé intégralement.

## Mesurer l'infiltration et interpréter les résultats

Choisir des points représentatifs et plusieurs répétitions par unité de sol. Un infiltromètre à anneau simple donne une mesure influencée par les écoulements latéraux ; un double anneau réduit cet effet sans le supprimer. Enregistrer diamètre, profondeur d'insertion, hauteur d'eau, état de surface, humidité initiale, végétation, température et durée. Éviter de créer un chemin d'eau le long de la paroi. Mesurer la lame infiltrée par unité de temps à charge contrôlée, jusqu'à une vitesse approximativement stable. Un test ponctuel en été sur sol fissuré n'est pas une valeur de calcul sûre pour un ouvrage en hiver saturé.

**Calcul.** Un anneau de diamètre intérieur 0,30 m a une aire de 0,07069 m². Si 0,50 L sont ajoutés pour maintenir la charge durant 15 min, la lame infiltrée est de 7,07 mm et le taux moyen 28,3 mm/h. Répéter à plusieurs intervalles et points. La variabilité intersites est souvent déterminante ; rapporter médiane, dispersion et contexte, pas uniquement la meilleure mesure. Un test de percolation destiné à un autre usage ne peut pas être repris sans vérifier la méthode.

## Effet des pratiques agricoles : données expérimentales

Basche et DeLonge (2019, R04-14) ont synthétisé 89 études de terrain comparant différentes pratiques. Les résultats portent sur des taux d'infiltration, pas directement sur la recharge des nappes, la réduction des crues ou les rendements.

| Pratique comparée | Variation moyenne | IC 95 % |
|---|---:|---:|
| Systèmes pérennes vs annuels | +59,2 % | +18,2 à +100,2 % |
| Couverts vs absence de couvert | +34,8 % | +19,8 à +50,0 % |
| Non-travail du sol vs travail | +5,7 % | −13,3 à +24,7 % |
| Rotations vs monoculture | +18,5 % | −7,4 à +44,4 % |
| Pâturage sur cultures vs cultures seules | −21,3 % | −50,4 à +7,9 % |

Les bornes sont reprises des résultats de l’article. La catégorie pérenne ne comprend que huit expériences, et la sensibilité à leur retrait est importante. Les méthodes d'infiltration, sols, climats et durées sont hétérogènes. Les intervalles décrivent l'incertitude sur un effet moyen, pas la dispersion attendue d'un nouveau terrain. Niveau A pour la synthèse, applicabilité locale à établir.

![Figure 4.05 — Effets moyens et incertitudes de la synthèse de Basche et DeLonge.](../05-illustrations/svg/figure-04-05.svg)

*Source et lecture : Graphique original des moyennes et IC 95 % publiés par Basche et DeLonge (2019), R04-14, CC BY.*

**Implication.** Maintenir le sol couvert et des racines actives est une option à examiner avant de construire des ouvrages. Cela ne garantit pas une augmentation de l'eau disponible en été : les couverts utilisent également de l'eau. La date de destruction, la saison et la compétition avec la culture doivent être intégrées au bilan.

# 4.07 — Réserve utile, potentiel de l'eau et disponibilité racinaire

## De la teneur en eau au potentiel

L'eau du sol se trouve dans des pores de taille et de connectivité variables. Après saturation, une partie se draine sous l'effet de la gravité. La capacité au champ (CC) correspond conventionnellement à l'humidité après ressuyage ; son estimation dépend du temps de drainage, de la structure et de la méthode. Le point de flétrissement permanent (PFP) est souvent estimé à un potentiel matriciel de −1,5 MPa en laboratoire. Ce repère ne décrit pas la réponse exacte de chaque espèce. L'absorption est déterminée par les gradients de potentiel entre sol, racine, xylème et atmosphère et par les résistances au transfert. Une plante peut subir un stress avant le PFP, en particulier par forte demande atmosphérique ou lorsque le système racinaire explore peu de volume.

La teneur volumique θ = V eau / V sol est sans dimension (m³/m³) ; la teneur massique w = masse eau / masse sèche ne se convertit en θ qu'en connaissant la densité apparente ρb : θ = wρb/ρeau. Exemple fictif : w = 0,20 kg/kg et ρb = 1 300 kg/m³ donnent θ ≈ 0,26 m³/m³. Les mesures de teneur en eau et de potentiel sont complémentaires : un sol argileux peut contenir davantage d'eau qu'un sable tout en la retenant plus fortement. Voir tome 2 pour les courbes de rétention.

## Calcul de la réserve utile (RU ou TAW)

Pour un horizon homogène, RU = 1 000(θCC − θPFP)Zr, en mm avec Zr en m. Pour des horizons successifs, additionner les réserves de leur partie effectivement explorée par les racines. Lorsque les valeurs de θ sont mesurées sur la terre fine et que les éléments grossiers sont supposés non poreux, multiplier la contribution de l'horizon par (1 − fg), où fg est leur fraction volumique. Ne pas appliquer cette correction deux fois à des mesures réalisées sur le volume total du sol. Certains fragments poreux peuvent contribuer au stockage.

| Horizon fictif | Épaisseur | θCC | θPFP | Cailloux vol. | RU |
|---|---:|---:|---:|---:|---:|
| 0–25 cm | 0,25 m | 0,32 | 0,15 | 10 % | 38,25 mm |
| 25–50 cm | 0,25 m | 0,28 | 0,14 | 25 % | 26,25 mm |
| Total à 50 cm | 0,50 m | — | — | — | 64,50 mm |

Cette réserve correspond à 64,5 L/m². Si la profondeur réellement colonisée n'est que de 25 cm, la réserve de la culture n'est plus que de 38,25 mm. Sur 1 000 m², l'écart de réserve vaut 26,25 m³. Un travail de restauration du sol favorisant l'enracinement peut donc avoir une conséquence opérationnelle importante, mais aucun gain de profondeur n'est garanti par la seule augmentation de matière organique.

La réserve facilement utilisable (RFU ou RAW au sens de FAO 56) est la quantité de réserve que la culture peut épuiser avant réduction de la transpiration : RAW = p × RU. Avec p = 0,40, RAW = 25,8 mm dans l'exemple à 50 cm. Le seuil de stock restant correspondant est RU − RAW = 38,7 mm. Attention : les logiciels peuvent appeler RFU tantôt la quantité épuisable, tantôt le niveau de stock restant ; préciser la convention de chaque formule (R04-01, R04-02).

![Figure 4.06 — Réserve utile, fraction facilement utilisable et seuil de déclenchement.](../05-illustrations/svg/figure-04-06.svg)

*Source et lecture : Calcul original du chapitre 4.07, d’après les conventions de R04-01; lames en mm.*

## Repères FAO par culture

Le tableau ci-dessous synthétise des paramètres de référence de FAO 56, tableau 22 (R04-01). Les profondeurs sont des plages maximales effectives, non des mesures locales ; les bornes hautes supposent notamment l'absence de couche limitante. Le coefficient p correspond à une ETc voisine de 5 mm/j. Pour une culture jeune ou un sol contraignant, mesurer la profondeur réellement accessible.

| Culture | Zr de référence (m) | p |
|---|---:|---:|
| Laitue | 0,3–0,5 | 0,30 |
| Épinard | 0,3–0,5 | 0,20 |
| Carotte | 0,5–1,0 | 0,35 |
| Chou pommé | 0,5–0,8 | 0,45 |
| Tomate | 0,7–1,5 | 0,40 |
| Pomme de terre | 0,4–0,6 | 0,35 |
| Haricot vert | 0,5–0,7 | 0,45 |
| Fraisier | 0,2–0,3 | 0,20 |

À ETc = 7 mm/j, le modèle propose d'ajuster p par p = ptable + 0,04(5 − ETc), avec bornes 0,1 à 0,8. Pour une tomate, p devient 0,32. Cette baisse traduit la plus grande difficulté à satisfaire une demande élevée à mesure que le sol sèche. L'ajustement est empirique et n'est pas un seuil de survie de la plante.

## Mesures et déclenchement

Les sondes capacitives ou TDR estiment θ par une propriété diélectrique du milieu ; la salinité, la texture et la qualité du contact influencent la mesure. Un tensiomètre mesure le potentiel matriciel dans sa plage de fonctionnement et devient inopérant dans un sol très sec par cavitation. Les sondes de potentiel à matrice granulaire couvrent d'autres plages avec des calibrations spécifiques. Installer des capteurs à plusieurs profondeurs, à des distances contrôlées du goutteur, et au moins un profil représentatif de chaque unité d'irrigation. Contrôler les mesures par prélèvement gravimétrique ou étalonnage adapté.

La décision d'irriguer combine un état hydrique, une demande future et une marge d'exploitation. Un capteur superficiel sec ne signifie pas que tout le profil est sec ; un capteur placé directement sous un émetteur peut rester humide tandis que les racines latérales souffrent. Les seuils de potentiel matriciel dépendent de la culture, du stade et du sol : données scientifiques insuffisantes pour fixer un seuil universel en kPa. Suivre aussi les pertes de pression, la croissance et les symptômes, sans attendre le flétrissement visible, indicateur souvent tardif.

# 4.08 — Évapotranspiration et programmation de l'irrigation

## ET de référence, ET maximale et ET réelle

L'évapotranspiration associe évaporation du sol et des surfaces humides et transpiration des végétaux. L'évapotranspiration potentielle (ETP) désigne, au sens général, l'évapotranspiration possible lorsque l'eau ne limite pas la surface considérée ; sa définition dépend de la surface et du modèle choisis. L'ET de référence ETo de FAO 56 représente la demande climatique pour une surface herbacée de référence conventionnelle, et non le besoin direct de chaque culture. ETc = Kc × ETo représente une culture en conditions standard ; Kc tient compte du couvert et de l'évaporation du sol. Lorsque l'eau est limitante, l'ET réelle diminue par rapport au potentiel de la même culture, toutes choses égales par ailleurs. Le modèle à coefficient double distingue la transpiration basale Kcb et l'évaporation Ke : ETa = (KsKcb + Ke)ETo, sous les hypothèses du modèle. En particulier, appliquer Ks à l'ensemble de Kc n'est qu'une approximation lorsque l'évaporation du sol est importante (R04-01).

## Penman-Monteith FAO 56 : calcul quotidien

> ETo = [0,408 Δ(Rn − G) + γ × 900/(T + 273) × u₂(es − ea)] / [Δ + γ(1 + 0,34u₂)]

| Symbole | Définition | Unité |
|---|---|---|
| Rn, G | Rayonnement net, flux de chaleur du sol | MJ/m²/j |
| T | Température moyenne de l'air | °C |
| u₂ | Vent ramené à 2 m de hauteur | m/s |
| es, ea | Pressions de vapeur saturante et réelle | kPa |
| Δ | Pente de la courbe de pression saturante | kPa/°C |
| γ | Constante psychrométrique | kPa/°C |

Les coefficients numériques sont associés à la convention quotidienne FAO. Le terme radiatif convertit l'énergie disponible en équivalent d'eau évaporée ; le terme aérodynamique représente l'effet de la demande en vapeur et du vent. La formule horaire emploie d'autres conventions. La pente Δ = 4098es(T)/(T+237,3)². La constante γ est proche de 0,000665P, P en kPa ; la pression atmosphérique dépend de l'altitude. Pour calculer es quotidien, préférer la moyenne des pressions saturantes aux températures maximale et minimale, plutôt que es à la température moyenne, si les données sont disponibles. Voir R04-01, chapitre 4.

**Exemple calculé.** T = 25 °C, Δ = 0,189 kPa/°C, γ = 0,066 kPa/°C, Rn − G = 12 MJ/m²/j, u₂ = 2 m/s, es − ea = 1,5 kPa donnent ETo ≈ 5,08 mm/j. Les entrées sont fictives. Une station météorologique mal exposée, un rayonnement estimé par une autre méthode ou une mesure de vent à une hauteur non corrigée peuvent modifier significativement le résultat.

## Coefficients culturaux et stades

Le cycle cultural est découpé en installation, développement, pleine couverture et maturation. Kc est souvent bas au début, augmente avec le couvert, puis diminue lorsque les feuilles sénescent. Il varie avec la fréquence de mouillage, la hauteur, le climat et la densité. En serre, le rayonnement, le vent et l'humidité sont modifiés : des coefficients de plein champ ne sont pas directement transposables. En jardin-forêt, la superposition des strates et l'interception compliquent l'emploi d'un coefficient unique. Le modèle doit être calibré ou remplacé par un bilan mesuré à l'échelle de la parcelle.

![Figure 4.07 — Évolution pédagogique du coefficient cultural.](../05-illustrations/svg/figure-04-07.svg)

*Source et lecture : Courbe synthétique fictive inspirée de la méthode R04-01; pas un coefficient mesuré.*

## Bilan journalier et programmation

Sur la zone racinaire, ΔS = P + I + C − ETa − R − D, tous les termes en mm sur le pas de temps choisi : P précipitations, I irrigation nette entrant dans le bilan, C remontées capillaires, R ruissellement, D drainage profond. Si l'on emploie une pluie efficace Pe = P − pertes pertinentes, ne pas soustraire une deuxième fois les mêmes pertes. Les stocks d'eau utile sont bornés entre 0 et RU dans un modèle simple. Le déficit Dr = RU − S est positif lorsque le réservoir se vide ; il augmente avec ET et diminue avec pluie et irrigation. En suivant FAO 56, lorsque Dr ≤ RAW, Ks = 1 ; sinon Ks = (RU − Dr)/(RU − RAW), borné entre 0 et 1. Le modèle ne représente ni l'anoxie au-dessus de CC, ni la redistribution fine dans le profil.

| Jour fictif | Stock initial mm | Pluie mm | ETc mm | Irrig. nette mm | Stock final mm |
|---|---:|---:|---:|---:|---:|
| J1 | 60 | 0 | 5 | 0 | 55 |
| J2 | 55 | 2 | 5 | 0 | 52 |
| J3 | 52 | 0 | 5 | 0 | 47 |
| J4 | 47 | 0 | 5 | 0 | 42 |
| J5 | 42 | 0 | 5 | 18 | 55 |

Hypothèses : RU 60 mm, p = 0,35, seuil de stock 39 mm, pas de ruissellement ni drainage, irrigation en début de J5. L'irrigation évite le franchissement prévisible du seuil. Si 20 mm de pluie survenaient ensuite, le réservoir pourrait déborder par percolation selon l'état du sol. Une programmation optimale laisse une marge pour une pluie annoncée tout en protégeant les stades sensibles. Le calcul du bilan ne remplace pas une décision fondée sur le capteur et les prévisions.

## Du besoin net au volume brut

Pour une surface A en m², un besoin net I en mm représente Vnet = AI/1 000 en m³. Le volume à mobiliser Vbrut = Vnet/η, où η représente l'efficacité globale cohérente avec les frontières du calcul. Si l'on sépare efficacité de transport et d'application, les multiplier ; ne pas corriger deux fois les mêmes pertes. Pour A = 1 000 m², ETc = 4,5 mm/j, pluie efficace 0,5 mm/j et stock à maintenir, le besoin net vaut 4 m³/j. À η = 0,85, Vbrut = 4,706 m³/j. Une période de 20 jours sans apport extérieur exige 94,12 m³ de réserve utile si le besoin reste constant. L'efficacité choisie est une hypothèse, non la performance universelle du goutte-à-goutte.

Sur 120 jours, si la demande brute est en moyenne de 3 m³/j, le besoin saisonnier est de 360 m³. Ce chiffre ne dimensionne pas seul le débit de pompe ni le stockage : la pointe de demande, la simultanéité, les pluies et le débit estival disponible sont déterminants. Définir les usages prioritaires en période déficitaire avant de fixer les surfaces. La productivité de l'eau WP = rendement commercialisable (kg)/volume d'eau considéré (m³) doit toujours préciser si le dénominateur représente eau d'irrigation ou ET totale. Une hausse de WP peut coexister avec une hausse de consommation totale si la surface augmente.

# 4.09 — Ressources en eau : sources, nappes, puits et captage

## Hydrogéologie fonctionnelle

Une nappe libre a une surface piézométrique à la pression atmosphérique ; une nappe captive est confinée par des couches moins perméables et peut être sous pression. Une source est une émergence naturelle liée à la géologie et au gradient de charge. Elle peut correspondre à un contact entre formations, une fissure, une zone de débordement ou une nappe perchée. Deux émergences proches ne sont pas nécessairement alimentées par des réservoirs distincts. Inversement, une source et un puits peuvent intercepter la même ressource : additionner leur débit sans vérifier leur indépendance peut surestimer le disponible. Le pompage peut réduire le débit des sources ou des cours d'eau connectés (R04-09, R04-11).

Le débit de recharge dépend de la pluie efficace à l'échelle du bassin d'alimentation, du sol, de la géologie et du temps de transfert. La disparition temporaire d'une source peut résulter de la saison sèche, d'un changement du trajet, d'un captage obstrué, d'une baisse piézométrique ou d'une modification amont. L'inspection visuelle seule ne tranche pas. Une augmentation du diamètre d'un drain de captage ne crée pas une ressource en eau : elle peut uniquement modifier le chemin et la charge hydraulique du débit déjà disponible, parfois au détriment de l'aval.

![Figure 4.08 — Source de contact et nappe : coupe conceptuelle.](../05-illustrations/svg/figure-04-08.svg)

*Source et lecture : Coupe originale d’un mécanisme possible, R04-09 et R04-11; non à l’échelle.*

## Mesure de débit et débit exploitable

Pour une émergence concentrée et accessible sans perturber le milieu, recueillir un volume V connu et mesurer le temps t. Q = V/t. Un récipient de 10 L rempli en 50 s correspond à 0,20 L/s, soit 17,28 m³/j si le débit est constant pendant 24 h. Répéter les mesures et contrôler les débordements ou pertes. Lorsque l'eau s'écoule dans un canal, Q = Σ Ai vi, avec des sections partielles Ai et des vitesses moyennes vi ; un flotteur mesure principalement la vitesse de surface, qui ne se convertit pas sans coefficient de correction justifié. Les méthodes de jaugeage de l'USGS illustrent l'approche section-vitesse (R04-15). L'emploi de seuils calibrés nécessite des conditions hydrauliques précises et peut créer un obstacle : ne pas installer de seuil sur un cours d'eau sans étude et autorisation applicables.

| Débit constant hypothétique | Production par heure | Production par jour |
|---|---:|---:|
| 0,01 L/s | 36 L | 0,864 m³ |
| 0,05 L/s | 180 L | 4,32 m³ |
| 0,10 L/s | 360 L | 8,64 m³ |
| 0,20 L/s | 720 L | 17,28 m³ |

Ces volumes sont des conversions mathématiques, non des volumes prélevables. Le prélèvement autorisé, la part nécessaire au fonctionnement écologique, les fuites et la capacité effective du captage réduisent éventuellement la ressource. Un débit observé en hiver peut être très différent de l'étiage. Suivre l'intégralité d'un cycle annuel au minimum, idéalement plusieurs années et des périodes de sécheresse ; documenter les arrêts, mesures sous pluie et conditions de collecte. En cas de débit insuffisant, envisager une réduction de la demande et une autre ressource licite avant d'élargir un captage.

**Incertitude de mesure.** Pour un volume de 10,0 ± 0,1 L et un temps de 50 ± 1 s, une propagation indépendante quadratique donne urel ≈ √[(0,1/10)² + (1/50)²] = 2,24 %. Si ces incertitudes sont des incertitudes-types, Q = 0,200 ± 0,0045 L/s (incertitude-type instrumentale approximative). Cela exclut les fluctuations de la source, qui doivent être mesurées séparément.

## Conception fonctionnelle d'un captage

Le schéma de principe d'un captage d'eau non potable distingue une zone d'émergence à préserver, un dispositif de collecte compatible avec la géologie, un regard accessible pour inspection, une conduite, un dispositif de purge et un trop-plein ou écoulement résiduel vers un exutoire approprié. Le choix du système de collecte, de la profondeur, du matériau filtrant et des protections sanitaires appartient à une étude hydrogéologique et technique. Il ne faut pas creuser aveuglément une zone humide, une pente instable ou le pied d'un rocher. Une fermeture étanche peut mettre un ouvrage en charge et modifier des émergences naturelles. Une conduite de trop-plein mal conçue peut déstabiliser le terrain ou éroder l'aval. L'accessibilité pour entretien ne justifie pas une entrée dans une chambre confinée sans procédures professionnelles.

Pour un puits existant, consigner le niveau statique après repos, le niveau dynamique au débit de pompage, le rabattement s et la remontée du niveau après l'arrêt. Le débit spécifique Q/s exprime une productivité apparente de l'ouvrage à un instant donné, non le rendement durable de l'aquifère. Un essai par paliers et un essai à débit constant, interprétés par un spécialiste, peuvent séparer partiellement pertes de charge de l'ouvrage et réponse de la nappe. L'ouvrage doit être protégé des infiltrations superficielles polluées. L'entrée dans un puits présente des dangers d'effondrement, de noyade et d'atmosphère dangereuse ; elle n'est pas une procédure d'autodiagnostic.

## Qualité et usages de l'eau

Une eau limpide n'est pas nécessairement potable. Établir des exigences distinctes pour irrigation, lavage de produits destinés à la consommation, abreuvement et consommation humaine. Faire analyser les paramètres pertinents par un laboratoire qualifié : microbiologie, salinité, nitrates, sodium, chlorures, bore et contaminants spécifiques selon le bassin d'alimentation. L'usage potable ou alimentaire exige une vérification sanitaire et réglementaire adaptée ; la filtration mécanique d'un réseau d'irrigation n'est pas une désinfection. Ne jamais connecter directement un réseau privé non potable au réseau public. Privilégier la séparation physique et les protections prescrites par un professionnel (R04-16, R04-22).

# 4.10 — Eau pluviale, collecte et dimensionnement du stockage

## Volume récoltable et débit de collecte

Une lame de 1 mm sur 1 m² correspond à 1 L. Pour une toiture de surface projetée horizontale A, une pluie P et un coefficient effectif C, le volume récolté V = PAC/1 000 (m³). C représente les pertes retenues dans cette convention : mouillage, débordement, filtration, premières eaux dérivées, etc. Si la dérivation des premières eaux est modélisée séparément, ne pas la compter aussi dans C. Le rendement varie selon intensité, matériau, pente, entretien et configuration. La surface inclinée de couverture ne remplace pas la surface projetée horizontale.

**Exemple calculé.** 30 mm sur 120 m² avec C = 0,80 donnent 2,88 m³. À 750 mm/an, la même toiture donne 72 m³/an théoriques avant limitation par la cuve ; cela ne signifie pas 72 m³ effectivement disponibles en été. Une toiture en hiver peut remplir et faire déborder un réservoir qui sera vide au milieu de l'été. Les méthodes de récupération de ruissellement pour la production agricole sont décrites par Critchley et Siegert (1991, R04-17), dans des contextes souvent arides et semi-arides : adapter les coefficients et les risques aux conditions locales.

Le débit instantané de ruissellement d'une petite surface peut être approché par Q = C i A/3 600 en L/s, i en mm/h et A en m². Pour 120 m², i = 100 mm/h et C = 0,90, Q = 3 L/s. Ce n'est pas une intensité de dimensionnement réglementaire ; celle-ci doit être déterminée par les statistiques locales, la durée de pluie et les exigences de sécurité. Vérifier gouttières, descentes, filtration, trop-plein et destination des débordements séparément. Éviter les eaux de matériaux relarguant des contaminants pour les usages sensibles ; utiliser des dispositifs de protection contre insectes, lumière et intrusions, et prévoir un nettoyage accessible. Les cuves enterrées doivent résister aux charges du sol et à la poussée d'une nappe haute ; respecter la notice et l'étude de pose.

## Bilan du réservoir et fiabilité

La capacité utile ne correspond pas au volume nominal de l'enveloppe. Déduire volume mort, niveau minimal de pompe et volume indisponible pour les usages prioritaires si ceux-ci sont protégés. À un pas journalier, un modèle simple comptabilise : stock initial + collecte + autres apports − demande − pertes ; le débordement est la part dépassant la capacité, et le déficit est la demande que l'on ne peut servir. Pour la simulation suivante, les apports arrivent avant la demande et les débordements sont calculés avant le service de la demande. L'ordre est une hypothèse : si l'on ne connaît pas la chronologie infrajournalière, tester un pas de temps plus fin.

> Ajour = Sdébut + Entrées ; débordement = max(0, Ajour − Cstock) ; disponible = min(Cstock, Ajour) ; servi = min(demande, disponible) ; Sfin = disponible − servi.

Les pertes peuvent être introduites comme une demande distincte prioritaire ou comme une sortie bornée par le stock. Elles ne doivent pas créer de stock négatif. Pour un bassin ouvert, l'évaporation nette de 5 mm/j sur 100 m² représente 0,5 m³/j ; la surface réelle varie avec le niveau. Le débit de fuite doit être estimé séparément. La fiabilité volumétrique = Σ volumes servis / Σ demandes ; la fiabilité temporelle = jours intégralement servis / jours avec demande. Une fiabilité volumétrique élevée peut masquer des déficits au moment le plus critique de la floraison.

![Figure 4.09 — Simulation journalière d'un stockage sur une période fictive.](../05-illustrations/svg/figure-04-09.svg)

*Source et lecture : Simulation fictive : capacité 18 m³, stock initial 12 m³, toiture 120 m², C = 0,8, apport 0,5 m³/j, demande 2 m³/j. Pluies : 20 mm J3, 35 mm J8, 10 mm J17.*

## Dimensionnement par scénarios

Pour un épisode sec de 30 jours, une demande brute constante de 4,7 m³/j et un apport utilisable constant de 1,7 m³/j, le déficit cumulé vaut 90 m³. Avec un apport réduit de moitié (0,85 m³/j), il vaut 115,5 m³ ; sans apport, 141 m³. Ces valeurs sont des besoins utiles théoriques en supposant un stockage initial plein et pas d'autres pertes. Une réserve de sécurité de 10 m³ ajoutée à 90 m³ exige 100 m³ utiles ; le volume nominal dépend ensuite du volume mort. Il ne faut pas ajouter arbitrairement un pourcentage en le présentant comme une norme.

| Scénario de 30 jours | Apport m³/j | Demande m³/j | Stock utile mobilisé |
|---|---:|---:|---:|
| A : apport maintenu | 1,70 | 4,70 | 90 m³ |
| B : étiage plus sévère | 0,85 | 4,70 | 115,5 m³ |
| C : interruption | 0 | 4,70 | 141 m³ |

Le dimensionnement doit utiliser des années climatiques successives, avec réservoir initialisé de façon cohérente, série de débits mesurés ou scénarios hydrogéologiques, restrictions de prélèvement et demandes saisonnières. Calculer plusieurs capacités, comparer les jours de déficit, le volume perdu par débordement, la consommation électrique et le coût complet. Un stockage est une transformation temporelle de la ressource, pas une création d'eau. Une capacité très grande peut ne jamais se remplir si le volume annuel disponible est insuffisant. Les volumes demandés pour la sécurité incendie, l'abreuvement ou les usages domestiques ne sont pas automatiquement fongibles avec l'irrigation.

## Choisir les technologies de stockage

| Solution | Atouts | Contraintes et contrôles |
|---|---|---|
| Cuves hors sol | Modulaires, inspectables | Gel, UV, emprise, stabilité du support |
| Cuves enterrées | Faible emprise visible, protection thermique | Terrassement, charges, poussée hydrostatique |
| Bassins étanchés | Volume potentiellement important | Évaporation, déchirure, sécurité, autorisations |
| Retenue en terre | Grande capacité possible | Géotechnique, rupture, déversoir, suivi professionnel |
| Stock du sol | Proche des racines, pas de cuve | Capacité finie, drainage, consommation végétale |

Une réserve de 10 m³ contient environ 10 tonnes d'eau ; un support surélevé doit être dimensionné pour la charge, le vent, les mouvements d'eau, les efforts locaux et la stabilité. Ne pas improviser une plateforme ou une tour. En France, les usages domestiques d’eau impropre à la consommation humaine relèvent notamment du cadre sanitaire du 12 juillet 2024 (R04-31), dont il faut vérifier les versions et le champ d’application. Un réservoir accessible aux personnes ou animaux exige des protections contre noyade et chute. Les ouvrages à digue ne doivent pas être conçus à partir de simples règles empiriques de permaculture. Les études de stabilité, de fondation, de crue et de sécurité conditionnent le projet.

# 4.11 — Irrigation : hydraulique des réseaux, gravité et pompage

## Pression, débit et énergie

Le débit volumique Q (m³/s) est le volume traversant une section par unité de temps. Dans un tube de diamètre intérieur D, la vitesse moyenne v = 4Q/(πD²). La pression p est une force par unité de surface (Pa) ; la charge de pression p/(ρg) s'exprime en mètres de colonne d'eau. Pour de l'eau de masse volumique proche de 1 000 kg/m³, 1 m de colonne d'eau équivaut à environ 9,81 kPa ou 0,0981 bar. Un réservoir dont la surface libre est 5 m au-dessus d'un goutteur fournit au repos 0,49 bar relatif, avant pertes. Ce n'est pas la pression disponible en fonctionnement : le niveau baisse, et filtres, conduites, vannes et dénivelés consomment une partie de la charge.

L'équation d'énergie mécanique entre deux sections, avec pompe et pertes, s'écrit z1 + p1/(ρg) + v1²/(2g) + Hp = z2 + p2/(ρg) + v2²/(2g) + hf + hm. Les termes sont en mètres ; Hp est la charge ajoutée par la pompe, hf les pertes linéaires, hm les pertes singulières. Cette formulation suppose un régime compatible avec l'analyse stationnaire. Les coups de bélier, les démarrages, l'air emprisonné et le fonctionnement transitoire demandent un examen distinct.

Pour un segment uniforme, Darcy-Weisbach (R04-29, R04-35) donne hf = f(L/D)v²/(2g), où f est le facteur de frottement de Darcy. En régime laminaire, f = 64/Re ; en turbulent il dépend de Re et de la rugosité relative. Re = vD/ν, où ν est la viscosité cinématique (environ 10⁻⁶ m²/s pour l'eau à 20 °C). On peut obtenir f à partir d'une corrélation appropriée ou de la documentation technique. Les pertes singulières valent approximativement ΣK v²/(2g) pour des accessoires caractérisés par K. Un filtre colmaté n'a pas une perte constante ; mesurer la différence de pression et employer les courbes du fabricant.

## Exemple de calcul d'une conduite principale

Soit Q = 2 m³/h, L = 100 m, deux conduites de diamètre intérieur 25 mm et 32 mm, f supposé égal à 0,025 dans les deux cas, g = 9,81 m/s². Il s'agit d'une comparaison de pré-étude en régime de débit constant ; les diamètres commerciaux extérieurs ne sont pas les diamètres intérieurs.

| Diamètre intérieur | Vitesse | Perte linéaire calculée |
|---|---:|---:|
| 25 mm | 1,13 m/s | 6,53 m |
| 32 mm | 0,69 m/s | 1,90 m |

Le diamètre influence fortement la perte : à débit et f constants, hf est proportionnelle à D⁻⁵. Une économie sur la conduite peut donc augmenter les coûts de pompage ou empêcher le fonctionnement gravitaire. Ces résultats n'incluent ni les pertes d'accessoires, ni les sorties réparties d'une rampe. Le débit dans une rampe de goutteurs diminue au long de la conduite ; on ne doit pas appliquer la perte au débit d'entrée sur toute la longueur sans préciser qu'il s'agit d'une approximation conservatrice. Segmenter la rampe et calculer la pression et le débit à chaque nœud, puis vérifier par mesure.

## Dimensionner la pompe

La hauteur manométrique totale (HMT) nécessaire à un débit donné inclut la différence d'altitude entre la surface de prélèvement en fonctionnement et le point de livraison, la pression résiduelle requise, les pertes de charge et, si significative, la différence de charge cinétique. Exemple : différence de niveau dynamique 8 m, pression requise 1 bar (10,2 m), pertes linéaires et accessoires 4 m : HMT ≈ 22,2 m au débit prévu. Choisir la pompe à l'intersection de sa courbe Q-H et de la courbe du système, non d'après son débit maximal à hauteur nulle. Vérifier la disponibilité électrique, la protection contre la marche à sec, la cavitation, les conditions d'aspiration et les valeurs de pression maximale de chaque composant. Une pompe immergée peut être adaptée à certains puits mais ne dispense pas de contrôler le rabattement et la ressource.

Puissance hydraulique P = ρgQH ; puissance électrique approximative Pel = P/ηg, avec ηg rendement global moteur-pompe. Pour 2 m³/h, 22,2 m et ηg = 0,55, Pel ≈ 220 W. La consommation pour 5 h vaut environ 1,10 kWh. Cette estimation n'est pas la puissance nominale à commander : elle dépend du point de fonctionnement et exclut marges, transitoires et autres auxiliaires. Mesurer la consommation au compteur pour établir un coût réel.

## Schéma d'un réseau sectorisé

![Figure 4.10 — Chaîne hydraulique et points de contrôle de pression.](../05-illustrations/svg/figure-04-10.svg)

*Source et lecture : Schéma fonctionnel original, d’après R04-29; composants et conduites non dimensionnés.*

Organiser le réseau selon la disponibilité du débit, les besoins des cultures et les pressions admissibles. Une conduite principale alimente des secteurs munis de vannes ; chaque secteur regroupe des rampes de besoins compatibles. Installer un compteur, des points de mesure de pression en amont et en aval des filtres, des dispositifs de purge et la protection appropriée contre les retours d'eau. Les systèmes d'injection de fertilisant ou les liaisons avec de l'eau potable imposent une protection spécifique et une conception professionnelle. Prévoir des vannes d'isolement pour pouvoir maintenir un secteur sans arrêter tout le système.

En fonctionnement gravitaire, calculer la charge depuis le niveau minimal du réservoir jusqu'au point hydraulique le plus défavorable. Avec 5 m de différence de niveau, 1,9 m de perte de conduite et 1 m d'accessoires supposés, il reste 2,1 m, soit environ 0,21 bar. Un goutteur exigeant au moins 0,8 bar ne convient pas à ce scénario ; un modèle spécifiquement conçu pour basse pression peut convenir si son débit et son uniformité sont contrôlés. Il est parfois préférable d'augmenter le diamètre de conduite plutôt que de surélever une cuve, ce qui engagerait des contraintes structurelles importantes.

# 4.12 — Goutte-à-goutte, ollas, aspersion et irrigation gravitaire de surface

## Goutte-à-goutte : débit, couverture et uniformité

Le débit des émetteurs est généralement décrit par q = kHˣ, où H représente la charge de pression et x la sensibilité de débit à cette charge. Un exposant proche de zéro est recherché pour un goutteur autocompensant dans sa plage de fonctionnement ; un émetteur non compensé peut avoir x proche de 0,5 selon sa géométrie. Ces valeurs sont des modèles ; employer la courbe de produit réelle. Le volume de sol humidifié dépend de la texture, de la structure, du débit, de la durée, du paillage, de l'humidité initiale et des racines. Un sable tend à favoriser une progression plus verticale qu'un sol à forte redistribution latérale, mais il existe des exceptions liées aux horizons et aux macropores. L'espacement des lignes et goutteurs doit être confirmé par une coupe de mouillage ou par sondes, pas seulement par la distance de plantation.

Pour n goutteurs de débit q L/h, le débit du secteur est n q/1 000 m³/h. Une surface de 1 000 m² divisée en cinq secteurs de 200 m² reçoit un besoin brut journalier de 4,706 m³ (exemple 4.08). Si chacun comprend 200 goutteurs de 2 L/h, son débit vaut 0,4 m³/h et son volume journalier 0,941 m³ ; il faut environ 2,35 h par secteur. Un fonctionnement strictement successif exige 11,76 h/j. Deux secteurs simultanés nécessitent 0,8 m³/h et une pression suffisante ; avec trois cycles de secteurs (2 + 2 + 1), la durée d'exploitation est d'environ 7,06 h. Il faut vérifier que le débit réellement disponible et la fenêtre d'irrigation le permettent. Cet exemple ne prescrit pas le nombre de goutteurs par m².

Le volume brut doit être mesuré au débitmètre, et la dose reçue contrôlée. L'uniformité de distribution du quart inférieur DUlq = 100 × q̄quart inférieur/q̄total ; pour huit débits mesurés (L/h) 1,7 ; 1,8 ; 1,9 ; 2,0 ; 2,0 ; 2,1 ; 2,1 ; 2,2, la moyenne vaut 1,975 et la moyenne du quart inférieur 1,75, soit DUlq = 88,6 %. Huit mesures ne suffisent pas à certifier un réseau réel : échantillonner des rampes différentes, aux points hauts/bas et en tête/milieu/fin. Un quart inférieur faible peut révéler pression inadéquate, colmatage, différences d'émetteurs ou fuites. L'uniformité ne mesure pas directement les pertes par drainage ou évaporation. Références R04-18, R04-19 et R04-29.

## Entretien et sécurité sanitaire

La filtration est choisie selon le plus petit passage des émetteurs et la nature de l'eau : sable, limons, particules, algues ou précipités. Les filtres à tamis ou disques et les filtres à média ont des fonctions différentes ; appliquer les spécifications du constructeur. Les colmatages chimiques et biologiques peuvent nécessiter un traitement adapté après analyse de l'eau, sans dosage universel ni mélange improvisé. Rincer les extrémités, surveiller la chute de pression et consigner les interventions. Avant l'hiver, protéger le réseau du gel selon la notice, vidanger les éléments exposés et isoler les pompes si nécessaire. Surveiller les tuyaux exposés aux rongeurs et aux engins.

L'analyse d'eau d'irrigation distingue la salinité ECw, les risques de toxicité spécifique et le risque de dispersion structurale des argiles. Le rapport d'adsorption du sodium, SAR = Na/√[(Ca + Mg)/2], se calcule avec les concentrations exprimées en mmol de charge par litre (meq/L). Na = 6, Ca = 4 et Mg = 2 donnent SAR ≈ 3,46 selon cette convention. On interprète le SAR avec la conductivité et les propriétés du sol ; une eau de faible salinité peut déstabiliser certaines argiles à SAR élevé. Voir Ayers et Westcot (R04-16) et tome 2. Ne pas traiter ce rapport comme un critère de potabilité.

## Ollas : irrigation par paroi poreuse

Une olla est un récipient en céramique non vitrifiée, généralement enterré à proximité des racines. L'eau migre au travers de la paroi sous l'effet des gradients de charge, puis se redistribue dans le sol. La conductivité de la céramique, son épaisseur, la surface mouillée, la hauteur d'eau et l'état hydrique du sol contrôlent le débit. Le débit peut s'atténuer lorsque le sol adjacent est humide ; cette autorégulation est partielle et ne signifie pas que la plante reçoit exactement son besoin. Bainbridge (2001, R04-20; voir aussi R04-34) décrit cette méthode traditionnelle ; les essais et contextes ne suffisent pas à établir un pourcentage d'économie universel par rapport à un goutte-à-goutte bien géré.

![Figure 4.11 — Olla et distribution de l'humidité : coupe de principe.](../05-illustrations/svg/figure-04-11.svg)

*Source et lecture : Coupe originale, principe décrit par R04-20 et R04-34; rayon de mouillage non quantifié.*

**Protocole comparatif.** Choisir des récipients compatibles avec l'usage, vérifier absence de fuite au fond et caractériser la perte de volume par 24 h en conditions contrôlées. Installer des groupes de plants de même variété et âge dans des zones comparables ; comparer olla, goutte-à-goutte et, si pertinent, arrosage de référence avec répétitions. Consigner eau apportée (L), humidité à plusieurs distances et profondeurs, temps d'entretien, rendement et état sanitaire. Protéger l'ouverture contre insectes et débris, prévoir l'accès pour remplissage, surveiller les racines qui peuvent coloniser la paroi et la fragilité au gel. La méthode est intéressante pour des plantations dispersées ou de petites surfaces ; la fréquence de remplissage et le coût par unité peuvent devenir limitants à grande échelle. Données scientifiques insuffisantes pour fixer un rayon de mouillage standard par contenance.

## Autres méthodes d'irrigation

| Méthode | Mécanisme / intérêt | Limites |
|---|---|---|
| Aspersion | Application aérienne, couverture de surfaces continues, levée | Vent, mouillage foliaire, dérive, pression |
| Microaspersion | Mouillage plus localisé autour d'un végétal | Vent, évaporation, colmatage |
| Goutte-à-goutte | Apport localisé et programmable | Distribution racinaire hétérogène, filtration |
| Olla | Diffusion lente par céramique poreuse | Main-d'œuvre, fragilité, débit variable |
| Surface gravitaire | Avance de l'eau en raie, planche ou bassin | Nivellement, érosion, uniformité, drainage |

L'irrigation de surface gravitaire se distingue d'un réseau de goutteurs alimenté par gravité. Dans une raie, le temps de présence de l'eau en chaque point dépend de son avance et de son retrait. Si l'eau arrive tard à l'extrémité, l'amont peut être surirrigué. L'analyse doit intégrer débit d'entrée, pente, rugosité, infiltration, longueur, érosion et éventuel écoulement de sortie (R04-18). La gravité économise potentiellement l'énergie de distribution mais ne garantit ni efficacité d'application ni absence de risque. Pour un équipement d'aspersion, une pluie artificielle moyenne de 8 mm/h sur 100 m² correspond à 0,8 m³/h ; si l'infiltration réelle est inférieure, fractionner les apports et vérifier le ruissellement. Utiliser des pluviomètres répartis pour estimer l'homogénéité du dispositif.

# 4.13 — Ruissellement, noues, baissières et fossés d'infiltration

## Réduire la production de ruissellement avant de l'intercepter

Une stratégie hiérarchisée commence par identifier les sources de ruissellement : toitures, routes, sols nus, traces de roues, compaction, zones saturées ou apports externes. Préserver la couverture, restaurer les chemins d'écoulement sûrs, éviter de créer de nouvelles surfaces imperméables et protéger les sols contre les charges en période humide. Un ouvrage d'infiltration ne doit pas recevoir un flux pollué sans prétraitement adapté. Les bénéfices des pratiques de couverture documentés au chapitre 4.06 n'autorisent pas à supprimer un exutoire de sécurité.

Une noue est une dépression généralement peu profonde, souvent végétalisée, servant à ralentir, stocker temporairement, infiltrer ou transporter l'eau. Une baissière (swale au sens permaculturel) est souvent implantée près d'une courbe de niveau pour favoriser la rétention et l'infiltration, parfois associée à un bourrelet aval. Un fossé peut être conçu pour collecter et évacuer, ce qui n'est pas la même fonction. Un fossé d'infiltration vise le stockage temporaire et l'infiltration, sous réserve de la capacité du sol. Le choix dépend du régime hydrologique et non du nom donné à l'ouvrage.

## Volume d'un épisode et débit de pointe

Pour une première estimation, un coefficient de ruissellement C peut convertir une pluie en lame écoulée : V = C P A/1 000 en m³, P en mm, A en m². Il varie avec humidité antécédente, intensité, pente et couverture. Pour 2 000 m², une pluie fictive de 40 mm et C = 0,35 donnent 28 m³. Si le sol est saturé et C = 0,70 dans un scénario plus défavorable, le volume passe à 56 m³. Ce modèle est un ordre de grandeur, pas une analyse de crue.

Le débit de pointe pour un petit bassin (R04-33) peut être estimé par la méthode rationnelle : Qp = CiA/3 600 (L/s, i en mm/h, A en m²), dans les conditions d'application de la méthode. L'intensité doit correspondre à une durée au moins compatible avec le temps de concentration et à un niveau de risque adapté. Volume et débit de pointe sont deux critères indépendants : un dispositif peut avoir assez de volume mais un orifice d'entrée trop petit. Pour i = 60 mm/h, C = 0,35 et A = 2 000 m², Qp = 11,67 L/s. Ne pas combiner arbitrairement un volume d'une pluie de 24 h avec une intensité d'orage pour prétendre définir un hydrogramme. Les ouvrages à enjeu nécessitent des données IDF locales (intensité-durée-fréquence), une modélisation et une étude hydraulique.

## Géométrie et temps de vidange : calcul de pré-étude

Une section trapézoïdale de fond b, hauteur d'eau h et talus m horizontal pour 1 vertical, a une aire S = h(b + mh) ; sa largeur au miroir est b + 2mh. Pour b = 0,50 m, h = 0,25 m, m = 2, S = 0,25 m². Sur 40 m parfaitement horizontaux, le volume géométrique est 10 m³. Le calcul ne prévoit ni revanche de sécurité, ni sédiments, ni variations de terrain. Pour une noue en pente, l'eau n'atteint pas nécessairement la même profondeur partout : employer des profils et une courbe hauteur-volume. Ces dimensions fictives expliquent la géométrie ; elles ne constituent pas une recommandation constructive.

![Figure 4.12 — Section trapézoïdale et distinctions entre volume utile et marge de sécurité.](../05-illustrations/svg/figure-04-12.svg)

*Source et lecture : Géométrie fictive du chapitre 4.13; axes en mètres. Aucun dimensionnement de sécurité.*

Si la surface de fond est de 20 m² et le taux effectif d'infiltration sous hypothèses saturées de 5 mm/h, le débit d'infiltration vaut seulement 0,10 m³/h. Pour 10 m³ pleins, le temps approximatif de vidange est 100 h, en négligeant les talus, l'évolution de la charge et la variation du taux. Ce calcul permet de détecter un problème : un nouvel épisode pourrait survenir avant vidange. Le sol, la nappe, la proximité d'un bâti, d'une pente ou d'un captage peuvent interdire la solution. Les valeurs d'infiltration doivent être déterminées par des essais adaptés au fond futur de l'ouvrage et aux conditions défavorables, avec un facteur de conception justifié par l'étude, pas un coefficient systématique choisi au hasard.

## Capacité de transport et débordement sûr

Pour un chenal à surface libre approximativement uniforme, Manning-Strickler (R04-30) donne Q = (1/n) A Rh^(2/3) S0^(1/2), avec Q en m³/s, A section mouillée en m², Rh = A/Pm rayon hydraulique en m, Pm périmètre mouillé en m, S0 pente énergétique approximée par la pente longitudinale et n coefficient de Manning en s/m^(1/3). Ce calcul n'est pas adapté à une dépression horizontale sans écoulement uniforme, ni aux écoulements rapidement variés au voisinage d'une surverse. La rugosité d'une noue végétalisée varie avec hauteur de végétation, saison et profondeur d'eau. La vitesse admissible dépend de l'érodabilité, des protections et de l'entretien. La capacité calculée doit être confrontée aux conditions aval et aux risques de débordement ou d'obstruction.

Les baissières et noues ne doivent jamais emprisonner des volumes sans exutoire étudié. Un bourrelet aval est susceptible de céder et de libérer brutalement de l'eau ; si l'ouvrage s'apparente à une digue, les risques changent d'échelle. Ne pas implanter de stockage infiltrant au-dessus d'un talus instable, à proximité de fondations ou sur un terrain où l'eau peut ressortir chez un voisin sans évaluation. Les lignes de niveau n'empêchent pas les débordements latéraux. Contrôler après pluies les dépôts, traces d'érosion, affaissements et durée de rétention. Les ouvrages doivent être mis hors service ou corrigés si des désordres apparaissent, sous supervision appropriée.

# 4.14 — Mares, étangs, drainage et zones humides

## Trois fonctions à ne pas confondre

Une mare écologique vise principalement les habitats et les cycles biologiques. Une réserve d'irrigation vise un volume mobilisable et une fiabilité hydraulique. Un ouvrage de gestion pluviale vise à contrôler un débit, une durée de rétention ou une infiltration. Une même installation peut combiner certaines fonctions, mais des conflits sont possibles. Un prélèvement important en été peut exposer les œufs et larves d'amphibiens ou assécher une mare au moment critique ; une mare permanente avec introduction de poissons peut réduire certaines communautés d'invertébrés et d'amphibiens. Il faut définir une fonction principale et des limites d'exploitation avant le dessin. Voir tome 8 pour les habitats aquatiques et la biodiversité.

Les habitats humides fonctionnent selon leur hydropériode : date, durée et profondeur de submersion et de saturation. Une mare temporaire n'est pas nécessairement dégradée parce qu'elle s'assèche. La variation de niveaux, les pentes douces lorsqu'elles sont compatibles avec la sécurité, les zones végétalisées et la qualité de l'eau peuvent favoriser des habitats différents. Éviter les apports enrichis en nutriments, les introductions d'espèces exotiques et les connexions artificielles non étudiées avec des cours d'eau. L'OFB décrit les fonctions hydrologiques et écologiques des zones humides (R04-21). Une mare artificielle ne compense pas automatiquement la perte d'une zone humide naturelle.

## Estimation de volume et évolution du plan d'eau

Pour un bassin fictif dont les surfaces à deux niveaux sont A0 = 50 m² et A1 = 90 m², séparées verticalement de 0,5 m, l'approximation trapézoïdale donne V = (A0 + A1)Δh/2 = 35 m³. La méthode suppose une interpolation linéaire des surfaces ; des levés supplémentaires améliorent la précision. Pour un bassin assimilable à un tronc de pyramide ou de cône à sections semblables, utiliser V = h(A0 + A1 + √(A0A1))/3. Ne pas calculer le volume d'une mare irrégulière par surface maximale × profondeur maximale : cette opération surestime souvent la capacité.

Si la surface mouillée varie de 60 à 100 m² et que l'évaporation nette vaut 4 mm/j, la perte varie de 0,24 à 0,40 m³/j selon le niveau. Il faut intégrer la pluie directe, les apports, prélèvements, fuites et débordements dans une courbe de niveau journalière. Les fuites ne peuvent pas être déduites d'une baisse de niveau sans tenir compte de l'évaporation et des autres flux. Une mare alimentée par une nappe peut changer de comportement selon les saisons.

![Figure 4.13 — Coupe conceptuelle d'une mare à hydropériode variable.](../05-illustrations/svg/figure-04-13.svg)

*Source et lecture : Schéma original, d’après R04-21; non à l’échelle, niveaux illustratifs.*

## Drainage agricole : diagnostic avant intervention

Le drainage de surface évacue des eaux stagnantes en surface ; le drainage souterrain abaisse ou contrôle la nappe dans certains sols. Le manque d'oxygène des racines en sol saturé limite la respiration, peut modifier les cycles de l'azote, du fer et du manganèse et fragiliser les cultures. Cependant une saturation saisonnière peut être une propriété normale et écologique du milieu. L'assèchement peut accroître les flux de nitrate, accélérer l'oxydation de sols organiques, modifier les habitats et diminuer la ressource disponible en période sèche. La FAO documente les compromis de drainage et la qualité des eaux évacuées (R04-24).

Distinguer une semelle compacte superficielle, une nappe perchée au-dessus d'un horizon restrictif, une nappe générale remontante, une arrivée latérale d'eau ou un défaut d'exutoire. Relever les niveaux d'eau sur des piézomètres installés professionnellement si nécessaire, les dates de saturation, la texture par horizon et les indices d'hydromorphie. Les horizons à traits rédoxiques signalent des conditions passées ou répétées de saturation, mais ils ne suffisent pas toujours à interpréter le régime actuel. Les sols peuvent garder des traces après modification hydrologique.

Pour une terre agricole hors zone protégée, les alternatives à un drainage lourd incluent l'adaptation des cultures, le report des interventions, l'amélioration de la portance, la protection structurale et une organisation différente des surfaces. Des planches surélevées peuvent aider dans certaines conditions, mais ne constituent pas une autorisation de remblayer une zone humide. Le dimensionnement d'un drainage enterré (profondeur, écartement, enveloppe, pente et exutoire) exige conductivité des horizons, recharge de projet, niveau de nappe cible et étude des impacts. Une formule de drainage stationnaire telle que Hooghoudt repose sur des hypothèses géométriques et hydrauliques ; le présent tome ne fournit pas un calcul exécutoire faute de données et de validation spécifique. Faire intervenir un hydrogéologue ou un bureau spécialisé.

## Repères réglementaires français, à vérifier avant travaux

Le cadre français est abordé ici sans interprétation locale et doit être vérifié à la date du projet. Les ouvrages et prélèvements peuvent relever de plusieurs rubriques de la nomenclature eau (IOTA, Code de l'environnement R.214-1). Au titre de R.214-5, un prélèvement total inférieur ou égal à 1 000 m³/an est assimilé à un usage domestique ; cela ne dispense pas des déclarations applicables aux puits et forages domestiques, de la protection des captages ou des restrictions locales. Au-delà, la qualification et les seuils dépendent de la nature du prélèvement, du milieu et du zonage. Les références ministérielles et Service public précisent ces obligations (R04-22, R04-23, R04-32).

À titre de repère de lecture de la nomenclature consultée, les plans d'eau visés par la rubrique 3.2.3.0 relèvent d'une déclaration au-dessus de 0,1 ha et en dessous de 3 ha, et d'une autorisation à partir de 3 ha, sous réserve des exceptions et autres rubriques. Les opérations portant atteinte à des zones humides visées par la rubrique 3.3.1.0 relèvent généralement d'une déclaration au-dessus de 0,1 ha et en dessous de 1 ha, et d'une autorisation à partir de 1 ha. Les autres impacts, espèces protégées, captages, cours d'eau, zones de répartition des eaux, documents d'urbanisme et effets cumulés peuvent imposer d'autres procédures, même pour des surfaces inférieures. Ne jamais en déduire qu'un ouvrage de moins de 1 000 m² est libre de toute contrainte. La page réglementaire exacte a été repérée, mais son texte complet n'a pas pu être rouvert dans cette recherche ; confirmer les seuils sur Légifrance et auprès de la DDT(M) avant décision (R04-23).

# 4.15 — Sécheresse, changement climatique et stratégie de résilience

## Sécheresses météorologique, agricole et hydrologique

Une sécheresse météorologique correspond à un déficit de précipitations par rapport au climat de référence ; une sécheresse agricole concerne l'eau disponible pour les cultures ; une sécheresse hydrologique concerne notamment débits et nappes. Elles ne coïncident pas nécessairement. Une nappe peut rester haute alors que la couche racinaire est sèche, ou une source peut s'affaiblir après plusieurs mois de déficit. Le GIEC identifie en Europe des risques agricoles associés à la combinaison chaleur-sécheresse et des tensions sur les ressources en eau (R04-25). Les scénarios climatiques futurs ne sont pas des prévisions journalières d'une parcelle ; employer plusieurs trajectoires et données locales.

La stratégie de résilience associe réduction de demande, protection du sol, adaptation culturale, diversification de ressources réellement indépendantes, stockage et gestion de la pointe. Les bénéfices hydriques du paillage dépendent notamment de la réduction de l'évaporation du sol, du stade cultural, du climat et de la circulation des pluies. Les arbres réduisent parfois le stress thermique mais transpirent et peuvent concurrencer les cultures. Un ombrage excessif diminue la photosynthèse et certains rendements. Ne pas additionner des pourcentages d'économie issus d'essais différents comme s'ils étaient indépendants. Comparer les volumes réellement prélevés et les rendements marchands sur plusieurs saisons.

## Priorités et règles de réduction

Établir les besoins incompressibles, tels que l'abreuvement et les usages sanitaires licites, puis les besoins des cultures selon leur stade de sensibilité, leur valeur et leur délai de récupération. Les jeunes arbres en installation peuvent nécessiter un suivi rapproché ; une plantation supplémentaire engage des besoins futurs. En cas de disponibilité réduite, diminuer les surfaces irriguées ou décaler les plantations plutôt que maintenir artificiellement un projet impossible. L'irrigation déficitaire contrôlée peut être étudiée pour certaines espèces et stades, mais les effets sur rendement et qualité ne se généralisent pas ; éviter d'imposer un stress sans référence agronomique ni surveillance.

Les restrictions d'usage sont définies localement, en France notamment par des arrêtés préfectoraux. Consulter VigiEau et l'arrêté applicable à la nature de l'eau et de l'activité (R04-26). La présence d'un puits ou d'une cuve ne constitue pas en soi une exemption. Le plan hydrique doit prévoir un scénario où un prélèvement devient interdit ou très limité.

## Exemple de plan de contingence

Pour un système fictif consommant 4,7 m³/j, avec 1,7 m³/j d'apport et 60 m³ disponibles, le déficit net est de 3 m³/j et l'autonomie théorique est de 20 jours. Si la demande est réduite de 30 % à 3,29 m³/j sans modification de l'apport, le déficit devient 1,59 m³/j et l'autonomie théorique 37,7 jours. Cette réduction n'est pas un gain garanti à rendement égal ; elle doit correspondre à des économies mesurées ou à une diminution explicite des usages. Si l'apport tombe à zéro, l'autonomie à demande réduite n'est plus que de 18,2 jours. Mettre à jour le tableau avec le stock réel, le débit autorisé et les prévisions.

| Indicateur | Signal d'action proposé | Action conditionnelle |
|---|---|---|
| Jours d'autonomie projetés | Inférieurs au délai de réorganisation | Réviser immédiatement le programme |
| Débit de source | Baisse persistante hors variabilité habituelle | Re-mesurer, vérifier restrictions et modèle |
| Uniformité d'irrigation | Dégradation par rapport à la réception | Contrôle pression, filtre et fuites |
| Stock racinaire | Dépassement prévu de RAW | Ajuster dose selon culture et ressource |
| Pluie intense prévue | Ouvrage non vidangé ou exutoire obstrué | Contrôler sans se mettre en danger, solliciter aide si nécessaire |

Les signaux ci-dessus sont un cadre de décision, non des valeurs réglementaires. Fixer pour chaque site des responsables, seuils et délais. Documenter également les conséquences sur les milieux en aval ; la résilience d'une exploitation ne doit pas être obtenue par transfert de risque ou surexploitation de la ressource.

# 4.16 — Étude de pré-dimensionnement générique et dossier opérationnel

## Cas fictif A : microferme de 0,8 ha

Le cas illustre une chaîne de décisions et n'est fondé sur aucun terrain réel. Hypothèses : surface productive irriguée de 1 000 m², 120 m² de toiture, 750 mm de pluie annuelle, RU estimée à 60 mm pour une culture représentative, ETo de pointe 5 mm/j, Kc 0,9, pluie efficace de 0,5 mm/j dans le scénario de pointe, efficacité globale 0,85. Un apport complémentaire supposé utilisable de 1,7 m³/j est envisagé en été. Aucune source, topographie ou réglementation locale n'est supposée connue. Les chiffres servent à vérifier la cohérence interne des calculs.

Le besoin de pointe de 4,706 m³/j excède l'apport de 3,006 m³/j. Pour 30 jours à ce régime, le déficit est de 90,18 m³ ; une réserve utile de 60 m³ ne suffit pas. La collecte annuelle théorique sur toiture est 72 m³, mais sans série saisonnière on ne peut pas compter ce volume comme apport estival. Trois solutions à comparer : A — maintenir la surface et rechercher une réserve légalement et techniquement réalisable ; B — réduire la surface irriguée en pointe ; C — fractionner le calendrier et privilégier les cultures moins dépendantes de la pointe estivale. La surface maximale théorique alimentée par le seul apport de 1,7 m³/j, à 4 mm nets et 85 % d'efficacité, est A = 1,7 × 1 000 × 0,85/4 = 361,25 m². La valeur diminue si l'apport devient indisponible ou si d'autres usages le mobilisent.

| Décision | Données encore nécessaires | Condition de passage |
|---|---|---|
| Surface cultivée | Demandes par stade, rendements, travail | Scénario de sécheresse supportable |
| Stockage | Séries de pluie et débit, pertes, contraintes | Simulation de plusieurs années et étude de sécurité |
| Distribution | Profil altimétrique, longueurs, débit, diamètres | Pression mesurée au point défavorable |
| Implantation | Sols, zone humide, accès, ombres | Carte des contraintes vérifiée |
| Extension | Récoltes, volumes, coût, temps | Performance observée sur un cycle complet |

La conception de la distribution peut utiliser les cinq secteurs du chapitre 4.12, mais l'implantation n'est pas décidée sans carte. Les aménagements réversibles (capteurs, essai de couvert, lignes mobiles) sont privilégiés pendant le diagnostic. Ce cas n'est pas un plan de terrassement. La figure suivante donne un exemple géométrique de répartition de surfaces, sans représentation de la topographie ni des ouvrages réels.

![Figure 4.14 — Organisation spatiale d'une parcelle fictive de 100 × 80 m.](../05-illustrations/svg/figure-04-14.svg)

*Source et lecture : Plan fictif original; axes en mètres, échelle graphique, nord en haut.*

## Cas fictif B : verger diversifié et irrigation de secours

Une plantation hypothétique de 100 jeunes arbres dispose d'une dose de secours de 20 L/arbre par intervention, à considérer uniquement comme donnée de calcul. Chaque intervention demande 2 m³ nets. Si l'efficacité retenue est 0,90, le volume brut atteint 2,22 m³. Deux interventions par semaine demandent 4,44 m³/semaine. La fréquence et la dose réelles doivent être déterminées par le sol, le volume racinaire, la pluie et les espèces ; elles ne sont pas des prescriptions. Pour 100 arbres à deux émetteurs de 4 L/h, le débit du secteur complet est 0,8 m³/h. Une dose brute de 2,22 m³ exige environ 2,78 h si le débit est constant. Un jeune arbre et un arbre adulte n'ont pas le même volume racinaire ni le même profil de demande. La stratégie d'irrigation peut évoluer vers un secours ciblé si les mesures confirment l'autonomie des arbres établis.

## Fiches opérationnelles réutilisables

**Fiche A — Relevé terrain.** Renseigner unité spatiale, coordonnées, système de référence, date, altitude, précision, pente, exposition, substrat, horizons, profondeur utile, couverture, signes d'érosion et de saturation, photographies et contraintes. Identifier les données observées, calculées et supposées.

**Fiche B — Débit de ressource.** Renseigner identifiant de l'émergence/ouvrage, méthode de mesure, date, météo récente, volume (L), durée (s), débit (L/s), incertitude, niveau d'eau si pertinent, débit résiduel, autorisations, observations. Répéter à dates régulières et lors de l'étiage sans modifier l'émergence. Indiquer explicitement débit physique, débit autorisé et débit effectivement disponible.

**Fiche C — Contrôle irrigation.** Noter secteur, nombre et modèle d'émetteurs, pression en tête et en fin, niveau de cuve, volume au compteur, durée, données de capteurs, prélèvements d'émetteurs, DUlq, état des filtres, anomalies et action corrective. Conserver les valeurs de réception comme référence.

**Fiche D — Bilan de stockage.** Relever stock au début et à la fin, pluie, apport capté, prélèvements par usage, évaporation estimée, fuites ou débordements observés. Calculer le résidu du bilan ; un écart systématique entre stock mesuré et calculé indique une erreur de mesure, un terme non comptabilisé ou un dysfonctionnement.

**Fiche E — Revue de conception.** Comparer objectif, valeur de référence, valeur observée, méthode, date, incertitude et seuil de décision. Enregistrer les changements de plan et les raisons. Une décision réversible avec protocole de suivi est préférable à une intervention lourde fondée uniquement sur un score théorique.

## Synthèse : décisions à ne pas prendre sur ce seul tome

Les modèles présentés permettent de dimensionner une première enveloppe de besoins, de comparer des variantes et de préparer un dossier technique. Ils ne permettent pas, sans données locales, d'autoriser un prélèvement, de dimensionner un barrage, de définir la sécurité d'une digue, de garantir la stabilité d'une excavation, de certifier la potabilité d'une eau ou de prescrire un drainage en zone humide. Le risque change avec l'aval, les volumes, la pente et les personnes exposées. Il est nécessaire de solliciter les compétences techniques et administratives correspondantes avant réalisation. Ce constat est une limite d'application, non une exigence de certification académique de l'ouvrage.
