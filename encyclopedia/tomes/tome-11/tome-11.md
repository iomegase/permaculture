# Tome 11 — Bases de données, modélisation informatique et algorithmes

# 11.01 | Architecture de référence et objectifs
## Transformer un savoir en décision calculable
Une application de permaculture ne doit pas réduire une plante à une liste d'amis et d'ennemis. Elle doit représenter le taxon, le matériel cultivé, les mesures, leur contexte, les hypothèses et les objectifs de l'utilisateur. La décision finale est un compromis entre faisabilité biologique, sécurité, production, disponibilité des ressources et incertitude. La base constitue une mémoire de preuves ; le moteur de recommandation en est un consommateur, non une source de vérités.
## Séparation des responsabilités
Le système proposé comporte cinq couches : acquisition brute immuable, normalisation et résolution taxonomique, référentiel publié, services de calcul, interface de décision. Un résultat est traçable jusqu'au jeu de données et aux versions des règles. Une nouvelle observation ne modifie pas rétroactivement une simulation archivée. La publication doit être atomique : une version du référentiel associe taxons, traits, relations et règles compatibles.
## Choix d'architecture
PostgreSQL constitue le stockage de référence ; PostGIS est recommandé pour les polygones et distances, une projection RDF demeure facultative. Les documents originaux et jeux volumineux sont stockés hors des tables transactionnelles. Un backend Next.js peut servir la lecture et soumettre les calculs lourds à un worker séparé. Le démonstrateur livré utilise SQLite et Python pour fonctionner localement sans infrastructure externe. Ce choix n'impose pas de migration de l'application existante.
## Critères d'acceptation
Toute recommandation doit retourner les contraintes satisfaites, les contraintes inconnues, les relations utilisées, leurs sources, un identifiant de scénario et la version du moteur. L'interface ne doit pas afficher un score comme une probabilité de réussite. Les calculs peuvent être déterministes même lorsque leurs données sont incertaines.
**Exemple :** Deux cultivars d'un même pommier peuvent partager un taxon mais avoir des exigences de pollinisation différentes. Le taxon ne suffit donc pas à établir un plan de plantation.
**Références :** S11-03, S11-11, S11-19, S11-21
# 11.02 | Taxonomie, nomenclature et cultivars
## Identité biologique et identité documentaire
Le nom scientifique est une chaîne révisable, alors qu'un identifiant interne doit rester stable. Un nom valide au sens nomenclatural n'est pas nécessairement le nom accepté par un référentiel taxonomique à une date donnée. Conserver le nom brut, l'auteur, le rang, le référentiel, le nom accepté, la version de résolution et le type de correspondance. Les concepts taxonomiques divergents ne doivent pas être fusionnés sur la seule égalité des chaînes.
## Modèle proposé
Taxon(id, rang, parent_id) représente le concept interne. TaxonName conserve chaque graphie et statut ; ExternalIdentifier associe le taxon à une autorité et un identifiant versionné. Cultivar est une entité distincte reliée à un taxon lorsque l'identification est connue. Le porte-greffe doit également être documenté : il influence notamment la vigueur et l'occupation spatiale sans modifier le nom du greffon. Le nom vernaculaire est localisé par langue et région, jamais utilisé comme clé primaire.
## Résolution semi-automatique
Normaliser Unicode et espaces sans supprimer arbitrairement les épithètes ni les auteurs. Chercher une correspondance exacte sur nom et rang puis examiner les synonymes du référentiel retenu. Un résultat de rapprochement flou est une proposition à valider. Les homonymes, hybrides, noms incomplets et changements de circonscription déclenchent un contrôle manuel. Conserver les identifiants précédents comme alias ; ne pas écraser les observations déjà rattachées.
## Contrôles
Une fusion doit être réversible. L'historique enregistre l'ancien identifiant, le nouveau, la justification et la date. La chaîne de synonymie doit aboutir à un concept accepté ou à un statut non résolu ; détecter les cycles. L'importeur ne doit pas créer un taxon par simple nom commun.
**Exemple :** Le champ « menthe » ne permet pas de trancher entre Mentha spicata, Mentha × piperita et d'autres taxons. Enregistrer une identification non résolue plutôt qu'une espèce arbitraire.
**Références :** S11-01, S11-02, S11-03, S11-04
# 11.03 | Inventaire des référentiels et stratégie d'acquisition
## Une source par type d'information
WFO et POWO servent à la résolution de noms ; les observations d'occurrence GBIF renseignent la présence documentée dans un lieu et une période. Une occurrence ne prouve ni adaptation horticole ni rendement. TRY apporte des mesures de traits, avec des méthodologies et contextes variables. MIAPPE décrit les expériences de phénotypage et BrAPI fournit une interface d'échange pour les systèmes de sélection. Une même donnée redistribuée par plusieurs agrégateurs ne constitue pas plusieurs preuves indépendantes.
## Collecte reproductible
Définir un périmètre taxonomique et géographique, puis enregistrer les requêtes, dates, filtres, versions et identifiants de téléchargement. Préférer les exports identifiables pour les collectes massives et les API pour les recherches ciblées. Conserver l'empreinte SHA-256 du fichier et le manifeste ; lors d'une réimportation, dédupliquer par source, version et identifiant original. Respecter les quotas, temporisations et conditions d'usage.
## Priorisation pour 5 000 plantes
Commencer par les identifiants et synonymes des taxons cultivés ciblés, puis les traits essentiels (dimensions, phénologie, rusticité contextualisée, besoins, usages, toxicité). Compléter les mesures scientifiques et données de terrain, puis seulement les relations documentées. Un catalogue partiellement renseigné avec lacunes visibles est préférable à un catalogue exhaustif fictif. Mettre les champs indisponibles à null, pas à zéro.
## Licences
Conserver licence de l'enregistrement, attribution, DOI et restrictions. Les droits sur les images et données peuvent différer. Les observations GBIF peuvent être sous CC0, CC BY ou CC BY-NC : une application commerciale doit écarter ou autoriser séparément les données non commerciales. Ne pas supposer que l'accès public autorise l'extraction ou redistribution intégrale d'une base.
**Exemple :** Une synchronisation de 5 000 lignes par lots de 100 génère 50 lots ; un échec au lot 21 doit reprendre au dernier lot validé sans doubler les lignes 1 à 2 000.
**Références :** S11-01, S11-02, S11-04, S11-06, S11-07, S11-08, S11-09, S11-10, S11-23, S11-24
# 11.04 | Ontologie, traits et dictionnaire de données
## Définir les concepts avant les colonnes
Distinguer trait biologique, exigence de culture, usage humain, fonction écologique et résultat expérimental. La hauteur adulte est un trait conditionnel ; un effet sur un ravageur est une relation contextualisée ; la comestibilité concerne une partie et une préparation. Une catégorie « couvre-sol » peut désigner une fonction de conception, pas une famille botanique. Les concepts reçoivent des identifiants et des définitions, avec unités et catégories autorisées.
## Mesures et échelles
Une observation de trait doit porter valeur, unité, méthode, organe, stade, environnement, date, incertitude et source quand ils existent. Les valeurs d'une espèce en pot ne se substituent pas directement aux valeurs de la même espèce en plein champ. Pour une variable ordinale telle que la tolérance à l'ombre, utiliser une échelle définie et non une conversion arbitraire en pourcentage de lumière. L'unité canonique permet les calculs ; la valeur brute reste conservée.
## Cardinalités
Taxon 1-n Mesure ; TraitDefinition 1-n Mesure ; Source 1-n Mesure ; Mesure n-1 Contexte. Une fiche dérivée agrège les mesures, mais ne devient pas la seule copie. Un trait manquant, non mesuré, non applicable ou refusé pour licence doit être distingué. Les valeurs catégorielles utilisent des codes stables et des libellés traduits. Ajouter des assertions de sécurité séparées des traits de rendement.
## Contrats de données
Le schéma JSON du démonstrateur impose les types des mesures de pH, lumière et eau, les intervalles admissibles et le statut synthétique. Un validateur métier contrôle également l'ordre des bornes et les références. Les contraintes entre champs ne sont pas toutes exprimables de façon portable par un schéma générique.
**Exemple :** 150 cm et 1,5 m sont numériquement équivalents après conversion ; une hauteur maximale de 1,5 m n'est cependant pas une moyenne de 1,5 m.
**Références :** S11-03, S11-07, S11-09, S11-10, S11-20
# 11.05 | Provenance, niveaux de preuve et contradictions
## Mesure, assertion et inférence
Une mesure est une observation contextualisée ; une assertion formule un résultat interprété ; une inférence résulte d'une règle ou d'un modèle. La provenance relie entité, activité de transformation et agent responsable, dans l'esprit de PROV-O. La date de collecte ne doit pas être confondue avec la date de publication ni avec la date d'import.
## Grille éditoriale proposée
A : synthèse robuste ou convergence d'études pertinentes ; B : expérience contrôlée documentée ; C : observation, étude exploratoire ou expertise contextualisée ; D : hypothèse ou transfert non vérifié. Cette grille interne n'est pas un instrument clinique ou une norme officielle. Le niveau et l'applicabilité sont séparés : une étude solide sur un autre climat peut rester peu transférable. Un texte réglementaire reçoit un type distinct et une juridiction, pas une note biologique.
## Contradictions
Enregistrer les résultats positifs, négatifs et nuls avec effectifs, mesures d'effet et intervalles lorsqu'ils sont disponibles. Avant agrégation, vérifier comparabilité des endpoints, modalités de traitement et unités. Ne pas voter à la majorité des articles lorsque les effectifs et les plans diffèrent. Si deux essais ne sont pas comparables, afficher leurs contextes plutôt qu'une moyenne.
## Politique de publication
Chaque assertion possède statut brouillon, relue, publiée ou retirée. Un changement de signe ou de taxon impose une revue. Une correction est une nouvelle version ; une simulation doit citer la version exacte du référentiel. La preuve absente reste inconnue : l'application ne doit pas traiter la neutralité comme un résultat constaté.
**Exemple :** Une inhibition de germination observée en boîte de Petri n'autorise pas une interdiction de plantation au jardin sans mesure d'exposition et confirmation en sol.
**Références :** S11-11, S11-12, S11-09
# 11.06 | Pipeline ETL, qualité et intégration continue
## Extraction et staging
Le pipeline lit des fichiers encodés explicitement et conserve les données brutes. Les métadonnées et licences sont validées avant les mesures. Les erreurs ne doivent pas disparaître dans un simple log : une table de quarantaine conserve la ligne d'origine, la cause et l'action proposée. Les reprises d'import utilisent une clé idempotente et une transaction.
## Transformation
Résoudre le taxon, mapper le trait, convertir l'unité avec une table de conversions, vérifier les bornes, contrôler la source, détecter les doublons exacts. La déduplication d'observations proches reste prudente : deux plantes mesurées le même jour ne sont pas automatiquement le même individu. Les lignes sans unité ou contexte ne sont pas extrapolées silencieusement.
## Validation et monitoring
Calculer la complétude par taxon et par trait, la proportion de lignes en quarantaine, le taux de noms ambigus, le taux de sources licenciées et la dérive entre versions. Un taux global peut cacher une absence complète de données pour certaines familles. Le rapport compare donc également les distributions par trait et climat. Les contrôles automatisés ne remplacent pas la lecture des anomalies.
## Tests d'invariants
Une borne inférieure ne dépasse pas sa borne supérieure ; une latitude est comprise entre -90 et 90 ; une valeur de rendement doit préciser masse fraîche ou sèche ; une source supprimée ne laisse aucune assertion orpheline. À l'import d'une version, les tests bloquants empêchent la publication ; les alertes non bloquantes doivent être examinées.
**Exemple :** Sur 1 000 mesures, 80 unités inconnues, 20 taxons ambigus et 10 lignes cumulant les deux produisent 90 lignes en quarantaine, pas 100. Le taux de rejet est 9 %.
**Références :** S11-03, S11-05, S11-11, S11-20
# 11.07 | Graphe des interactions interspécifiques
## Relations directionnelles et contexte
Une interaction doit relier un organisme source à un organisme cible, un mécanisme, un endpoint, des conditions et une preuve. La compétition pour la lumière, la facilitation hydrique, l'attraction de pollinisateurs et la transmission d'un pathogène ne sont pas commensurables sans préciser l'objectif. Une relation A vers B n'implique pas B vers A ; une relation réciproque exige deux assertions ou un mécanisme explicitement symétrique.
## Modèle d'arêtes
Les relations contiennent type, signe (+, -, 0 ou inconnu), intensité mesurée si disponible, unité d'effet, distance, période, méthode, source et niveau de preuve. Les relations à trois acteurs (plante, auxiliaire, ravageur) nécessitent un événement ou une chaîne d'hypothèses : une relation plante-auxiliaire ne garantit pas la réduction du ravageur. Le graphe peut être stocké en table d'arêtes indexée par taxon source et cible.
## Cooccurrences et causalité
Deux espèces rencontrées ensemble peuvent partager le même milieu, une histoire de dispersion ou un biais d'observation. Une association spatiale ne suffit pas pour isoler un effet causal. À l'inverse, une interaction peut exister sans cooccurrence positive détectable. Les relations inférées depuis GBIF doivent rester des hypothèses et ne pas alimenter directement des règles fortes de compatibilité.
## Recherche
Pour une guilde, explorer les arêtes des plantes présentes, les mécanismes en jeu et le niveau de preuve. Éviter la propagation automatique de « A aide B, B aide C, donc A aide C ». L'effet net dépend de ressources communes, de temporalité et de densité.
**Exemple :** Une plante fleurie attirant un auxiliaire et un auxiliaire consommant un puceron forment deux liens documentables, mais l'effet agronomique sur la culture exige une troisième mesure.
**Références :** S11-05, S11-12
# 11.08 | Allélopathie, toxicité et règles de prudence
## Mécanismes et endpoints
L'allélopathie concerne les effets médiés par des substances libérées par des organismes. Il faut distinguer inhibition de germination, croissance racinaire, croissance aérienne ou rendement. L'effet observé dépend de la concentration, du mode d'extraction, du substrat, des microorganismes, de l'espèce cible et du stade. Les mécanismes de compétition (eau, lumière, nutriments) doivent être contrôlés avant d'attribuer un effet à la chimie.
## Structure d'une assertion
Enregistrer la partie de la plante source, le traitement, la concentration, l'exposition, le témoin, l'espèce et le stade cibles, la réponse, l'incertitude et le contexte d'essai. Une étude en laboratoire est distincte d'un essai au champ. Un effet peut être favorable à certaines doses et défavorable à d'autres ; éviter un booléen universel « allélopathique ».
## Règles opérationnelles
Un risque de toxicité alimentaire, d'invasion réglementée ou de contamination n'est pas compensé par un intérêt mellifère. La règle bloquante nécessite une source adaptée à la juridiction et à l'usage, sinon le résultat est « à vérifier ». Pour l'allélopathie, un résultat de laboratoire seul génère une alerte expérimentale, non une incompatibilité absolue. La prudence doit rester proportionnée aux conséquences.
## Expérience de validation
Comparer un témoin sans plante source, une modalité avec compétition mais contrôle de l'exposition chimique si réalisable, et un traitement documenté ; randomiser et répéter. Mesurer la croissance et les ressources, définir l'endpoint avant l'essai. Les données du démonstrateur sont fictives : aucune relation réelle n'en est inférée.
**Exemple :** Si 20 graines sur 40 germent dans le témoin et 12 sur 40 dans le traitement, les proportions sont 50 % et 30 %, soit -20 points ; le résultat isolé ne démontre ni causalité en plein champ ni robustesse statistique.
**Références :** S11-12 ; proposition expérimentale et exemple arithmétique
# 11.09 | Filtrage écologique et modélisation du site
## Le site comme ensemble de contraintes
Le site doit être décrit à plusieurs échelles : climat régional, microclimat, profondeur et texture du sol, pH mesuré, humidité saisonnière, disponibilité de l'eau, exposition, topographie, zones protégées et contraintes d'accès. Le pas de temps et la résolution spatiale doivent être compatibles avec la décision. Les moyennes climatiques ne renseignent pas directement les gels tardifs ou sécheresses extrêmes.
## Données cartographiques
SoilGrids fournit des estimations spatiales accompagnées d'incertitudes ; la résolution nominale de 250 m ne constitue pas un diagnostic de parcelle. ERA5-Land apporte une réanalyse climatique, non une mesure de station sur le terrain. Le référentiel doit indiquer projection, résolution, période, profondeur et méthode de dérivation. Éviter les interpolations qui produisent une précision artificielle.
## Contraintes fortes et souples
Un espace interdit, une limite de hauteur ou une exclusion sanitaire attestée sont des contraintes fortes. Une tolérance imparfaite à une condition du milieu peut être une contrainte souple, avec coût et risque explicites. Une valeur inconnue pour une contrainte forte entraîne un état indéterminé et une demande de mesure, pas une validation. Un cultivar peut modifier les plages, à condition de disposer de preuves.
## Évaluation par scénarios
Construire des scénarios sec, médian et humide, non comme quantiles sans données probabilistes, mais comme hypothèses de sensibilité. Comparer les recommandations communes et celles dépendantes d'une hypothèse. La décision doit préciser quelles mesures locales pourraient la changer.
**Exemple :** Site pH 6,5 ; plage fictive 6–7 : compatible pour cette dimension. Si l'échantillon est absent, le moteur doit retourner inconnu même si une carte régionale estime 6,5.
**Références :** S11-13, S11-14
# 11.10 | Algorithme de compatibilité multicritère
## Formulation
Évaluer séparément le site et chaque interaction. Pour des critères observés, s_i vaut 1 à l'intérieur d'une plage et diminue linéairement jusqu'à 0 sur une marge définie. Le score de site est S = somme(w_i s_i)/somme(w_i observés). La couverture C est la somme des poids observés divisée par la somme totale des poids. Un score 1 avec C = 0,3 ne doit jamais être affiché comme une adéquation établie.
## Règles de décision
Un état bloqué domine le classement ; une donnée critique manquante produit indéterminé ; les autres plantes sont évaluées en fonction du score, de la couverture et des préférences. Les poids sont des choix de conception, pas des coefficients appris ni validés. Pour les relations, ne calculer un bonus qu'à partir d'assertions compatibles avec le contexte ; pour un lien inconnu, retourner une absence de preuve. Éviter le double comptage d'un même mécanisme dans plusieurs critères.
## Calcul reproductible
Poids pH 0,4 ; lumière 0,35 ; eau 0,25. Avec s_pH = 1, s_lumière = 0,6 et eau inconnue, S = (0,4 + 0,21)/0,75 = 0,8133 et C = 0,75. La variante pessimiste attribue 0 à l'inconnu pour un score conservateur 0,61. Ce sont des indices normalisés, pas des probabilités. Le démonstrateur retourne ces trois nombres et les valeurs manquantes.
## Sensibilité
Faire varier les poids et marges dans des intervalles justifiés, comparer les changements de rang. Une plante dont le classement est fragile ne doit pas être présentée comme une option certaine. Les résultats par critère restent accessibles, même si le score global est utilisé pour le tri.
**Exemple :** Un score de 0,95 ne lève jamais une interdiction réglementaire ou un risque alimentaire bloquant identifié.
**Références :** Modèle original illustratif ; S11-12 pour les limites des relations
# 11.11 | Génération automatique de guildes
## Variables de décision
Pour chaque candidat i, x_i vaut 1 si la plante est sélectionnée. L'objectif peut combiner adéquation au site, couverture de fonctions, diversité, coût, eau, travail et pénalités de conflit. Les fonctions sont un ensemble de cibles explicites : strate, production alimentaire, floraison, couvert permanent, etc. Les rôles attribués ne garantissent pas leur réalisation. La diversité des fonctions est distinguée de la diversité taxonomique.
## Contraintes
Somme(a_i x_i) ≤ surface budgétée ; somme(c_i x_i) ≤ budget ; somme(w_i x_i) ≤ eau ; pour chaque fonction obligatoire, au moins une plante éligible. Un conflit avéré peut imposer x_i + x_j ≤ 1. Une interaction dont le sens n'est pas connu ne doit pas être récompensée. L'emprise additive n'est qu'une approximation pour des strates qui peuvent se chevaucher ; le placement spatial doit vérifier le résultat ensuite.
## Recherche exacte et passage à l'échelle
Le démonstrateur énumère les sous-ensembles sur un petit ensemble synthétique, avec résultat déterministe et statut « impossible » si aucune combinaison n'est admissible. À 5 000 candidats, l'énumération de 2^5000 sous-ensembles est irréalisable ; présélectionner les taxons adaptés et utiliser une optimisation entière ou CP-SAT. Les interactions binaires peuvent être linéarisées par y_ij ≤ x_i, y_ij ≤ x_j, y_ij ≥ x_i+x_j-1. Les coefficients CP-SAT sont entiers, donc documenter l'échelle et les arrondis.
## Explication et alternatives
Retourner le meilleur ensemble sous l'objectif donné et les alternatives non dominées lorsque disponibles. Afficher les fonctions absentes, les contraintes actives, les consommations et les sources. Si le système ne trouve pas de solution, ne pas relâcher silencieusement une contrainte de sécurité.
**Exemple :** Candidats synthétiques A à F : le fichier scenario.json contient les budgets et rôles. Le moteur livré calcule et vérifie la combinaison exacte ; aucune espèce réelle n'est conseillée par ce jeu de test.
**Références :** S11-18 ; modèle original
# 11.12 | Optimisation spatiale et géomatique
## Géométries et référentiel de coordonnées
Stocker la géométrie des parcelles, obstacles, zones exclues et objets plantés avec un système de coordonnées déclaré. Les calculs métriques nécessitent un CRS projeté approprié ou une fonction géodésique ; en France métropolitaine, Lambert-93 peut convenir aux calculs usuels, à vérifier selon le projet. Un degré de longitude n'est pas un mètre. Les coordonnées Web et la projection de calcul peuvent différer.
## Emprise et voisinage
Pour deux centres et des rayons r_i, r_j, imposer d_ij ≥ r_i+r_j+m lorsque le chevauchement est interdit. Les rayons adultes varient selon le cultivar, le porte-greffe et la conduite. Un chevauchement de couronne peut être intentionnel entre strates ; une règle distincte gère les circulations, le bâti et l'ombrage. Les polygones exclus doivent être dilatés selon la marge nécessaire à chaque objet.
## Algorithmes
Construire une grille de positions candidates, écarter les positions hors zone, puis résoudre une sélection de positions par contraintes de distance. Pour les grandes surfaces, employer index spatiaux, décomposition en zones et résolution progressive. Le placement livré est un contrôle simple de cercles dans un rectangle avec obstacle circulaire ; il ne remplace ni un solveur de polygones ni un plan de terrain. En production, valider la topologie et utiliser un index GiST pour les filtres spatiaux.
## Vérifications
Contrôler la distance à la limite, aux obstacles et aux autres objets ; distinguer géométrie vide, invalide et hors emprise. Un projet sur pente nécessite également accès, érosion et écoulements, qui ne sont pas résolus par le seul plan horizontal.
**Exemple :** Deux couronnes de rayons 2 m et 1,5 m, marge 0,5 m : distance minimale 4 m. À 3,9 m, le placement échoue ; à 4 m, il passe selon cette règle géométrique.
**Références :** S11-19, S11-18
# 11.13 | Modélisation dynamique du jardin-forêt
## Les états du système
Un jardin-forêt est une structure temporelle. Pour chaque plant, enregistrer année de plantation, âge, état de survie, hauteur, rayon de couronne et production attendue. La géométrie est projetée à plusieurs horizons ; une plantation dense initiale peut nécessiter éclaircie ou taille. Les périodes juvéniles et les années improductives doivent rester visibles dans la simulation.
## Modèle simplifié de croissance
On peut employer une fonction logistique H(t) = Hmax/(1+a exp(-kt)) pour illustrer une croissance saturante, à calibrer sur des mesures. Elle ne modélise pas les accidents, maladies ni changements de conduite. La couronne peut être estimée par une relation allométrique indépendante, mais les coefficients ne sont pas universels. Un calendrier d'entretien modifie l'état selon des interventions explicites.
## Lumière, eau et compétition
La lumière dépend des positions du soleil, de la hauteur, de la densité foliaire et de la saison. Un calcul de l'ombre géométrique est un premier indicateur et non un modèle de rayonnement. Yield-SAFE représente la croissance et la capture de ressources dans des systèmes agroforestiers via un modèle dynamique ; son transfert à des jardins-forêts multi-strates exige de nouvelles données et une validation. Un modèle simple doit signaler ce qu'il omet.
## Validation de trajectoire
Mesurer hauteur et diamètre de couronne à intervalles réguliers, enregistrer taille et mortalité. Calibrer sur une partie des années et évaluer sur d'autres années. Conserver les cohortes perdues dans les statistiques de rendement. Les simulations 5, 10 et 20 ans sont des scénarios, non des garanties.
**Exemple :** Hmax = 6 m, a = 5, k = 0,3/an : hauteur simulée à 5 ans ≈ 2,84 m et à 10 ans ≈ 4,80 m. Paramètres fictifs, non attribués à un taxon.
**Références :** S11-15, S11-17 ; modèle simplifié original
# 11.14 | Rendements, pertes et incertitudes
## Structure du bilan
Le rendement utilisable d'un lot est surface × rendement surfacique × fraction productive × fraction comestible × (1 − pertes). La surface utilisée est nette, sauf indication contraire. Pour les arbres, utiliser nombre de sujets et rendement par sujet. Distinguer masse fraîche, masse sèche et masse transformée ; ne pas additionner des masses de bases différentes. Un rendement annuel moyen ne décrit pas la variabilité interannuelle.
## Scénarios et Monte-Carlo
Définir des hypothèses basses, centrales et hautes avec bornes et provenance. Si des distributions justifiées existent, simuler les rendements et les aléas corrélés : une sécheresse touche plusieurs cultures à la fois. Une simulation avec des distributions arbitraires ne fournit pas des probabilités empiriques. Les corrélations entre pertes, eau et rendement ne doivent pas être ignorées lors du dimensionnement d'une autonomie.
## Modèles mécanistes et empiriques
AquaCrop simule notamment la réponse de cultures herbacées au régime hydrique. Les modèles calibrés sur une culture et un environnement ne se transfèrent pas automatiquement aux plantations complexes. Un modèle statistique peut estimer une réponse à partir de mesures, mais risque de surajuster si les sites et années ne sont pas indépendants. Toujours comparer à un modèle de référence simple.
## Application aux nutriments
Une composition nutritionnelle doit correspondre à la forme comestible et à l'état (cru, cuit, sec). Multiplier le rendement utilisable par la densité énergétique ou protéique dans des unités compatibles ; éviter de compter simultanément la matière première et le produit transformé. Les bilans du tome 10 sont le module aval.
**Exemple :** 120 m² × 2,5 kg/m² × 0,9 × 0,8 × 0,85 = 183,6 kg utilisables. Il s'agit d'une simulation, non d'une prévision de rendement réel.
**Références :** S11-15, S11-16, S11-17
# 11.15 | Optimisation multicritère et scénarios robustes
## Front de Pareto
Un plan A domine B si A est au moins aussi bon sur toutes les dimensions et strictement meilleur sur au moins une, après avoir harmonisé le sens des critères. Les objectifs peuvent inclure production, coût, travail, consommation d'eau, diversité fonctionnelle et incertitude. Il n'existe pas un unique optimum indépendant des préférences et du contexte.
## Approches d'optimisation
Une somme pondérée est simple à expliquer mais sensible à la normalisation et peut manquer des solutions non convexes. Une méthode par contraintes epsilon fixe des plafonds pour les ressources et optimise un objectif principal. Les solutions peuvent être calculées pour plusieurs budgets afin de révéler le coût marginal de la robustesse. Les variables écologiques non compensables restent des contraintes.
## Incertitude et scénarios
Pour plusieurs climats ou trajectoires, maximiser le pire résultat admissible ou minimiser le regret par rapport au meilleur plan de chaque scénario. Une solution robuste peut avoir un rendement nominal inférieur, mais moins de dépendance à un seul climat. Préciser si l'on optimise un minimum, une moyenne pondérée ou une mesure de risque.
## Dimensionnement progressif
Ne pas rechercher immédiatement un plan unique de plantation pour plusieurs hectares. Valider une parcelle pilote, réévaluer les coefficients et élargir progressivement. La décision finale intègre la disponibilité des plants, la capacité de travail et les contraintes administratives non encodées.
**Exemple :** Plan A : 100 kg, 80 h ; B : 90 kg, 60 h ; C : 85 kg, 85 h. A et B sont non dominés, C est dominé par les deux. L'utilisateur doit arbitrer entre rendement et travail.
**Références :** S11-18 ; formulation originale
# 11.16 | Intelligence artificielle et système de recommandation
## Rôles appropriés des modèles
Un modèle de langage peut reformuler une question, identifier des champs à compléter, extraire des assertions candidates ou expliquer une recommandation déterministe. Il ne doit pas constituer une source scientifique autonome. Les embeddings permettent de retrouver des passages pertinents ; une similarité textuelle ne prouve pas une interaction écologique.
## Architecture hybride
Le moteur reçoit un site structuré et des objectifs. Il applique les filtres de sécurité, récupère les données validées, calcule les scores et appelle l'optimiseur. Le module de génération de texte reçoit le résultat et les références autorisées. La réponse finale doit citer les identifiants d'assertions, exprimer les inconnues et ne pas ajouter de nouvelles affirmations chiffrées sans données. Toute extraction automatique reste en brouillon jusqu'à revue.
## Risques et contrôles
Le texte importé peut contenir des instructions malveillantes : le traiter comme donnée non fiable, interdire les effets de bord, valider les outils et arguments côté serveur. Les clés API restent côté serveur. Le modèle ne doit pas décider seul d'un achat, d'une ingestion de plante ou d'une modification irréversible du référentiel. Séparer corpus public, données de terrain privées et journaux.
## Évaluation
Constituer un jeu de questions annotées : résolution taxonomique, citations, incertitudes, contraintes, toxicité, contradiction. Mesurer exactitude des références, taux d'abstention appropriée, erreurs de contraintes et fidélité au résultat du solveur. Comparer à un système sans LLM. Les réponses sans preuve doivent être explicitement refusées ou qualifiées.
**Exemple :** Demande « une guilde pour sol acide et mi-ombre » : le LLM extrait les critères ; les règles calculent les candidats ; le LLM explique la sortie sans inventer des synergies.
**Références :** S11-11, S11-12, S11-20 ; architecture proposée
# 11.17 | API, interopérabilité et contrats
## Ressources et versionnage
Proposer GET /v1/taxa, GET /v1/taxa/{id}, GET /v1/traits, GET /v1/interactions, POST /v1/guilds/solve et GET /v1/runs/{id}. Les listes utilisent pagination stable et filtres documentés ; les retours associent données, métadonnées, version et avertissements. Le calcul asynchrone, si nécessaire, renvoie un identifiant de tâche et un statut. Un endpoint synchrone est suffisant pour un petit prototype.
## Contrats et standards
OpenAPI documente le contrat HTTP ; JSON Schema valide les données structurées. Darwin Core sert à l'échange de concepts de biodiversité, mais ne couvre pas seul toutes les exigences horticoles ; MIAPPE et BrAPI sont utiles pour les expériences et données de sélection. Les exports conservent les identifiants et référentiels d'origine ainsi que les champs propres au projet.
## Erreurs et pagination
Retourner des codes stables : 400 pour entrée mal formée, 422 pour violation métier, 404 pour identifiant absent, 409 pour conflit de version, 429 pour quota. Une absence de guilde admissible est un résultat valide, distinct d'une erreur serveur. Pour une pagination par curseur, ordonner par clé stable et version ; le curseur encode la dernière clé et les paramètres de filtre.
## Exemple de contrat
La requête de solve contient version, site, budgets, fonctions requises et identifiants candidats. Le résultat contient statut, sélection, objectif, utilisation des ressources et limites. L'archive fournit un contrat OpenAPI illustratif et un exécutable local, mais aucun serveur n'est déployé. Les profils et valeurs de démonstration sont synthétiques.
**Exemple :** Si la version de données demandée n'est plus disponible, renvoyer une erreur explicite plutôt que de recalculer silencieusement sur la version courante.
**Références :** S11-03, S11-09, S11-10, S11-20, S11-21
# 11.18 | Architecture applicative Next.js et base relationnelle
## Organisation proposée
Séparer app/(public), app/(workspace), app/api/v1, lib/domain, lib/repositories et lib/scoring. Les composants React présentent des données typées et des explications ; le domaine ne dépend pas du framework. Utiliser des composants serveur pour les fiches et des composants clients pour le design interactif. Les modifications nécessitent un contrôle d'autorisation côté serveur, indépendamment de la visibilité des boutons.
## PostgreSQL, Prisma et PostGIS
Le modèle relationnel représente taxons, noms, traits, mesures, sources, interactions et scénarios. Des index composites accélèrent les lectures par taxon et trait. PostGIS est adapté aux géométries ; vérifier la prise en charge des types et requêtes spatiales par la version de Prisma utilisée. Si nécessaire, gérer les colonnes géométriques dans des migrations SQL et accéder via requêtes paramétrées. Le SQL livré est un modèle SQLite portable de démonstration, pas une migration PostgreSQL validée.
## Cache et calcul
Les fiches publiques peuvent être mises en cache par version de référentiel. Les résultats personnalisés doivent être isolés par projet et autorisations. Un hash de la requête canonique, du référentiel et du moteur identifie un calcul reproductible. Les optimisations volumineuses peuvent être déportées vers un worker ; la durée et les ressources sont plafonnées. Une expiration ne doit pas effacer l'historique scientifique.
## Déploiement
Prévoir environnements séparés, migrations testées, sauvegardes, rollback, secrets, quotas et journalisation. Un endpoint de santé ne révèle aucune clé. Vérifier la restauration d'une sauvegarde et la reproductibilité d'une simulation avant une mise en production.
**Exemple :** Une modification des poids d'un score change la version de règle ou le hash de scénario, même si les taxons et traits sont inchangés.
**Références :** S11-19, S11-21 ; proposition d'architecture
# 11.19 | Sécurité, confidentialité et gouvernance
## Principes
Les données de terrain, coordonnées d'espèces sensibles et informations relatives aux utilisateurs ne doivent pas être publiées par défaut. Séparer espace privé et référentiel public. Appliquer le moindre privilège, authentifier les routes privées, vérifier l'appartenance au projet et limiter les téléchargements. Pour les observations sensibles, masquer ou agréger les coordonnées selon les règles de diffusion pertinentes.
## Licences et audit
Un registre de sources contient les conditions d'utilisation, l'attribution et la version. Un contrôle de publication bloque les données dont les droits de redistribution sont inconnus ou incompatibles. Les sources retirées sont marquées et les dérivations concernées réévaluées. Les obligations exactes de confidentialité et de protection des données nécessitent une analyse juridique propre au produit ; ce volume ne certifie pas la conformité.
## Intégrité opérationnelle
Valider toutes les entrées, utiliser des requêtes paramétrées, limiter les tailles de fichiers, isoler les workers, contrôler les formats importés et empêcher l'exécution de contenu issu des documents. Les imports volumineux et solveurs peuvent provoquer des dénis de service involontaires. Les limites de complexité du démonstrateur évitent les énumérations exponentielles au-delà de 18 candidats.
## Gouvernance scientifique
Séparer rôles contributeur, relecteur et administrateur. Les corrections doivent conserver un journal sans divulguer de secrets. Les données de terrain doivent pouvoir être exportées, corrigées ou retirées selon leurs règles de conservation. Une politique de publication et un registre d'incidents complètent les tests.
**Exemple :** Un jeu sous licence non commerciale ne doit pas être intégré à un export commercial au seul motif qu'un agrégateur le rend accessible.
**Références :** S11-06, S11-11, S11-23
# 11.20 | Validation scientifique et statistique
## De la règle au résultat expérimental
Une règle logicielle peut être correcte sans être biologiquement valide. Tester séparément exactitude des unités, logique de contraintes, performance de prédiction et bénéfice agronomique. La validation d'une guilde exige des données de terrain comparant le système à des témoins, avec répétitions et mesures indépendantes des endpoints (rendement, eau, travail, biodiversité).
## Protocole d'évaluation
Définir population cible, hypothèse, mesures, critères d'exclusion et méthode avant les essais. Randomiser les modalités dans des blocs lorsque possible, contrôler les facteurs confondants et enregistrer les pertes. Pour les modèles prédictifs, séparer entraînement, réglage et test par site et/ou année. La validation aléatoire ligne à ligne peut partager des observations fortement dépendantes entre ensembles et surestimer la performance.
## Métriques
MAE = moyenne des erreurs absolues ; RMSE = racine de la moyenne des erreurs quadratiques. Pour des probabilités calibrées, le score de Brier = moyenne((p_i-y_i)^2). Il ne faut pas utiliser Brier sur un score heuristique de compatibilité qui n'est pas une probabilité. Rapporter des erreurs par culture, zone, horizon et taux de données manquantes, avec une référence simple et des intervalles d'incertitude lorsque justifiés.
## Validation externe
Tester un nouveau site et une année non utilisés pour le réglage. Définir des seuils d'acceptation avant le test, en fonction du coût d'erreur. Un score global favorable ne compense pas une violation de sécurité. Documenter les performances dégradées et le domaine de validité.
**Exemple :** Valeurs observées [10, 12, 8], prédites [9, 15, 8] : MAE = 1,33 ; RMSE ≈ 1,83. Ces mesures fictives testent le calcul uniquement.
**Références :** S11-12, S11-17, S11-22
# 11.21 | Boucle de terrain et apprentissage progressif
## Schéma d'observation
Une observation relie un identifiant de parcelle, un plant ou lot, un taxon/cultivar, un protocole, une date, un opérateur pseudonymisé si nécessaire, une valeur et unité. Les interventions (irrigation, taille, récolte, fertilisation) sont des événements séparés. Les valeurs nulles et les échecs de culture doivent être enregistrés ; les échecs non observés créent un biais de survivants.
## Expérimentation en blocs
Définir plusieurs blocs comparables avec guilde candidate et témoin, randomiser les modalités, mesurer ressources et production. Une parcelle unique ne suffit pas à isoler l'effet du traitement. Les répétitions internes ne remplacent pas des répétitions indépendantes. Les mesures de terrain doivent être adaptées à l'échelle de décision (individu, planche, parcelle, saison).
## Mise à jour des règles
Les résultats bruts sont conservés ; la règle ne change qu'après analyse, justification et revue. Une mise à jour peut réduire une marge, revoir une interaction, ou déclarer un contexte hors domaine. Les anciennes règles restent référencées par les simulations historiques. Une expérience négative est aussi informative qu'une réussite.
## Organisation des retours
L'interface doit permettre d'indiquer une donnée erronée, une espèce mal identifiée ou une recommandation impraticable. Le ticket de correction est lié à une assertion ou règle précise. Les modifications majeures font l'objet d'un rapport de changement et d'un recalcul volontaire des scénarios affectés.
**Exemple :** Le fichier observation-template.csv propose les champs minimaux d'un suivi ; ajouter identifiants de bloc, modalité et protocole afin de distinguer répétitions et mesures successives.
**Références :** S11-09, S11-11, S11-17
# 11.22 | Passage à l'échelle : 5 000 taxons
## Taille des données
Pour N taxons, il existe N(N−1) paires directionnelles distinctes hors auto-relations. À N=5 000, cela représente 24 995 000 paires, soit 12 497 500 paires non directionnelles. Une table dense crée des millions de relations sans preuve. Stocker uniquement les assertions documentées et les états de recherche ; l'absence de ligne signifie inconnu, pas neutre.
## Charge et indexation
Avec 50 définitions de traits et 5 mesures par trait pour chacun des 5 000 taxons, on obtient 1,25 million de mesures si le jeu est complet. Cette valeur est une estimation de cardinalité, pas une prévision de disponibilité. Les index par taxon/trait, source et contexte accélèrent les requêtes. Préparer des vues de fiches agrégées par version et ne charger que les données utiles au calcul.
## Pipeline de livraison
Phase 1 : taxonomie et identifiants, Phase 2 : traits et licences, Phase 3 : relations sourcées et sécurité, Phase 4 : moteur et scénarios, Phase 5 : retours de terrain. Définir des seuils de publication (par exemple zéro relation orpheline, zéro donnée de licence inconnue dans un export public) et un tableau de suivi de complétude. Les 5 000 fiches réelles appartiennent à un travail d'acquisition et de validation distinct, en lien avec le tome 12.
## Performance et coûts
Tester le temps de réponse sous charge, la mémoire du solveur, le volume des imports et les migrations. Un benchmark local du démonstrateur ne prédit pas la performance de production. Utiliser des requêtes paginées, des tâches bornées et une mise en cache des résultats reproductibles. Ne pas annoncer une capacité de production avant des tests représentatifs.
**Exemple :** Si 2 % des paires directionnelles possèdent au moins une assertion, on stocke environ 499 900 paires renseignées ; plusieurs assertions par paire peuvent augmenter le nombre d'arêtes.
**Références :** S11-04, S11-08, S11-18 ; calculs combinatoires


