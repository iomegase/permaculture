# Tome 13 — La Ferme des Amandèches
## 13.01 — Synthèse décisionnelle
Le projet concerne un ensemble foncier d'environ 13 ha à Champs-sur-Tarentaine-Marchal, dans le Cantal, acquis selon les informations communiquées par les porteurs du projet. Il associe restauration d'un ancien corps de ferme, maraîchage sur sol vivant (MSV), verger diversifié, autonomie alimentaire, petit élevage, transformation et éventuellement accueil agrotouristique. Le site doit être traité comme un système à flux limités : eau, capacité de travail, fertilité et trésorerie déterminent les surfaces réellement exploitables. Le foncier disponible ne constitue pas un rendement garanti.

La stratégie proposée est une installation réversible par étapes : sécuriser le bâti et l'eau ; caractériser le sol et les habitats ; mettre en production un îlot de 3 000 m² ; mesurer ses performances ; développer les pérennes puis l'élevage ; ouvrir un atelier de transformation seulement après validation technique et sanitaire. La diversification touristique reste une branche conditionnelle, indépendante du scénario économique de base. La demande de 3 ha agricoles est un périmètre brut, non un objectif de 3 ha de planches cultivées.

|Priorité|Décision avant engagement|
|---|---|
|P0 — sécurité|Diagnostic structure, habitabilité légale, accès, eau potable et ANC.|
|P0 — eau|Mesurer les ressources en saison sèche ; dimensionner le stockage à partir du débit exploitable.|
|P0 — milieux|Délimiter la zone humide, les habitats sensibles et les restrictions de défrichement.|
|P1 — production|Lancer un pilote de 3 000 m² seulement si eau, travail et débouchés sont sécurisés.|
|P2 — diversification|Valider OAP, zonage, autorisations, financement et capacité de travail avant les HLL.|

Les chiffres de ce tome sont des hypothèses modifiables sauf indication explicite. Une donnée de dossier n'est pas une mesure de terrain. Le document est un avant-projet de conception, pas un plan d'exécution ou un dossier réglementaire opposable.

## 13.02 — Inventaire initial et statut des données
Les données historiques du projet indiquent environ 3 ha à vocation agricole, 3 ha boisés et 7 ha de landes ou milieux ouverts. Le prix d'acquisition communiqué est de 46 000 € hors frais pour l'ensemble. Le bâti comprend une maison d'environ 100 m², une grange-étable de 200 m² et un four à pain d'environ 20 m². Des compteurs d'eau et d'électricité sont signalés, mais leur service effectif, leur capacité et leur conformité restent à vérifier. L'altitude de travail de 400 m provient d'une correction du porteur de projet ; ce n'est pas un relevé GNSS.

Deux sources et un puits sont signalés. Au moins une émergence a tari à l'automne 2026 ; les observations de viabilité antérieures ne valent donc pas assurance estivale. La qualité de l'eau, les droits de prélèvement, le débit d'étiage et la connexion hydraulique entre les points sont inconnus. La zone humide de 0F0114 est mentionnée dans le dossier PLUi mais sa surface réelle n'est pas établie.

|Donnée|Statut|Action|
|---|---|---|
|13 ha, répartition 3/3/7|Déclarée, arrondie|Acte, SIG, contrôle géomètre|
|Bâtiments et four|Déclarés|Relevé et diagnostic structure|
|400 m|Déclaré|IGN + contrôle terrain|
|2 sources + puits|Déclaré|Jaugeage et étude hydrogéologique|
|Zone humide 0F0114|Signalée|Délimitation pédologique/floristique|
|Sol, exposition, pente|Non mesurés|Campagne initiale avant travaux|

Références : dossier PLUi du projet [P01-P02], rapport officiel [R01]. Renvois : tomes 1 et 4.

## 13.03 — Parcellaire, surfaces et cohérence foncière
Le dossier identifie quatre parcelles agricoles : 0F0113, 0F0114, AH0078 et AH0079. Les deux dernières représentent respectivement 5 590 et 11 955 m² selon les extraits communiqués. Les surfaces individuelles de 0F0113 et 0F0114 ne sont pas établies ici. Les parcelles de milieu naturel citées comprennent 0F0063, 0065, 0066, 0067, 0069, 0070, 0071, 0072, 0073, 0074, 0085 et 0112. Le préfixe 0F doit être contrôlé sur les identifiants cadastraux officiels ; le dossier utilise parfois OF.

|Parcelle|Surface déclarée (m²)|Rôle / contrainte|
|---|---:|---|
|AH0078|5 590|Agricole, aptitude à mesurer|
|AH0079|11 955|Agricole, aptitude à mesurer|
|0F0113|ND|Corps de ferme, accès et services|
|0F0114|ND|Cultures potentielles hors zone humide|
|0F0074|41 500|Landes/milieux ouverts ; 5 000 m² demandés en STECAL|
|0F0063/65/66/67/69/70/71/72/73|50 910*|Autres milieux ; contrôle parcellaire|
|0F0085 et 0F0112|ND|Inventaire complémentaire|

*Somme des neuf surfaces déclarées : 5 600 + 5 870 + 7 420 + 400 + 6 450 + 1 010 + 5 430 + 5 960 + 12 770 = 50 910 m². La valeur de cette somme est recalculée dans le registre parcellaire ; vérifier les documents d'origine. Le cadastre n'est pas un bornage ni un inventaire de l'occupation du sol. Le STECAL demandé est inclus dans la parcelle 0F0074, jamais ajouté à la superficie totale.

Avant travaux, importer les polygones officiels et le relevé des limites dans QGIS ou PostGIS (Lambert-93, EPSG:2154), dissoudre les recouvrements et calculer les surfaces géométriques. Conserver les surfaces cadastrales séparément des surfaces SIG. Superposer zonage opposable, servitudes, habitats, pente, accès, réseaux et zone humide. Ne jamais déduire une surface exploitable de la seule couleur d'une carte. [R04, P01]

## 13.04 — Urbanisme : PLUi, STECAL et OAP
L'enquête publique du PLUi de Sumène Artense s'est déroulée du 31 août au 2 octobre 2026. Le rapport du commissaire enquêteur, publié le 16 novembre, identifie la demande YDE/7 (doublon CHA/14) aux pages imprimées 33-34. La collectivité y exprime une volonté d'adapter le document d'urbanisme au projet et annonce l'établissement d'une OAP sectorielle afin de préserver les qualités écologiques et paysagères. Cette réponse est un élément favorable documenté ; elle ne vaut ni adoption du STECAL ni autorisation de travaux. La page officielle, mise à jour le 23 novembre, annonçait une adoption envisagée en décembre 2026. L'état opposable et la décision CDPENAF ne sont pas confirmés dans cette édition. [R01-R03]

Le rapport emploie Al (lettre L minuscule), et Np, non Ai. Le zonage exact sur chaque parcelle, le classement final du secteur 0F0074, les orientations de l'OAP et les prescriptions doivent être vérifiés sur les plans approuvés. Le dossier initial évoque quatre unités de 20 m², huit personnes, 5 000 m² de périmètre demandé. La variante technique de 28 m² (7 × 4 m) et 4 m au faîtage ne correspond pas au programme initial : 112 m² cumulés contre 80 m², soit +40 %. La hauteur de 4 m est une hypothèse de projet, pas une règle opposable démontrée.

|Jalon|Pièce à obtenir|
|---|---|
|G1|Délibération d'approbation et date d'entrée en vigueur du PLUi|
|G2|Règlement graphique/écrit, OAP sectorielle, avis CDPENAF et prescriptions|
|G3|CU opérationnel puis autorisations adaptées à la rénovation, aux serres et aux HLL|
|G4|Accord SPANC, accès secours, eau potable, réseaux et conditions d'accueil|

L'article L151-13 encadre la délimitation des STECAL. La qualification HLL vise un usage temporaire ou saisonnier de loisirs (R111-37 et suivants) : une unité utilisée comme habitation permanente ne peut être présumée autorisée en tant que HLL. Aucun hébergement en exploitation, même démontable, avant autorisations. [R08-R09]

## 13.05 — Climat et secteurs de conception
La commune est située dans un territoire de reliefs variés et de vallées encaissées. Le rapport territorial mentionne des substrats de micaschistes et gneiss notamment autour de Champs, sans établir la géologie de chaque parcelle. [R01, p. 2] À l'échelle de la ferme, le microclimat est plus important que l'altitude moyenne communale : les fonds peuvent concentrer l'air froid, les crêtes accélérer les vents, les versants ensoleillés dessécher les sols. Ne pas appliquer une classe de rusticité sans connaître les minima absolus, la durée de gel et les dates de dernier gel.

Collecter au moins une année de mesures locales : thermomètres à abri normalisé en zone ouverte et bas de pente, pluviomètre, hygromètre, anémomètre si possible ; noter événements de gel, grêle et canicule. Récupérer les normales 1991-2020 et les séries quotidiennes de stations comparables de Météo-France, choisir selon distance et altitude et tester les écarts. [R05] La référence ET0 sera obtenue à partir de variables météorologiques adéquates ; ne pas assimiler précipitation annuelle et eau disponible l'été.

|Secteur à cartographier|Effet|Décision|
|---|---|---|
|Pente et exposition|Rayonnement, ruissellement|Orientation des planches après mesures|
|Couloirs de vent|Dessiccation, dégâts|Haies poreuses, pas d'écran plein|
|Poches de gel|Floraison, levée|Éviter fruitiers précoces et serres mal placées|
|Ensoleillement d'hiver|Énergie, confort|Tester ombres avant implantation|
|Accès et incendie|Sécurité, logistique|Maintenir accès des secours et zones tampons|

Les valeurs climatiques locales ne sont pas inventées ; la série mesurée fait partie des données à acquérir. Voir tome 4. Le fichier observations-climat.csv permet une saisie quotidienne.

## 13.06 — Topographie, drainage et zones humides
Construire un modèle numérique de terrain à partir du RGE ALTI de l'IGN et de relevés complémentaires. L'altimétrie de détail est requise pour positionner les réseaux gravitaires et évaluer les terrassements. Pour chaque cellule, calculer pente = 100 × dénivelé/distance horizontale en pourcentage, direction et accumulation d'écoulement. Exemple : 3 m de différence sur 20 m représentent 15 %. Ce n'est pas une mesure du site. La précision d'un MNT est insuffisante pour décider seule d'une pente d'assainissement.

Le secteur humide de 0F0114 doit être préservé. Faire réaliser une délimitation au regard des critères réglementaires relatifs au sol et à la végétation, et identifier l'aire d'alimentation hydrique. [R06] Ne pas drainer, remblayer, creuser des mares, planter pour assécher ni convertir ce secteur en pâturage intensif. Le contour écologique, non seulement cadastral, doit guider une marge de protection. L'exemple de 3 000 m² exclu du budget foncier n'est pas un contour cartographique et peut être sous-estimé.

Conserver le fonctionnement naturel des écoulements, éviter les fossés et baissières sans étude de stabilité des pentes et bilan aval. Avant tout ouvrage : vérifier police de l'eau, protections locales, débordements, zones inondables, stabilité, capacité de vidange et risque de saturation. La cartographie Géorisques aide à repérer les risques, mais ne se substitue pas aux investigations spécifiques. [R07]

|Livrable|Résolution / contrôle|
|---|---|
|Carte pente, aspect, écoulements|MNT, validation par marches après pluies|
|Inventaire zones humides|Expert terrain, relevés géoréférencés|
|Profil des réseaux|Nivellement précis et étude des points hauts/bas|
|Zones d'exclusion|Polygones vérifiés, aucune implantation intrusive|

## 13.07 — Diagnostic pédologique et fertilité
Échantillonner séparément les unités homogènes : ancien pré, parcelle de cultures, lisière, lande, zone humide (expert), ancien bâti. Ne pas mélanger zones à historique différent. Pour chaque unité cultivable, prélever par exemple 15 à 20 carottes réparties sur une trajectoire en évitant les anomalies localisées, constituer un composite à profondeur constante (0-20 cm), et prélever séparément 20-40 cm si pertinent. Documenter date, humidité et culture précédente. Réserver des points permanents pour suivi pluriannuel.

|Analyse|Usage|
|---|---|
|Texture, cailloux, profondeur|Réserve utile, choix des outils, stockage eau|
|pH eau, pH KCl, calcaire|Adaptation des plantes, correction seulement si justifiée|
|C organique, N total, C/N|Stock de carbone, disponibilité à interpréter|
|P assimilable (méthode), K, Mg, CEC|Bilan fertilisation, risque d'excès|
|Densité apparente, infiltration|Structure, tassement, ruissellement|
|Métaux et polluants si historique à risque|Sécurité alimentaire, zonage d'usage|

Exemple de stock : un sol fictif à 2 % C, densité apparente 1,2 t/m³, profondeur 0,20 m, sans cailloux contient 48 t C/ha. Formule = fraction C × densité × profondeur × 10 000 × (1 − fraction volumique de cailloux). Comparer stocks sur masse de sol équivalente si densité change. Les couverts peuvent améliorer le carbone moyen dans des études comparatives, mais les taux publiés ne sont pas des prédictions pour les Amandèches. [R15] Ne pas apporter chaux, compost ou cendres avant analyse. Voir tome 2.