## Annexes

Voir les contrats JSON, schéma SQL, moteur Python, scénarios et résultats dans l’archive.

## Bibliographie
- S11-01 — World Flora Online. [Download data et backbone taxonomique](https://www.worldfloraonline.org/downloadData). Documentation institutionnelle.
- S11-02 — Royal Botanic Gardens, Kew. [Plants of the World Online: About](https://powo.science.kew.org/about). Documentation institutionnelle.
- S11-03 — TDWG. [Darwin Core List of Terms](https://dwc.tdwg.org/list/). Standard.
- S11-04 — GBIF. [API Reference](https://techdocs.gbif.org/en/openapi/). Documentation technique.
- S11-05 — GBIF. [Data quality requirements: Occurrence datasets](https://www.gbif.org/data-quality-requirements-occurrences). Documentation technique.
- S11-06 — GBIF. [Terms of use](https://www.gbif.org/terms). Conditions d'utilisation.
- S11-07 — Kattge et al. (2020). [TRY plant trait database – enhanced coverage and open access](https://doi.org/10.1111/gcb.14904). Article ; notice bibliographique consultée.
- S11-08 — TRY. [Data portal](https://www.try-db.org/TryWeb/Database.php). Documentation institutionnelle.
- S11-09 — MIAPPE. [Minimum Information About a Plant Phenotyping Experiment](https://www.miappe.org/). Standard communautaire.
- S11-10 — BrAPI. [Breeding API](https://brapi.org/). Standard communautaire.
- S11-11 — W3C (2013). [PROV-O: The PROV Ontology](https://www.w3.org/TR/prov-o/). Recommandation.
- S11-12 — Blanchet, Cazelles et Gravel (2020). [Co-occurrence is not evidence of ecological interactions](https://doi.org/10.1111/ele.13525). Article ; résumé consulté.
- S11-13 — ISRIC. [SoilGrids – Global gridded soil information](https://isric.org/explore/soilgrids/). Documentation institutionnelle.
- S11-14 — Copernicus Climate Data Store. [ERA5-Land hourly data](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-land). Documentation institutionnelle.
- S11-15 — van der Werf et al. (2007). [Yield-SAFE: a parameter-sparse process-based dynamic model](https://www.sciencedirect.com/science/article/abs/pii/S092585740600231X). Article ; résumé consulté.
- S11-16 — FAO. [AquaCrop – The FAO Crop Water Productivity Model](https://www.fao.org/aquacrop/en/). Documentation institutionnelle.
- S11-17 — Roberts et al. (2017). [Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure](https://doi.org/10.1111/ecog.02881). Article ; résumé consulté.
- S11-18 — Google OR-Tools. [CP-SAT Solver](https://developers.google.com/optimization/cp/cp_solver/). Documentation technique.
- S11-19 — PostGIS. [ST_Intersects](https://postgis.net/docs/ST_Intersects.html). Documentation technique.
- S11-20 — JSON Schema. [Draft 2020-12](https://json-schema.org/draft/2020-12). Spécification.
- S11-21 — OpenAPI Initiative. [OpenAPI Specification](https://spec.openapis.org/oas/). Spécification.
- S11-22 — scikit-learn. [Metrics and scoring: quantifying the quality of predictions](https://scikit-learn.org/stable/modules/model_evaluation.html). Documentation technique.
- S11-23 — GBIF. [Quick guide to publishing data](https://www.gbif.org/publishing-data). Documentation institutionnelle.
- S11-24 — GBIF. [API Downloads](https://techdocs.gbif.org/en/data-use/api-downloads). Documentation technique.