## 13.08 — Zonage fonctionnel des 13 hectares
La conception en zones correspond aux fréquences d'intervention et non au zonage réglementaire. Z0 : bâtiment et services ; Z1 : potager, serre/pépinière et lavage ; Z2 : maraîchage, petits fruits, PPAM ; Z3 : verger et prairies accessibles ; Z4 : bois et landes gérés extensivement si permis ; Z5 : milieux à préserver. Les flux quotidiens doivent minimiser le portage des récoltes et éviter la circulation du public au travers des zones animales et alimentaires.

Proposition de budget foncier sur 30 000 m² bruts agricoles : 3 000 m² zone humide provisoire, 3 000 m² emprises/chemins/services, 9 000 m² maraîchage marchand, 2 000 m² PPAM, 2 000 m² petits fruits, 2 500 m² autonomie humaine, 3 500 m² jardin-forêt/verger, 500 m² fourrage cultivé, 4 500 m² rotation/réserve. La somme vaut 30 000 m². Les 3 ha de bois et 7 ha de landes restent en dehors de ce budget. L'îlot touristique éventuel de 5 000 m² est inclus dans les landes, sous réserve de zonage et d'habitat réels. Il ne faut pas soustraire la zone humide deux fois ni considérer les 7 ha comme pâture disponible.

Le plan fonctionnel (annexe A) représente des relations de proximité et non des coordonnées. La localisation d'un secteur de culture sur AH0078 ou AH0079, plutôt que 0F0114, dépendra des résultats pédologiques, hydriques et de l'accès. Les surfaces non affectées à la production sont une réserve d'adaptation et un outil pour maintenir la rotation, pas une obligation de mise en culture ultérieure.

## 13.09 — Ressources en eau et captage
L'existence de deux sources et d'un puits ne prouve pas l'addition de trois débits. L'année 2026 a déjà montré au moins un tarissement. Installer un suivi des émergences avec mesures répétées et noter les périodes sèches, pluies et interventions. Pour un point concentré et accessible, mesurer le volume d'un récipient et le temps de remplissage : Q = V/t. Par exemple 10 L en 100 s donnent 0,10 L/s = 8,64 m³/j si le débit est constant. Refaire trois mesures et conserver médiane et dispersion. Débit naturel et débit autorisé/exploitable sont distincts.

Avant curage, modification de drains, regards ou pompage : étude hydrogéologique, analyse des droits de prélèvement et de l'aval, examen des travaux au titre de l'eau et des zones humides. Un captage ne crée pas une recharge. Vérifier la connexion du puits avec les sources ; le débit durable d'un puits demande essai de pompage et récupération sous contrôle professionnel. Ne pas creuser seul dans un ouvrage instable ni pénétrer un espace confiné.

Séparer les réseaux eau potable, irrigation et pluie ; prévoir dispositifs de protection contre retours d'eau. Les compteurs existants doivent être contrôlés. L'eau de source non analysée ne peut être supposée potable ; l'accueil du public et la conserverie exigent une eau répondant aux usages sanitaires, à valider avec les services compétents. La priorité lors d'une pénurie est sécurité humaine, abreuvement, puis cultures à forte valeur et plantations jeunes.

|Fréquence|Mesure|
|---|---|
|Hebdomadaire (été), mensuelle sinon|Débit source, niveau puits, volume réserve|
|Après épisode sec|Étiage, reprise, qualité visuelle, fuites|
|Avant investissement|Débit exploitable durable, analyse qualité, droits|

## 13.10 — Irrigation : dimensionnement et stress hydrique
Le bilan simplifié est V = A × I / (1 000 × η), avec A en m², I besoin net en mm/j après pluie efficace et contribution du sol, η efficacité globale. Utiliser FAO-56 pour ETc = Kc × ET0, puis un bilan du stock racinaire ; Kc dépend de la culture et du stade. [R10] Le modèle de stress prend η = 0,85, besoin net de 2 à 4 mm/j, débit disponible nul (source tarie), 48 m³ utiles et 20 jours secs. Les valeurs sont des hypothèses, non un besoin mesuré.

À 3 000 m² et 3 mm/j, il faut 10,59 m³/j : les 48 m³ durent 4,53 jours si pleins. À 15 000 m², 52,94 m³/j : 48 m³ couvrent 0,91 jour. Le besoin de 20 jours atteint 1 058,8 m³ sans apport. Si un débit exploitable de 0,2 L/s était établi, il fournirait 17,28 m³/j, laissant 35,66 m³/j à couvrir sur 1,5 ha. Une réserve saisonnière importante n'est pas automatiquement réalisable ni autorisée. Le modèle permet de déterminer une surface irrigable fiable plutôt que d'imposer une cuve.

|Surface|2 mm/j|3 mm/j|4 mm/j|
|---|---:|---:|---:|
|3 000 m²|7,06|10,59|14,12|
|7 500 m²|17,65|26,47|35,29|
|15 000 m²|35,29|52,94|70,59|

Volumes en m³/j. 4 × 12 000 L = 48 m³ nominaux ; volume utile réel inférieur selon fonds, garde et niveau minimal. Ne pas prévoir simultanément toutes les cultures en pointe sans modèle de rotation. Installer compteurs par bloc, filtration, régulation, contrôle d'uniformité ; observer humidité racinaire. Tester d'abord goutte-à-goutte, ombrage temporaire et cultures moins exigeantes. Voir annexe B.

## 13.11 — Collecte pluviale, hydraulique et énergie de pompage
Pour une toiture de surface projetée horizontale 300 m² (hypothèse à confirmer), 1 000 mm/an et un coefficient global 0,8, le volume annuel théorique est 240 m³. Ce chiffre ne garantit aucun débit en août. Sur un mois sec de 20 mm, le même toit ne donne que 4,8 m³. La simulation mensuelle doit utiliser les pluies réelles et un stock borné, avec débordements et pénuries ; la capacité de stockage ne s'additionne pas aux apports.

Dimensionnement de pompage : la hauteur manométrique totale H inclut dénivelé statique, pertes de charge linéaires/singulières et pression résiduelle. L'énergie hydraulique minimale est ρgVH. Pour 10 m³/j à 25 m de HMT et rendement électromécanique global 50 %, E = 1000 × 9,81 × 10 × 25 /(3,6×10⁶ × 0,50) = 1,36 kWh/j. Cela ne spécifie pas la puissance, qui dépend du débit instantané et de la durée. Pour 2 m³/h, la puissance électrique théorique est environ 0,27 kW au même rendement. Sélectionner la pompe par courbe réelle et conditions de fonctionnement, non par puissance nominale seule.

|Équipement|Contrôle avant achat|
|---|---|
|Cuves et raccordement|Volume utile, fondation, gel, trop-plein sûr, accès maintenance|
|Collecte toiture|Surfaces, matériaux, filtration, séparation eau potable|
|Pompe|Débit/HMT mesurés, protections manque d'eau, courant de démarrage|
|Distribution|Pertes de charge, diamètres par tronçon, sectorisation|

Le réseau doit permettre la vidange hivernale, éviter les connexions croisées et maintenir des voies de circulation sûres. Les ouvrages de retenue, de prélèvement et de rejet exigent une vérification réglementaire spécifique. La collecte pluviale et le pompage sont traités comme deux postes distincts de bilan hydrique.

## 13.12 — Maraîchage sur sol vivant : îlot pilote
Proposition de 3 000 m² bruts : 2 160 m² de planches, 540 m² d'allées principales/secondaires, 300 m² de pépinière, stockage mobile et manœuvre. Un modèle de 36 planches de 1,20 × 50 m donne 2 160 m² nets. Ce n'est pas un plan géométrique de parcelle : 50 m de longueur suppose une pente, un réseau et une logistique compatibles. Des planches plus courtes peuvent être préférables. Les 3 000 m² incluent allées ; les rendements et prix par m² doivent donc préciser leur dénominateur.

Installer d'abord une zone de 600 m² test (10 planches de 1,20 × 50 m), avec deux modalités de couverture comparables, avant généralisation. Prévoir faux-semis ou occultation selon état initial, sans retourner systématiquement les horizons. Le MSV ne dispense ni du contrôle de la compaction ni de l'analyse du bilan nutritif. L'apport de matière organique en surface peut améliorer certaines fonctions ; un excès de compost peut surcharger en P, sels et contaminants. [R14-R15]

|Groupe|Nombre de planches (hyp.)|Surface nette|
|---|---:|---:|
|Solanacées et cucurbitacées|8|480 m²|
|Racines et alliacées|8|480 m²|
|Brassicacées et légumineuses|7|420 m²|
|Feuilles et succession courte|8|480 m²|
|Couverts, essais, fleurs|5|300 m²|

Suivre temps de plantation, irrigation, désherbage, récolte, tri et vente. Les rotations doivent être établies par familles botaniques et contraintes sanitaires, pas par une séquence rigide universelle. En cas de manque d'eau, réduire d'abord la surface productive, plutôt que surinvestir en intrants.

## 13.13 — Fertilité, couverts et bilan des matières
Les flux d'azote, phosphore et potassium doivent être suivis indépendamment. Les légumineuses fixent du N en symbiose dans certaines conditions, mais le N exporté avec les récoltes n'est plus disponible sur la parcelle. Les espèces à racines profondes peuvent redistribuer des éléments ; elles ne créent pas P et K. Les branches et pailles riches en carbone peuvent immobiliser temporairement une partie de l'azote lorsqu'elles sont incorporées ; l'effet diffère avec application en surface et maturité des matériaux.

Exemple pour 2 160 m² de planches : un apport fictif de 2 kg de compost frais/m² = 4,32 t frais. Si MS = 50 % et N total = 1,5 % de la MS, cela représente 32,4 kg N total, non 32,4 kg immédiatement disponibles. À 10 % de minéralisation nette la première année (hypothèse), 3,24 kg N seraient disponibles hors pertes. Le bilan doit inclure P, K, N minéral du sol, précédent cultural et rendement. Aucune dose prescrite sans analyse.

|Couvert candidat|Fonction possible|Limite|
|---|---|---|
|Seigle + vesce|Couverture hivernale, biomasse|Date destruction, concurrence eau|
|Trèfle blanc|Couverture pérenne, fixation N|Concurrence, difficile en planche annuelle|
|Phacélie|Floraison, couverture|Froid, gestion avant graines|
|Sarrasin|Couverture estivale rapide|Sensible au gel, demande d'eau|

Comparer blocs avec témoins, noter biomasse sèche et durée de couverture, observer infiltration. La méta-analyse de Poeplau et Don confirme un effet moyen des couverts sur le carbone du sol ; la réponse locale dépend du sol et de la conduite. [R15] Prévoir un stockage des matières organiques hors écoulements sensibles.

## 13.14 — Jardin-forêt et verger de production
La surface de 3 500 m² proposée correspond à un système pilote agroforestier, non à une plantation uniforme. Démarrer par 600 à 1 000 m² hors poches de gel, sol hydromorphe et accès. Les arbres fruitiers présents sont déclarés non exploitables dans le dossier, mais conserver ceux présentant un intérêt écologique après diagnostic de sécurité ; ne pas compter leur production dans le budget. Choisir les porte-greffes selon profondeur, pH, drainage, vigueur et contraintes de récolte.

Une grille illustrative de 8 × 8 m représente 64 m² par arbre de canopée ; 3 500/64 ≈ 54 positions théoriques avant chemins, clairières, marge et irrégularité. Le nombre réel pourrait être beaucoup plus faible. Ne pas combiner cette densité avec des arbres adultes de couronne supérieure à 8 m sans gérer la fermeture. Dans une première tranche de 800 m², huit arbres à large espacement et des bandes arbustives amovibles constituent une hypothèse d'essai.

|Strate|Candidats|Conditions de sélection|
|---|---|---|
|Canopée|Châtaignier, pommier, poirier|Sol, porte-greffe, pollinisation, espace|
|Sous-étage|Noisetier, néflier|Lumière réelle, accès récolte|
|Arbustes|Cassis, groseille, framboise|Humidité, maladies, propagation|
|Herbacées|Ciboulette, achillée, souci|Fonctions à mesurer, compétition|
|Couverture|Fraisier des bois, trèfle selon site|Lumière, eau, contrôle propagation|

Tester au moins deux cultivars compatibles en floraison lorsque la pollinisation croisée est requise. Protéger les jeunes arbres des cervidés et animaux domestiques. Mesurer survie, diamètre, couverture, rendement utile et heures ; aucun rendement adulte ne doit être compté avant mesure. Voir tomes 5, 6, 12.

## 13.15 — Guildes végétales : trois prototypes testables
La guilde est une hypothèse d'organisation de plantes à fonctions complémentaires, non une liste de couples validés. Les données du tome 12 servent à filtrer les espèces candidates ; les champs inconnus n'autorisent aucune déduction positive. Les essais associent un noyau d'arbre, un témoin et un suivi des effets. Les résultats d'études de diversification montrent des gains moyens de services écosystémiques, pas une synergie garantie de chaque combinaison. [R16]

|Prototype|Composition indicative|Contrôle indispensable|
|---|---|---|
|G1 — pommier|Pommier + cassis en périphérie éclairée + ciboulette + fraisiers + bande florale|Pollinisation compatible, eau, concurrence racinaire|
|G2 — châtaignier|Châtaignier + bordure de myrtille si sol réellement acide + trèfle sur lisière lumineuse|pH, drainage, chancre, encre, ombrage à maturité|
|G3 — bouleaux existants|Bouleaux conservés + fraisier des bois ou autres couvre-sol adaptés après diagnostic + clairière d'arbustes selon lumière|Racines superficielles, déficit hydrique, ne pas abattre sans étude|

Pour G1, laisser une zone d'entretien autour du tronc ; placer les arbustes hors de l'espace de manœuvre. Pour G2, ne pas forcer une myrtille en sol inadapté ; pas d'apport acidifiant massif. Pour G3, faire une comparaison sous couvert et en bordure, sans prétendre que le bouleau facilite automatiquement les espèces. La fertilité du sol est mesurée indépendamment de la présence de plantes dites accumulatrices.

Protocole : répartir des unités indépendantes comparables, idéalement randomisées, avec et sans sous-étage ; mesurer survie et croissance sur plusieurs saisons. Le nombre de répétitions est fixé après estimation de variabilité. Pour un seul arbre, le résultat reste une observation, pas une preuve généralisable. Les relations orientées du tome 11 ne sont enregistrées comme documentées que si la source précise l'espèce, le mécanisme et le contexte.

## 13.16 — Petits fruits, PPAM et pépinière
Affectation cible indicative : 2 000 m² de petits fruits et 2 000 m² PPAM après validation du marché et de l'eau. Démarrer par trois blocs de 100 m² pour comparer cassis/groseille, framboise et aromatiques vivaces, avec emplacement ensoleillé adapté aux besoins de chaque espèce. Les myrtilles ne sont candidates que si sol acide, eau adaptée et drainage confirmés. Les framboisiers peuvent s'étendre par drageons ; installer un contrôle spatial.

Pour les PPAM, distinguer herbe fraîche, matière sèche et huile essentielle : procédés et prix ne sont pas comparables. Sur 100 kg frais à 20 % de matière sèche, une perte de 10 % de cette MS et une humidité finale de 10 % donnent 20 kg de produit sec commercialisable (18 kg MS / 0,90). Mesurer réellement matière sèche et humidité ; respecter les critères microbiologiques et de qualité acheteur. Ne pas présumer que des usages médicinaux traditionnels autorisent des allégations santé ou une vente sans contraintes.

|Atelier|Pilotage|
|---|---|
|Petits fruits|kg marchands/m², pertes, temps de cueillette, stockage frais|
|PPAM|kg MS, rendement de séchage, qualité, débouché contractualisé|
|Pépinière|Lot, origine, germination, taux de reprise, pertes|

Conserver traçabilité des plants, statut sanitaire, droits variétaux et obligations de commercialisation. Choisir une pépinière extérieure de démarrage et un tunnel seulement après vérification urbanistique. Les semences et plants vendus ne doivent pas être confondus avec une banque de semences interne. Voir tome 9.

## 13.17 — Autonomie alimentaire de deux adultes
Un panier végétal illustratif de 2 500 m² reprend la proposition historique : pommes de terre, seigle, épeautre, avoine, sarrasin, légumineuses, légumes, tournesol et rotation. Les rendements et densités nutritionnelles utilisés sont hypothétiques et arrondis ; ils doivent être remplacés par des données Ciqual pour les formes réellement consommées et par les récoltes mesurées. [R17] Les masses après pertes sont calculées par produit ; les grains vêtus sont décortiqués, le tournesol est compté comme huile extraite, pas comme huile plus graines.

La référence de simulation est 2 200 kcal/j/adulte, soit 1 606 000 kcal/an pour deux personnes. Ce n'est pas une prescription nutritionnelle. Le modèle totalise 1 308 270 kcal/an, environ 81,5 % du repère, et environ 43,8 kg de protéines brutes et 20,5 kg de lipides (voir annexe C pour valeurs recalculées). En cas de baisse de 25 % des rendements, la couverture énergétique tombe à environ 61 %. La diversification des protéines, la digestibilité, les acides gras essentiels et les micronutriments (B12, iode, calcium, fer notamment) restent à évaluer.

Ne pas supposer que la production animale fournit du lait ou de la viande : le projet de deux chèvres, deux moutons et deux ânes ne spécifie pas le statut reproductif, les races ni l'orientation. Aucun rendement laitier n'est inclus. Prévoir une réserve monétaire pour acheter aliments manquants, sel iodé si approprié et produits non cultivables localement. Un stock annuel ne garantit pas la disponibilité mensuelle : distinguer pommes de terre stockables, feuilles périssables, céréales sèches, légumineuses et matières grasses. Rotation et stock semencier ne sont pas consommés.

## 13.18 — Animaux : dimensionnement du fourrage
Projet déclaré : deux chèvres, deux moutons et deux ânes. Besoins hypothétiques en matière sèche (MS) : 2,2 kg/j/chèvre, 1,5 kg/j/mouton et 3 kg/j/âne, pour animaux adultes à adapter au poids, à l'état physiologique et à la qualité du fourrage. Pour un âne de 200 kg, l'IFCE situe l'ingestion de MS dans une plage de 2,6 à 3,4 kg/j ; ce repère ne constitue pas une ration individuelle. [R18]

|Espèce|Effectif|MS annuelle|
|---|---:|---:|
|Chèvres|2|1 606 kg|
|Moutons|2|1 095 kg|
|Ânes|2|2 190 kg|
|Total consommé|6|4 891 kg|
|Objectif +20 %|—|5 869,2 kg|

Avec rendement de prairie fictif 4 t MS/ha et fraction utilisable 0,65, 2,26 ha productifs sont requis. À 2,5 t et 0,65, 3,61 ha. À 5,5 t et 0,8, 1,33 ha. Les landes à genêts ne sont pas équivalentes à une prairie productive ; le fourrage doit être mesuré, sa qualité analysée et la présence de plantes toxiques contrôlée. Les 500 m² de fourrages cultivés ne sont pas comptés comme substitut suffisant à ce besoin. La stratégie est de contractualiser une réserve de foin avant acquisition animale, puis de substituer progressivement la production locale. Prévoir un stockage sec ventilé et séparer les minéraux des ovins de ceux des caprins. L'âne nécessite un fourrage peu énergétique et contrôle de l'état corporel. Consulter vétérinaire et nutritionniste. [R18-R19]

## 13.19 — Pâturage, clôtures et santé
Déterminer les surfaces réellement pâturables après inventaire écologique, accès à l'eau, pente, zones d'érosion et protections. L'exemple de 2,3 ha productifs n'est pas une autorisation de convertir les landes. Pour dimensionner un paddock : A (ha) = demande de MS du troupeau (kg/j) × jours / [biomasse consommable (kg MS/ha)]. À 13,4 kg/j et 3 jours, une biomasse consommable de 600 kg MS/ha donne 0,067 ha = 670 m². L'exemple agrège les espèces uniquement pour illustrer le calcul ; les ânes, chèvres et moutons peuvent devoir être séparés selon ration, comportement et santé.

La durée de repos dépend de la vitesse de repousse, du climat et de la hauteur résiduelle. Ne pas imposer un nombre fixe de jours sans observation. Utiliser mesures avant/après pâturage, ajuster la charge et maintenir une parcelle de retrait en période humide. Pas de pâturage dans les milieux sensibles sans avis compétent. Prévoir clôtures adaptées, abris secs, aire de soin, points d'eau sûrs, stockage du foin séparé des sources de feu, et plan de remplacement en cas d'absence.

Avant arrivée : vétérinaire référent, identification et démarches applicables auprès des organismes compétents (EDE pour ovins/caprins, IFCE pour équidés), plan sanitaire, quarantaine adaptée, gestion des parasites et protection contre chiens errants/prédateurs. [R19-R20] Les visiteurs ne doivent pas pouvoir nourrir les animaux ni traverser les paddocks sans encadrement. Tenir registre d'alimentation, état corporel, soins et mortalité. Aucun animal ne doit être acheté uniquement comme outil de débroussaillage.

## 13.20 — Forêt, landes et biodiversité
Conserver les 3 ha boisés et 7 ha de landes comme mosaïque à inventorier. Avant intervention, distinguer habitats boisés, landes sèches ou humides, friches, lisières, arbres à cavités, bois mort, milieux rocheux et prairies existantes. L'objectif est de préserver les espèces et fonctions écologiques tout en sécurisant sentiers et bâtiments. La coupe sélective, la restauration de murets et l'entretien de chemins doivent être adaptés aux périodes sensibles et aux règles applicables ; vérifier avec DDT, commune et spécialistes la réglementation forestière, protection des habitats et obligations incendie. [R21]

Il ne faut pas confondre débroussaillement, coupe et défrichement (changement de destination forestière). Une autorisation peut être nécessaire selon la situation. Le zonage Np n'est pas une permission générale de travaux. Le rapport de la collectivité distingue production agricole et règles d'urbanisme ; la protection environnementale demeure applicable. [R01]

Plan de suivi : transects photographiques fixes au printemps et en été, inventaires floristiques avec identification, comptages de pollinisateurs à durée constante, repérage invasives et espèces protégées par expert. Favoriser haies diversifiées et continuité des habitats plutôt que plantation systématique. Pour le bois de chauffage, mesurer accroissement et prélèvements : le volume sur pied n'est pas un flux annuel. Un prélèvement hypothétique de 5 m³ solides/an à 500 kg MS/m³, PCI 4,0 kWh/kg MS et rendement 75 % fournirait 7 500 kWh utiles/an ; valeurs simplifiées, humidité réelle à intégrer. Ne pas planifier un prélèvement sans inventaire forestier.

## 13.21 — Réhabilitation du bâti et chaîne logistique
Le programme déclaré comporte environ 100 m² d'habitation, 200 m² de grange-étable et un four à pain séparé. La priorité est de rendre le bâtiment sûr, hors d'eau et hors d'air, sans compromettre murs anciens et charpentes. Faire établir diagnostic structure, fondations, humidité, état de la couverture, présence éventuelle d'amiante/plomb et état des réseaux. Le curage d'une ruine, les travaux sous structure et la récupération de bois ne doivent pas précéder sécurisation professionnelle. Les sections récupérées doivent être caractérisées avant réemploi structurel.

La grange pourrait accueillir réception des récoltes, tri/lavage, stockage, atelier et services. Exemple de programme sur 200 m² : 40 m² réception/tri, 25 m² lavage/conditionnement, 30 m² stockage sec, 35 m² transformation, 15 m² local technique, 20 m² circulation, 15 m² sanitaires/vestiaire, 20 m² réserve. Ce tableau est un bilan de surfaces, pas un plan architectural. Les exigences de séparation propre/sale, ventilation, évacuations, incendie, accessibilité et usages agricoles doivent être confirmées. La chambre froide n'est pas prévue au démarrage ; limiter les volumes périssables et organiser ventes rapides, stockage temporaire conforme et éventuellement location externe.

Le four ancien peut constituer un atelier futur uniquement après contrôle structurel, conduit, combustion, ventilation, sécurité et usage autorisé. L'investissement initial est plafonné par devis et capacité financière ; le scénario chiffré agricole ne comprend pas une réhabilitation complète garantie du logement. L'habitation permanente sur place suppose une solution légale et sûre, pas l'occupation automatique d'une HLL.

## 13.22 — Assainissement non collectif et eau sanitaire
Le contrôle de vente du 24 mars 2026 est rapporté comme constatant l'absence d'installation. Le besoin de 15 EH est une hypothèse de demande SPANC, à confirmer en tenant compte de la maison, de l'accueil de huit personnes et des usages réels. Les EH ne se déduisent pas automatiquement du nombre d'occupants ; la charge organique, l'hydraulique et les règles de dimensionnement applicables doivent être analysées. L'arrêté du 7 septembre 2009 modifié couvre les installations recevant au plus 1,2 kg/j DBO5. [R11]

Une filière de phytoépuration doit correspondre à un dispositif et à un dimensionnement acceptables au regard de la réglementation et validés par le SPANC. L'autoconstruction ne dispense ni de l'étude de sol ni du contrôle de conception et d'exécution. Ne pas reprendre comme dimensionnement les chiffres antérieurs de fosse ou tranchées illustratives : aucune fosse 4,5 m³ ni longueur d'épandage n'est validée ici. Réserver l'emprise après étude de perméabilité, profondeur de nappe, pente, proximité des captages et bâtiments. Éviter la zone humide et toute pollution des sources.

L'atelier de transformation nécessite une étude séparée de ses eaux usées : volume, charge organique, graisses, détergents, températures et exigences de prétraitement. Ne pas envoyer automatiquement les effluents professionnels dans une filière domestique de 15 EH. Pour chaque branche, identifier la solution autorisée, la maintenance, le suivi et le financement. [R11-R12]

|Jalon|Livrable|
|---|---|
|Conception|Étude de sol, charges et filière proposée au SPANC|
|Travaux|Accord préalable, prescriptions, contrôle avant remblai|
|Mise en service|Conformité, entretien, accès vidange, registre|
|Accueil et atelier|Validation usages et charges additionnels|

## 13.23 — Autonomie énergétique et sobriété
Séparer usages électriques, chaleur, mobilité et énergie de process. Construire un relevé horaire par compteur ou wattmètre : logement, pompe, outillage, froid, atelier, ventilation et hébergements éventuels. Un exemple de charge électrique hors chauffage de 10 kWh/j représente 3 650 kWh/an. Une installation hypothétique de 4 kWc à 1 100 kWh/kWc/an produirait 4 400 kWh/an, mais ne prouve pas 100 % d'autonomie : la production estivale et diurne ne correspond pas aux besoins hivernaux et nocturnes. PVGIS permet de simuler le gisement à coordonnées, inclinaison, orientation et ombrage renseignés. [R13]

Pour une batterie fournissant 10 kWh utiles pendant un jour, avec fraction de décharge utile 0,8 et rendement de restitution 0,9, capacité nominale = 10/(0,8×0,9) ≈ 13,9 kWh. Ceci n'intègre pas froid, vieillissement, puissance de pointe ni plusieurs jours couverts. Vérifier protections, installation électrique et sécurité incendie avec professionnel. En présence du réseau, comparer autoconsommation avec pilotage, batterie et secours sans présumer de rentabilité.

La rénovation thermique et le chauffage à bois sont prioritaires avant dimensionnement PV : audit énergétique, étanchéité à l'air compatible avec ventilation, humidité des murs, performance et sécurité du système. La conserverie et les futurs hébergements ajoutent des pointes thermiques et électriques spécifiques. Suivre kWh par kg transformé, par m³ pompé et par nuit occupée. Voir tome 10.

## 13.24 — Conserverie, stockage et sécurité sanitaire
Le modèle économique doit valoriser les surplus sains et non les denrées altérées. Organiser la marche en avant : réception et contrôle, lavage, préparation, traitement, conditionnement, identification du lot, refroidissement/stockage selon procédé, vente et retrait si nécessaire. Définir plan de maîtrise sanitaire, traçabilité, nettoyage, lutte contre nuisibles, eau conforme et formation adaptée. Le règlement 852/2004 encadre l'hygiène des denrées ; le ministère identifie le risque botulique des conserves. [R22-R24]

Les conserves peu acides exigent des procédés thermiques validés pour le produit, son conditionnement, la charge et l'équipement. Le tome ne donne pas de barème de stérilisation improvisé ; un autoclave ne garantit pas à lui seul la sécurité. Faire valider les procédés avec un centre technique compétent, tenir les enregistrements et analyser les dangers. Le séchage et la lactofermentation exigent également des paramètres maîtrisés, pas seulement une recette traditionnelle. En démarrage, sous-traiter les lots ou vendre frais pour éviter un atelier surdimensionné.

Exemple économique : 100 kg de légumes à valeur fraîche 2 €/kg représentent 200 € de matière première. Si 80 bocaux sont vendus 5 €, CA transformé 400 €. Avec emballages, énergie et autres coûts de 130 €, surplus avant travail = 270 €, mais surplus incrémental par rapport à une vente fraîche intégrale = 70 € avant temps, stockage et amortissement. Ne jamais compter simultanément 200 € de vente fraîche et 400 € de vente transformée. Un volume impropre à consommation n'est pas valorisé par transformation.

## 13.25 — Agrotourisme : option conditionnelle
Le projet initial prévoit quatre hébergements démontables de 20 m² chacun, pour huit visiteurs maximum, sanitaires communs. La variante 28 m² avec mezzanine et serre façade sud nécessite une vérification explicite de compatibilité avec l'OAP, le règlement et les autorisations. Conserver 20 m² dans le scénario de référence administratif jusqu'à clarification, sans interpréter la démontabilité comme exemption de règles. La conception paysagère doit préserver vues, végétation, accès, circulation et capacité d'assainissement. Les parkings, terrasses et réseaux sont à considérer dans les emprises réelles.

Le scénario financier de tourisme n'est pas inclus dans le scénario agricole central. À 4 unités, 365 jours disponibles, 35 % d'occupation et 120 €/nuit, 511 nuits-unités génèrent 61 320 € de CA ; à 180 €, 91 980 €. Avec 30 % de charges variables, 2 000 € fixes par unité et 84 000 € de dépenses d'installation illustratives (4 × 16 000 € + 20 000 € de services partagés), le surplus avant travail, dette et impôts est respectivement 34 924 € et 56 386 €. Il ne s'agit pas de bénéfices ni d'une prévision de demande. La capacité de 365 jours suppose une ouverture toute l'année, à vérifier. Les 16 000 € par unité sont une estimation antérieure du porteur, pas un devis.

Les charges omises ou à confirmer incluent entretien long terme, assurances, eau, énergie, ménage, distribution, taxes, cotisations et rémunération. Les 30 % sont un agrégat fictif, pas une commission de plateforme. Tester un module seulement après autorisation, viabilité du pilote agricole et capacité sanitaire. Mesurer occupation réelle, prix moyen, temps par séjour et contribution nette. Ne pas engager quatre unités simultanément sur la foi du CA brut.

## 13.26 — Économie agricole : modèle sur cinq ans
Le modèle illustratif de l'annexe E suit le scénario : année 1 travaux et diagnostic ; année 2 3 000 m² marchands bruts ; année 3 5 000 ; année 4 7 000 ; année 5 9 000. Le CA brut équivalent frais est calculé par surface × CA/m² (6 € en année 2, 7 € ensuite, hypothèses non observées). La part de récolte transformée est retirée du CA frais puis valorisée à un multiplicateur de 1,6. La marge de transformation n'est donc pas créée en doublant le CA. Les PPAM, fruits et verger non démontrés, élevage et tourisme sont exclus du CA central.

Charges variables hypothétiques : 35 % du CA ; charges fixes de 4 000 à 20 000 €/an ; dépenses de développement de 45 000, 22 000, 18 000, 15 000, 12 000 €. Ces enveloppes ne sont pas des devis et n'incluent pas la réhabilitation intégrale du logement, le prix foncier déjà communiqué, l'impôt, les cotisations, les intérêts, le remboursement du principal ni les prélèvements privés. Le flux calculé n'est donc pas une trésorerie complète. Les heures de travail de projet ne sont pas valorisées dans le surplus, mais leur coût implicite est visible.

En année 5, 69 000 € de CA et 44 150 € de charges hors travail donnent 24 850 € de surplus avant travail, soit 5,92 €/h pour 4 200 h. À 15 €/h de coût d'opportunité indicatif, 63 000 € de travail seraient à valoriser ; le résultat économique est déficitaire avant dette et impôts. Le cumul de flux partiel reste négatif à −57 840 € à la fin de l'année 5, et le creux est −73 880 € en année 3. L'activité telle que paramétrée n'est pas démontrée viable pour deux personnes. Ne pas combler le déficit par un tourisme encore incertain : réduire les coûts, les heures, les surfaces non rentables ou tester des débouchés plus rémunérateurs avant extension.

## 13.27 — Circuits courts, statut et organisation du travail
La ferme vise marché local, paniers, restauration, commerces et transformation. Aucun débouché n'est considéré comme contractualisé. En année 1, conduire 15 à 25 entretiens exploratoires avec acheteurs et relever volumes, calendrier, conditionnement, prix accepté, livraison et paiement. L'exemple de 3 000 m² à 6 €/m² représente 18 000 € de CA : équivalent de 30 paniers de 20 € sur 30 semaines, si tous les produits passent par ce canal. En pratique, répartir entre canaux selon saison et éviter d'additionner un même lot à plusieurs ventes potentielles.

Construire un agenda de travail par semaine : semis, plantation, irrigation, récolte, tri, vente, administration, transformation, entretien et animaux. Le scénario année 5 de 4 200 h représente 2 100 h/an/personne si partage égal, hors éventuels autres travaux domestiques et contraintes de chantier. Une moyenne annuelle masque les pics : calculer le 90e percentile des heures hebdomadaires et prévoir remplacements. Un atelier de transformation pendant les récoltes est un conflit de capacité à organiser, non une synergie automatique.

Prendre rendez-vous avec la MSA et les interlocuteurs d'installation afin de qualifier l'activité agricole selon l'AMA (surface, temps ou revenu), les éventuelles activités de prolongement, le régime social et la structure. [R25] Vérifier contrôle des structures, assurance, fiscalité, TVA, statut de l'agrotourisme, déclarations et obligations spécifiques. La situation dépend du statut et des activités effectivement exercées. L'autoconsommation et les ventes sont distinguées en comptabilité de gestion. Consulter un conseiller et un comptable agricole avant engagement financier.

## 13.28 — Planification à 5, 10 et 20 ans
Le calendrier démarre en année 1 après acquisition et non à une date d'autorisation supposée. La séquence est conditionnelle : passer à l'étape suivante seulement après franchissement des seuils. Les 3 ha agricoles bruts incluent rotations, emprises et milieu humide ; l'objectif initial de progression à 3 ha doit être interprété en fonction des exclusions.

|Horizon|Programme|Condition de passage|
|---|---|---|
|An 1 (2027 indicatif)|Diagnostics, curage sécurisé, toiture, eau/ANC, étude débouchés, test sol|Bâti sécurisé, eau fiable et autorisations|
|An 2|3 000 m² pilote, premières plantations, vente locale|Saison pilote complète, eau et temps tracés|
|An 3|5 000 m² marchands, petits fruits/PPAM pilotes, transformation sous-traitée|Marge positive par culture, financement|
|Ans 4-5|7 000 à 9 000 m² marchands, verger, atelier si validé, élevage progressif|Fourrage sécurisé, débouchés, seuil travail|
|Ans 6-10|Stabilisation des rotations, pérennes, diversification conditionnelle|Rentabilité démontrée, santé sol/eau|
|Ans 11-20|Renouvellement arbres/équipements, adaptation au climat, transmission|Suivi des performances et capital naturel|

Le premier module touristique éventuel peut être différé au-delà de l'année 5 ; il ne constitue pas un jalon obligatoire. Un arrêt temporaire de l'expansion en cas de sécheresse est une réussite de gestion. Pour les arbres, remplacer seulement après analyse de mortalité. Les horizons 10 et 20 ans sont des directions stratégiques, non des calendriers d'investissement figés.

## 13.29 — Suivi scientifique, indicateurs et expérimentation
Le site devient un observatoire : chaque mesure porte identifiant, unité, méthode, date, géométrie et incertitude. Les modèles des tomes 11 et 12 sont alimentés par données locales plutôt que par une matrice de compatibilité fictive. Conserver une base brute immuable, des corrections versionnées et des modèles reproductibles. Les catégories d'évidence sont : D = déclaration de projet ; O = source officielle ; H = hypothèse ; M = mesure terrain ; S = résultat de recherche externe. Ne jamais convertir D ou H en M.

|Indicateur|Fréquence|Règle de décision proposée|
|---|---|---|
|Débit exploitable / besoin de pointe|Hebdomadaire été|Ne pas accroître la surface si couverture insuffisante|
|Stock d'eau utile (jours)|Quotidienne en période sèche|Déclencher restriction selon seuil défini par bilan|
|Marge/heure par culture|Mensuelle et annuelle|Revoir les activités déficitaires récurrentes|
|Rendement marchand kg/m²|À chaque récolte|Comparer par culture et surface nette/brute|
|Survie des arbres|Printemps/automne|Analyser mortalité avant renouvellement|
|Stock fourrage en jours|Mensuelle|Acheter avant déficit, pas après|
|C organique et structure sol|Tous les 2-3 ans|Comparer avec protocole constant|
|Qualité des milieux humides|Saisonnière, expert|Aucune dégradation imputable aux travaux|

Les seuils sont des propositions de gouvernance ; les exigences sanitaires, environnementales et réglementaires priment. Pour tester une association, répliquer des blocs, choisir témoins et variables avant essai ; ne pas confondre pseudo-répétition et preuve. Voir tomes 1, 3, 6, 11.

## 13.30 — Risques, arbitrages et conditions de lancement
Le risque principal est une séquence d'engagement irréversible : investir dans des plantations, animaux ou hébergements avant de sécuriser la ressource et les droits. Le registre suivant lie risques, signaux et mesures. Les évaluations de probabilité sont qualitatives faute de données.

|Risque|Signal d'alerte|Réponse|
|---|---|---|
|Tarissement / restrictions|Débit exploitable insuffisant|Geler extension, prioriser usages, cultures adaptées|
|Zone humide plus vaste|Expertise contredit budget foncier|Recalculer surfaces et conserver fonctionnement|
|Bâti instable|Fissures, diagnostic négatif|Sécuriser, devis, aucun accès non autorisé|
|Refus ou retard OAP/STECAL|Absence de décision opposable|Zéro investissement HLL irréversible|
|Sous-rentabilité|Marge/heure faible, invendus|Recentrer gamme, marchés, réduire coûts|
|Surcharge travail|Pics non couverts|Limiter ateliers, sous-traiter, remplaçant|
|Fourrage insuffisant|Stock hivernal faible|Reporter animaux, réserver foin|
|Non-conformité sanitaire|Analyse/contrôle défavorable|Suspendre ventes ou accueil, corriger|

Décision des 90 premiers jours : (1) recueillir documents d'urbanisme et plans fonciers, (2) lancer diagnostic structure et SPANC, (3) installer jaugeage et relevés, (4) commander analyses de sol et expertise humide, (5) établir budget chiffré de travaux et enquête débouchés. Le lancement du premier îlot reste conditionné à un volume d'eau fiable et à un plan de trésorerie complet. Le tome termine l'encyclopédie en reliant savoir scientifique, conception, suivi et décision ; il n'annonce pas une réalisation matérielle ou une validation d'exécution.
