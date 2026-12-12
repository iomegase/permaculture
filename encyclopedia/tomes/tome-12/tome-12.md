# Tome 12 — Catalogue botanique, fiches techniques et annexes


## 12.01 — Périmètre et méthode scientifique

Ce volume constitue un catalogue de préconception, centré sur les systèmes tempérés d'Europe occidentale. Il ne prétend pas inventorier la flore mondiale. Les catégories sont des portes d'entrée éditoriales et non des rangs taxonomiques : un arbre fruitier peut être mellifère, un couvert peut aussi fournir des graines, et un champignon appartient à un autre règne. Les identifiants internes restent stables si une espèce change de catégorie.

La base contient des descriptions qualitatives originales, élaborées pour orienter une recherche documentaire et un essai local. Les portails et guides cités ont été identifiés par consultation de résultats web; leurs notices individuelles n'ont pas toutes été extraites. Les champs numériques non documentés restent null. La validation de la structure ne valide ni le contenu biologique ni la sécurité d'une utilisation. Les sources générales ne sont pas une preuve par espèce.

Quatre états sont distincts : non évalué (aucune recherche ciblée), candidat (repère éditorial à vérifier), documenté (source spécifique attachée au champ) et mesuré (protocole, unité, site, date et données de terrain). Un niveau de preuve doit porter sur une assertion, jamais sur une fiche entière. Une prescription réglementaire reçoit un statut séparé, avec juridiction, version et date de consultation. Le catalogue est volontairement non éligible au moteur automatique tant que les conditions de validation ne sont pas satisfaites.

Lecture : le milieu décrit une préférence qualitative, pas les limites physiologiques; la saison correspond à un ordre de grandeur phénologique sous climat tempéré et varie avec le cultivar, le site et l'année. Les fonctions sont des usages ou hypothèses à examiner. La vigilance n'est pas une liste exhaustive des dangers. Pour consommer ou commercialiser un produit, vérifier l'identité, la partie et la préparation, ainsi que les règles applicables. [S12-01 à 08, 19 à 24, 27, 30]


## 12.02 — Taxonomie, synonymie et matériel végétal

Le nom scientifique permet de distinguer des taxons qui partagent un nom vernaculaire; il ne constitue pas un identifiant immuable. Le nom accepté peut changer avec le référentiel et sa version. WCVP et WFO servent de points de départ pour les végétaux; les champignons doivent être réconciliés dans une nomenclature fongique distincte. Un taxon conserve un identifiant interne, son nom original, le nom accepté lorsqu'il est vérifié, l'identifiant externe, le rang, le règne et l'historique de résolution. Darwin Core fournit un vocabulaire pour échanger ces informations. [S12-01 à 04]

Exemples : le romarin peut apparaître comme Rosmarinus officinalis ou Salvia rosmarinus. Ne pas fusionner automatiquement deux noms sur ressemblance. Brassica oleracea regroupe plusieurs cultures (choux, brocolis, chou-fleur, etc.) : la fiche taxonomique est unique mais la fiche culturale doit être séparée par groupe et cultivar. Mentha × piperita est un hybride, non une simple espèce à semis fidèle. Un pommier greffé associe un greffon et un porte-greffe : chacun a son identité et ses effets possibles sur le gabarit et la conduite. [S12-09, 10, 13]

Procédure d'import : conserver la chaîne source; normaliser Unicode et espaces; interroger un référentiel versionné avec le règne; enregistrer le résultat brut; isoler correspondances approximatives, homonymes, hybrides et rangs inattendus; confirmer manuellement; enregistrer les synonymes sans créer de nouveaux individus. Une révision ne doit pas écraser les anciens liens vers des observations.

Pour les 120 entrées livrées, les noms et familles constituent une première saisie éditoriale. Aucun identifiant WFO, GBIF ou TAXREF n'est simulé. Le rang et le statut accepté restent à réconcilier, notamment pour le matériel hybride, les groupes horticoles et les divergences familiales. Le fichier taxon-review.csv sert de file de validation.


## 12.03 — Dictionnaire de traits et unités

Séparer les traits fonctionnels (hauteur, surface foliaire spécifique, masse de graine, mode trophique), les descripteurs horticoles (porte-greffe, taille conduite, durée de culture), le milieu (pH, humidité, température) et les performances (rendement, survie, biomasse). Un champ quantitatif est une mesure avec unité et contexte, non un attribut absolu du taxon. Une hauteur observée à trois ans ne représente pas la hauteur adulte. La surface de couronne se calcule, si elle est approximativement elliptique, par π × D1 × D2 / 4. Avec 3 et 4 m de diamètre, la projection est 9,42 m² : exemple géométrique, pas valeur d'une espèce.

Les indicateurs Ellenberg de lumière, température, humidité, réaction, nutriments et salinité décrivent des affinités écologiques relatives. Ils ne se convertissent pas directement en pH, lux ou millimètres d'irrigation. L'étude de Tichý et al. compile des valeurs pour 8 908 espèces vasculaires européennes; il faut préserver l'échelle et le contexte d'origine. TRY rassemble des observations de traits, souvent hétérogènes en provenance et méthode; éviter la moyenne sans contrôle de l'unité, du stade et de la population. [S12-05 à 07, 29]

Unité canonique recommandée : m pour dimension, kg MS/ha pour biomasse, kg frais/m²/cycle pour rendement, g/100 g pour composition alimentaire, °C pour température avec période précisée, pH sans unité mais méthode de mesure déclarée. Pour une masse de 500 g et une fraction sèche de 0,2, la matière sèche est 100 g; la conversion ne doit pas être faite sans teneur en eau mesurée ou explicitement hypothétique.

Chaque valeur conserve source_id, identifiant d'enregistrement, date, organe, stade, méthode, contexte, n et dispersion si disponibles, licence et date d'import. Ne jamais écraser une mesure par un optimum bibliographique. Les champs min/max de la fiche sont des agrégats dérivés à calculer uniquement après validation des observations comparables.


## 12.04 — Phénologie, rusticité et adaptation au site

Le calendrier d'une plante ne doit pas être un tableau de mois universel. Enregistrer événement (débourrement, floraison, récolte, sénescence), date, lieu, cultivar, stade et méthode. Une floraison précoce augmente l'exposition au gel tardif, mais la température critique dépend du stade et du matériel. La rusticité du bois dormant ne suffit donc pas à prévoir le rendement. Les variables de microclimat incluent altitude, exposition, vent, drainage d'air froid et humidité du sol.

Pour un fruitier, comparer les intervalles réels de floraison et la compatibilité génétique. Deux cultivars qui fleurissent simultanément ne sont pas forcément compatibles; la disponibilité des insectes, la pluie et les températures conditionnent la pollinisation. RHS rappelle aussi que le porte-greffe, le cultivar et le milieu déterminent la taille de l'arbre. [S12-09, 10]

Exemple : à partir de dates de début/fin de floraison fictives J100–J112 et J108–J118, le chevauchement inclusif est 5 jours. Ce calcul ne vérifie ni la compatibilité ni les conditions météo. Une saison avec 2 jours de gel après débourrement et une autre sans gel doivent rester deux observations séparées. La moyenne seule masque les années de perte totale.

Le site décrit les contraintes avant le choix des plantes : pH mesuré, texture, profondeur exploitable, drainage, eau disponible, températures extrêmes et durée de saison. L'affinité qualitative « sol frais » est un signal de recherche et non un seuil programmable. Si une contrainte critique est inconnue, l'algorithme renvoie « à vérifier », pas « compatible ». Un site humide n'autorise ni drainage ni introduction d'espèces sans contrôle réglementaire.


## 12.05 — Fonctions écologiques et interactions végétales

Attribuer des fonctions candidates à partir de mécanismes explicites : production nourricière (organe et rendement comestible), couverture (fraction de sol couverte), habitat (espèce bénéficiaire), ressource florale (période et visiteurs), biomasse (matière sèche), fixation biologique (symbiose), régulation (ravageur cible et résultat). Une légumineuse ne fixe de l'azote que si la symbiose fonctionne; le bilan du système dépend ensuite des exportations, résidus et pertes. L'azote du voisin n'augmente pas automatiquement.

Les plantes réputées accumulatrices ne fabriquent ni phosphore ni potassium. Pour estimer un flux, multiplier la concentration mesurée par la biomasse exportée. Exemple illustratif : 2 kg MS/m² de coupe à 15 g K/kg MS donnent 30 g K/m² déplacés, soit 300 kg K/ha sur une extrapolation arithmétique. Le chiffre n'est ni une mesure de consoude ni une fertilisation prescrite. Contrôler les exportations du lieu donneur et l'effet sur le lieu receveur.

Les interactions sont directionnelles, contextualisées et distinctes de la compatibilité écologique. Une allélopathie observée en boîte de Petri n'établit pas l'effet au champ à concentration réaliste. Un hôte de ravageur ou une fleur visitée peut avoir des effets opposés selon la densité et le calendrier. Pour le noyer, le mécanisme de juglone n'autorise aucune liste universelle d'incompatibilités. Les données de guildes des tomes 3 et 6 restent à tester.

Pour documenter une relation : paire source/cible, mécanisme, organe, traitement, dose ou densité, témoin, milieu, durée, taille de l'effet, intervalle d'incertitude et source. La matrice doit rester creuse. Avec 5 000 taxons, 24 995 000 relations directionnelles hors diagonale sont possibles; l'absence de relation ne constitue pas un effet nul. [S12-14 à 16]


## 12.06 — Production, multiplication et sécurité sanitaire

Le choix de multiplication dépend de l'objectif : conserver un clone (greffe, bouture, division), produire une diversité génétique (semis) ou propager un matériel contrôlé (plants et blanc certifiés). Le semis d'un fruitier ne reproduit généralement pas le cultivar. Pour les lots de semences, enregistrer origine, année, nombre testé, germination et conservation; pour les clones, noter l'identité du pied mère, l'état sanitaire et la méthode. Renvoi tome 9.

La productivité doit distinguer masse récoltée brute, masse comestible, masse marchande et pertes. Exemple fictif : 40 kg de fruits, 6 kg écartés au tri, 4 kg perdus au stockage, donnent 30 kg utilisables. Sur 20 m² de surface productive nette, le rendement est 1,5 kg/m²; sur 35 m² avec allées, 0,86 kg/m². Le rendement doit être défini par cycle ou année et par surface, sans confondre frais et sec. Les tomes 5 et 10 décrivent les bilans et la nutrition.

La présence dans un catalogue ne signifie pas que la plante est comestible. Les organes et préparations doivent être vérifiés. Les feuilles de rhubarbe, les courges amères, les pommes de terre verdies et les confusions entre châtaigne et marron constituent des dangers distincts. Ail des ours et colchique peuvent être confondus : ne jamais se fier à une fiche seule pour une cueillette. Pour les plantes médicinales, distinguer usage traditionnel, preuve clinique, composition et risque d'interaction; les monographies EMA ne constituent pas une prescription. [S12-20 à 24, 28, 30]

Pour les champignons, utiliser du matériel de culture identifié et contrôlé; exclure les récoltes sauvages non expertisées. Les saprotrophes utilisent des substrats organiques, les ectomycorhiziens ont besoin d'hôtes compatibles et ne se cultivent pas selon le même procédé. Les données de souche, substrat sec, contamination, humidité et rendement sont essentielles. [S12-25 à 27]


## 12.07 — Sources, licences et extension à 5 000 références

Pipeline proposé : sélectionner une liste de taxons candidats selon les objectifs et le territoire; réconcilier les noms; relier les identifiants externes; extraire les traits admissibles sous licence; conserver la provenance par cellule; traiter les conflits; vérifier les informations critiques; publier un état de qualité et une version. Les données de présence GBIF servent à explorer les occurrences, mais absence d'enregistrement ne signifie pas absence écologique. Une occurrence ne prouve ni rendement ni interaction.

POWO/WFO : taxonomie; FloraVeg et Ellenberg : affinités; TRY : mesures de traits; GEVES : groupes et variétés inscrites; RHS et extensions : guides pratiques; publications agronomiques : effets et rendements; ANSES et EMA : sécurité et usages réglementés. Pour chaque lot, vérifier les droits de téléchargement, réutilisation, redistribution et attribution. Les conditions du portail ne se transfèrent pas automatiquement aux sources contributrices; conserver les notices de licence d'origine. Les références du volume sont des liens, non des copies de bases tierces. [S12-01 à 30]

Le catalogue doit être enrichi par lots homogènes et contrôlés. Pour 5 000 références avec 50 champs, il existe 250 000 couples taxon-champ avant répétitions; la couverture doit être mesurée par domaine, avec un dénominateur explicite. Par exemple 32 000 couples validés sur 250 000 donnent 12,8 %, même si les 5 000 noms sont présents. Un nom seul n'est pas une fiche complète.

Ordre de priorité : identité et risques; milieu et morphologie; phénologie et multiplication; rendements et usages; interactions spécifiques. Déclencher une revue lorsqu'un nom est révisé, une source retirée, un statut réglementaire modifié ou une mesure contredite. Les validations de données et les licences doivent précéder l'activation dans le moteur. Le fichier coverage-matrix.csv donne l'état actuel; il ne prétend pas à l'exhaustivité botanique.


## 12.08 — Contrat de données et passerelle vers le tome 11

Le schéma de démonstration du tome 11 impose synthetic=true et des nombres pour area, cost et water. Le réutiliser directement pour de vraies plantes reviendrait à les étiqueter à tort et à fabriquer des coûts ou consommations. Le tome 12 fournit un schéma catalogue distinct, avec synthetic=false, des champs inconnus à null et engine_eligible=false. Une passerelle doit préparer une file de validation, non forcer la conformité à un modèle synthétique.

Les tables cibles séparent taxon, cultivar, matériel, observation, assertion, source, relation et scénario. Une assertion associe une valeur à un champ, avec contexte et niveau de preuve. Les valeurs du scénario (surface disponible, coût local, consommation d'eau) sont des paramètres opérationnels et non des traits du taxon. Le fichier traits-observations-template.csv prévoit les colonnes pour enregistrer les mesures et la provenance. Le fichier interactions-template.csv ne contient volontairement aucune paire inventée.

Le moteur doit filtrer les statuts juridiques et dangers pour l'usage demandé, puis traiter les contraintes critiques inconnues, les dimensions spatiales et les fonctions candidates. Une plante toxique peut figurer dans l'inventaire d'un habitat sans être recommandée en zone alimentaire. Un champ « risque non évalué » ne signifie pas « aucun risque ». Aucune des fiches de ce tome n'est autorisée à déclencher automatiquement une recommandation d'ingestion ou de plantation.

L'archive fournit un validateur hors ligne, un dictionnaire de données, un exemple de migration SQL de préproduction et une passerelle prudente. Les identifiants internes doivent être préservés lors de l'import. Un futur import doit vérifier les droits, contrôler la résolution taxonomique et obtenir des valeurs traçables; la publication reste une décision distincte de l'enregistrement. Le prototype SQL n'a pas été exécuté sur la base de production.


## 12.09 — Arbres fruitiers et à coque

Séparer cultivar, porte-greffe, phénologie et conduite. Ne pas utiliser le nom de l’espèce seul pour fixer la distance de plantation.


### P12-0006 — Abricotier (*Prunus armeniaca*)

- family: Rosaceae

- habit: arbre caduc

- habitat_candidate: soleil, site abrité et drainant

- phenology_candidate: floraison précoce, fruits été

- propagation_candidate: greffe

- uses_candidate: fruit, séchage

- risk_notes: sensibilité au gel floral, dépérissement; noyau non alimentaire

- priority_measurements: phénologie, pertes au gel, qualité

Pistes : S12-09, S12-10, S12-12


### P12-0003 — Cerisier doux (*Prunus avium*)

- family: Rosaceae

- habit: arbre caduc

- habitat_candidate: soleil, drainage, circulation d'air

- phenology_candidate: printemps puis début été

- propagation_candidate: greffe

- uses_candidate: fruit, fleurs printanières

- risk_notes: éclatement, oiseaux, moniliose, compatibilité variable

- priority_measurements: groupe d'incompatibilité, pertes par éclatement

Pistes : S12-09, S12-10, S12-12


### P12-0010 — Châtaignier (*Castanea sativa*)

- family: Fagaceae

- habit: grand arbre

- habitat_candidate: sol plutôt acide, drainé, lumière

- phenology_candidate: fleurs début été, fruits automne

- propagation_candidate: greffe pour cultivar, semis pour diversité

- uses_candidate: châtaignes, bois, ressource florale

- risk_notes: chancre, encre, calcaire actif, confusions avec marron toxique

- priority_measurements: pH mesuré, état sanitaire, rendement net de tri

Pistes : S12-09, S12-10, S12-12, S12-24


### P12-0007 — Cognassier (*Cydonia oblonga*)

- family: Rosaceae

- habit: petit arbre

- habitat_candidate: soleil, sol frais non engorgé

- phenology_candidate: printemps puis automne

- propagation_candidate: greffe ou multiplication végétative adaptée

- uses_candidate: fruit généralement transformé

- risk_notes: feu bactérien, chlorose selon sol

- priority_measurements: masse de fruits utilisables, date de récolte

Pistes : S12-09, S12-10, S12-12


### P12-0112 — Figuier (*Ficus carica*)

- family: Moraceae

- habit: arbuste ou petit arbre

- habitat_candidate: soleil, chaleur, abri hivernal

- phenology_candidate: une ou deux récoltes selon cultivar et climat

- propagation_candidate: bouture ligneuse

- uses_candidate: figue, transformation

- risk_notes: gel, latex irritant, pollinisation dépend du type

- priority_measurements: type fructification, maturité, dégâts gel

Pistes : S12-09, S12-10, S12-12


### P12-0111 — Mûrier blanc (*Morus alba*)

- family: Moraceae

- habit: arbre caduc

- habitat_candidate: soleil, situation chaude, sol drainé

- phenology_candidate: fruits été selon cultivar

- propagation_candidate: greffe ou bouture selon matériel

- uses_candidate: fruits des cultivars adaptés, ombre

- risk_notes: statut local, taches de fruits, gabarit; ne pas confondre avec mûre de ronce

- priority_measurements: cultivar, rendement, gabarit

Pistes : S12-09, S12-10, S12-12


### P12-0009 — Noyer commun (*Juglans regia*)

- family: Juglandaceae

- habit: grand arbre

- habitat_candidate: soleil, sol profond drainé

- phenology_candidate: floraison printemps, noix automne

- propagation_candidate: greffe pour cultivar

- uses_candidate: noix, huile, bois, ombre

- risk_notes: gabarit, gel, juglone: effet de voisinage non universel

- priority_measurements: diamètre adulte, noix sèches, chevauchement floraison mâle/femelle

Pistes : S12-09, S12-10, S12-12


### P12-0008 — Néflier commun (*Mespilus germanica*)

- family: Rosaceae

- habit: petit arbre

- habitat_candidate: soleil à mi-ombre, sol drainé

- phenology_candidate: floraison printanière, fruits automne

- propagation_candidate: greffe

- uses_candidate: fruit après blettissement maîtrisé

- risk_notes: confusion avec néflier du Japon; éliminer fruits altérés

- priority_measurements: taux de fruits mûrs et pertes de conservation

Pistes : S12-09, S12-10, S12-12


### P12-0002 — Poirier commun (*Pyrus communis*)

- family: Rosaceae

- habit: arbre caduc

- habitat_candidate: soleil, sol profond sans stagnation

- phenology_candidate: printemps puis été-automne

- propagation_candidate: greffe, compatibilité du porte-greffe

- uses_candidate: fruit, strates arborées

- risk_notes: feu bactérien, gel floral, pollinisateur compatible

- priority_measurements: porte-greffe, date de maturité, fermeté

Pistes : S12-09, S12-10, S12-12


### P12-0001 — Pommier domestique (*Malus domestica*)

- family: Rosaceae

- habit: arbre caduc

- habitat_candidate: soleil, sol drainé et frais

- phenology_candidate: floraison printemps, récolte été-automne selon cultivar

- propagation_candidate: greffe sur porte-greffe identifié

- uses_candidate: fruit, canopée productive, fleurs

- risk_notes: compatibilité pollinique, tavelure, alternance; pépins non destinés à la consommation

- priority_measurements: diamètre de couronne, groupe de floraison, rendement marchand

Pistes : S12-09, S12-10, S12-12


### P12-0004 — Prunier domestique (*Prunus domestica*)

- family: Rosaceae

- habit: arbre caduc

- habitat_candidate: soleil, terrain non saturé

- phenology_candidate: printemps puis été-automne

- propagation_candidate: greffe

- uses_candidate: fruit, transformation

- risk_notes: autofertilité variable, moniliose, charge des branches

- priority_measurements: charge fruitière, calibre, phénologie

Pistes : S12-09, S12-10, S12-12


### P12-0005 — Pêcher (*Prunus persica*)

- family: Rosaceae

- habit: arbre caduc

- habitat_candidate: soleil, situation chaude, aérée

- phenology_candidate: floraison précoce, fruits été

- propagation_candidate: greffe

- uses_candidate: fruit frais, transformation

- risk_notes: cloque, gel tardif, besoin de chaleur selon cultivar

- priority_measurements: jours de gel en floraison, fruit utilisable

Pistes : S12-09, S12-10, S12-12


## 12.10 — Arbres forestiers et pionniers

Prioriser l’inventaire existant, la régénération et la provenance locale. Les gabarits et l’état hydrique exigent des mesures.


### P12-0020 — Aulne glutineux (*Alnus glutinosa*)

- family: Betulaceae

- habit: arbre caduc

- habitat_candidate: sol humide, lumière

- phenology_candidate: chatons fin hiver-printemps

- propagation_candidate: semis, plants

- uses_candidate: symbiose Frankia, habitat de rive

- risk_notes: maladies racinaires; statut hydrologique et autorisations

- priority_measurements: nodulation, niveau d'eau, croissance

Pistes : S12-01, S12-06, S12-08, S12-19


### P12-0012 — Bouleau pubescent (*Betula pubescens*)

- family: Betulaceae

- habit: arbre pionnier

- habitat_candidate: lumière, sols frais à humides

- phenology_candidate: caduc, floraison printanière

- propagation_candidate: semis

- uses_candidate: habitat, bois, couvert

- risk_notes: identification avec B. pendula et hybrides; ne pas drainer les zones humides

- priority_measurements: hydromorphie, identification, survie

Pistes : S12-01, S12-06, S12-08, S12-19


### P12-0011 — Bouleau verruqueux (*Betula pendula*)

- family: Betulaceae

- habit: arbre pionnier

- habitat_candidate: lumière, sols plutôt drainés

- phenology_candidate: caduc; graines dispersées par le vent

- propagation_candidate: semis

- uses_candidate: bois, succession, habitat

- risk_notes: concurrence hydrique; pollen allergisant

- priority_measurements: recrutement, croissance, lumière au sol

Pistes : S12-01, S12-06, S12-08, S12-19


### P12-0016 — Charme commun (*Carpinus betulus*)

- family: Betulaceae

- habit: arbre caduc

- habitat_candidate: sol frais, tolérance mi-ombre

- phenology_candidate: marcescence possible, graines automne

- propagation_candidate: semis, plants

- uses_candidate: haie, bois, habitat

- risk_notes: taille répétée coûteuse, ombre

- priority_measurements: densité de haie, temps de taille

Pistes : S12-01, S12-06, S12-08, S12-19


### P12-0013 — Chêne pédonculé (*Quercus robur*)

- family: Fagaceae

- habit: grand arbre

- habitat_candidate: lumière, sol profond et frais

- phenology_candidate: caduc, glands automne

- propagation_candidate: semis de glands frais

- uses_candidate: bois, habitat, litière

- risk_notes: grand espace, sécheresse sur sol superficiel; glands non prêts à consommer

- priority_measurements: surface terrière, régénération, état hydrique

Pistes : S12-01, S12-06, S12-08, S12-19


### P12-0014 — Chêne sessile (*Quercus petraea*)

- family: Fagaceae

- habit: grand arbre

- habitat_candidate: sol drainé, lumière en croissance

- phenology_candidate: caduc, glands automne

- propagation_candidate: semis de glands frais

- uses_candidate: bois, habitat forestier

- risk_notes: hybridation possible avec Q. robur; gabarit

- priority_measurements: identification, accroissement, mortalité

Pistes : S12-01, S12-06, S12-08, S12-19


### P12-0015 — Hêtre commun (*Fagus sylvatica*)

- family: Fagaceae

- habit: grand arbre

- habitat_candidate: climat frais, ombre juvénile possible

- phenology_candidate: caduc, faînes irrégulières

- propagation_candidate: semis

- uses_candidate: bois, canopée, habitat

- risk_notes: stress chaleur-sécheresse, ombre dense; faînes non recommandées crues

- priority_measurements: couverture de couronne, régénération

Pistes : S12-01, S12-06, S12-08, S12-19


### P12-0115 — Paulownia tomenteux (*Paulownia tomentosa*)

- family: Paulowniaceae

- habit: arbre caduc

- habitat_candidate: soleil, sol drainé, climat compatible

- phenology_candidate: croissance rapide possible, fleurs printanières

- propagation_candidate: plants de provenance identifiée

- uses_candidate: bois et ombre potentiels

- risk_notes: risque de dissémination et statut local à contrôler; pas de rendement ni fixation d'azote présumés

- priority_measurements: semis spontanés, survie gel, croissance

Pistes : S12-01, S12-06, S12-08, S12-19


### P12-0116 — Robinier faux-acacia (*Robinia pseudoacacia*)

- family: Fabaceae

- habit: arbre drageonnant

- habitat_candidate: lumière, sol drainé

- phenology_candidate: fleurs fin printemps, gousses ensuite

- propagation_candidate: inventorier l'existant plutôt que diffuser sans contrôle

- uses_candidate: bois durable, symbiose azotée, ressource florale

- risk_notes: espèce envahissante dans certains milieux; parties toxiques, drageons; vérifier règles locales

- priority_measurements: extension, nodulation, statut local

Pistes : S12-01, S12-06, S12-08, S12-19


### P12-0019 — Saule marsault (*Salix caprea*)

- family: Salicaceae

- habit: petit arbre

- habitat_candidate: lumière, terrain frais

- phenology_candidate: chatons précoces, dioïque

- propagation_candidate: semis frais; bouturage moins fiable que certains saules

- uses_candidate: ressource florale précoce, habitat

- risk_notes: eau disponible, sexe des plants, pas de plantation près des conduites

- priority_measurements: survie, sexe, dates de floraison

Pistes : S12-01, S12-06, S12-08, S12-19


### P12-0018 — Tilleul à petites feuilles (*Tilia cordata*)

- family: Malvaceae

- habit: grand arbre

- habitat_candidate: sol frais drainé, soleil à mi-ombre

- phenology_candidate: fleurs début été

- propagation_candidate: semis avec dormance, plants

- uses_candidate: ombre, habitat, ressource florale

- risk_notes: gabarit, miellat; usages médicinaux à vérifier

- priority_measurements: couronne, dates de fleurs, visites d'insectes

Pistes : S12-01, S12-06, S12-08, S12-19


### P12-0017 — Érable champêtre (*Acer campestre*)

- family: Sapindaceae

- habit: arbre caduc

- habitat_candidate: soleil à mi-ombre, sol drainé

- phenology_candidate: fleurs printemps, samares automne

- propagation_candidate: semis, plants

- uses_candidate: haie, bois, fleurs

- risk_notes: vigueur et dimensions variables

- priority_measurements: largeur de haie, floraison, survie

Pistes : S12-01, S12-06, S12-08, S12-19


## 12.11 — Arbustes et petits fruits

Distinguer ramification, drageonnement, pollinisation et surface réelle de récolte. L’accès aux fruits doit être prévu.


### P12-0030 — Argousier (*Hippophae rhamnoides*)

- family: Elaeagnaceae

- habit: arbuste épineux

- habitat_candidate: soleil, sol drainé

- phenology_candidate: dioïque, fruits fin été-automne

- propagation_candidate: bouture ou plants sexés

- uses_candidate: fruits transformés, symbiose Frankia, haie

- risk_notes: drageons, épines, sexe des pieds et statut local

- priority_measurements: ratio de sexes, extension des rejets, temps de récolte

Pistes : S12-11, S12-12


### P12-0027 — Aronia noir (*Aronia melanocarpa*)

- family: Rosaceae

- habit: arbuste caduc

- habitat_candidate: soleil à mi-ombre, sol frais

- phenology_candidate: printemps puis fin été

- propagation_candidate: bouture ou division de rejets

- uses_candidate: baies pour transformation, haie

- risk_notes: astringence, oiseaux, statut local à vérifier

- priority_measurements: acidité, rendement net, rejets

Pistes : S12-11, S12-12


### P12-0113 — Camérisier (*Lonicera caerulea*)

- family: Caprifoliaceae

- habit: arbuste caduc

- habitat_candidate: sol frais, climat frais, soleil

- phenology_candidate: fleurs précoces, fruits début saison

- propagation_candidate: boutures ou plants clonaux

- uses_candidate: fruits de cultivars alimentaires

- risk_notes: autres chèvrefeuilles potentiellement toxiques; cultivar et pollinisation

- priority_measurements: chevauchement floral, kg/plant, maturité

Pistes : S12-11, S12-12


### P12-0022 — Cassissier (*Ribes nigrum*)

- family: Grossulariaceae

- habit: arbuste caduc

- habitat_candidate: sol frais, soleil à mi-ombre

- phenology_candidate: fleurs printemps, baies été

- propagation_candidate: boutures ligneuses

- uses_candidate: fruits, transformation

- risk_notes: stress hydrique, maladies selon variété

- priority_measurements: masse de fruits, âge du bois productif

Pistes : S12-11, S12-12


### P12-0029 — Cornouiller mâle (*Cornus mas*)

- family: Cornaceae

- habit: arbuste ou petit arbre

- habitat_candidate: soleil à mi-ombre, drainage

- phenology_candidate: fleurs précoces, drupes fin été

- propagation_candidate: greffe pour cultivar, semis lent

- uses_candidate: fruits mûrs, haie, fleurs précoces

- risk_notes: maturité variable, identification

- priority_measurements: date de chute, rendement sans noyaux

Pistes : S12-11, S12-12


### P12-0025 — Framboisier (*Rubus idaeus*)

- family: Rosaceae

- habit: arbuste à cannes

- habitat_candidate: soleil à mi-ombre claire, sol drainé frais

- phenology_candidate: été ou automne selon type

- propagation_candidate: drageons ou plants sains

- uses_candidate: fruit, transformation

- risk_notes: drageonnement, pourriture racinaire, distinction remontant/non remontant

- priority_measurements: cannes productives, fruits écartés

Pistes : S12-11, S12-12


### P12-0023 — Groseillier rouge (*Ribes rubrum*)

- family: Grossulariaceae

- habit: arbuste caduc

- habitat_candidate: sol frais, mi-ombre possible

- phenology_candidate: printemps puis été

- propagation_candidate: bouture ligneuse

- uses_candidate: fruits acides, gelées

- risk_notes: oiseaux, oïdium, gestion de la charpente

- priority_measurements: rendement par rameau, pertes

Pistes : S12-11, S12-12


### P12-0024 — Groseillier à maquereau (*Ribes uva-crispa*)

- family: Grossulariaceae

- habit: arbuste épineux

- habitat_candidate: sol frais, aéré

- phenology_candidate: printemps puis été

- propagation_candidate: bouture, marcotte

- uses_candidate: fruit, haie basse

- risk_notes: épines, oïdium, tenthrèdes

- priority_measurements: temps de cueillette, rendement sain

Pistes : S12-11, S12-12


### P12-0026 — Myrtillier arbustif (*Vaccinium corymbosum*)

- family: Ericaceae

- habit: arbuste

- habitat_candidate: sol acide, matière organique, eau peu calcaire

- phenology_candidate: printemps puis été

- propagation_candidate: boutures, plants clonaux

- uses_candidate: fruit, diversification

- risk_notes: chlorose en sol calcaire, racines sensibles au dessèchement

- priority_measurements: pH, alcalinité eau, rendement

Pistes : S12-11, S12-12


### P12-0021 — Noisetier commun (*Corylus avellana*)

- family: Betulaceae

- habit: arbuste multicaule

- habitat_candidate: soleil à mi-ombre, sol frais

- phenology_candidate: chatons hiver, noisettes automne

- propagation_candidate: marcottage, plants clonaux

- uses_candidate: noisettes, haie, abri

- risk_notes: compatibilité et chevauchement floral, balanin

- priority_measurements: rendement décortiqué, dates mâles/femelles

Pistes : S12-11, S12-12


### P12-0028 — Sureau noir (*Sambucus nigra*)

- family: Adoxaceae (ou Viburnaceae selon référentiel)

- habit: arbuste ou petit arbre

- habitat_candidate: sol riche et frais, soleil à mi-ombre

- phenology_candidate: fleurs fin printemps, baies fin été

- propagation_candidate: bouture ligneuse

- uses_candidate: haie, fruits mûrs transformés selon procédé sûr

- risk_notes: parties vertes et baies non mûres à éviter, confusion avec sureau hièble

- priority_measurements: identification, maturité, masse après égrappage

Pistes : S12-11, S12-12


### P12-0114 — Églantier (*Rosa canina*)

- family: Rosaceae

- habit: arbuste épineux

- habitat_candidate: haie ensoleillée, sol drainé

- phenology_candidate: fleurs printemps-été, cynorrhodons automne

- propagation_candidate: semis avec dormance, plants

- uses_candidate: haie, habitat, fruits transformés après retrait des poils irritants

- risk_notes: épines, identité du groupe, préparation des fruits

- priority_measurements: masse utile, densité, faune

Pistes : S12-11, S12-12


## 12.12 — Lianes et grimpantes

Dimensionner les supports à partir de la charge adulte et de la conduite, non du seul nom botanique.


### P12-0034 — Houblon (*Humulus lupulus*)

- family: Cannabaceae

- habit: vivace grimpante

- habitat_candidate: soleil, sol profond frais

- phenology_candidate: tiges annuelles, cônes fin été

- propagation_candidate: division ou boutures de plants femelles

- uses_candidate: cônes pour brasserie, treille

- risk_notes: propagation des rhizomes, mildiou, support

- priority_measurements: longueur de tiges, cônes secs, qualité

Pistes : S12-08, S12-12


### P12-0032 — Kiwi rustique (*Actinidia arguta*)

- family: Actinidiaceae

- habit: liane vigoureuse

- habitat_candidate: soleil à mi-ombre, sol frais drainé

- phenology_candidate: floraison printemps-été, fruits automne

- propagation_candidate: bouture, marcotte, plants sexés

- uses_candidate: fruit, treille productive

- risk_notes: gel des jeunes pousses, support solide, sexe selon cultivar

- priority_measurements: charge du support, floraison mâle/femelle

Pistes : S12-08, S12-12


### P12-0033 — Kiwi vert (*Actinidia deliciosa*)

- family: Actinidiaceae

- habit: liane vigoureuse

- habitat_candidate: site doux, abrité, sol frais drainé

- phenology_candidate: floraison tard printemps, fruits automne

- propagation_candidate: bouture ou greffe, plants sexés

- uses_candidate: fruit, ombrage saisonnier

- risk_notes: gel, vent, eau, bactériose; nom à réconcilier selon référentiel

- priority_measurements: maturité, gel, sex-ratio

Pistes : S12-08, S12-12


### P12-0031 — Vigne cultivée (*Vitis vinifera*)

- family: Vitaceae

- habit: liane ligneuse

- habitat_candidate: soleil, chaleur, drainage

- phenology_candidate: fleurs fin printemps, raisins fin été-automne

- propagation_candidate: bouture ou greffe sur porte-greffe adapté

- uses_candidate: fruit, treille, ombre estivale

- risk_notes: mildiou, oïdium, phylloxéra, adaptation du cultivar

- priority_measurements: degrés-jours, sucres, pertes maladies

Pistes : S12-08, S12-12


## 12.13 — Légumes vivaces et fraisiers

Comparer durée d’établissement, durée de vie productive et contrôle des organes de propagation.


### P12-0117 — Ail des ours (*Allium ursinum*)

- family: Amaryllidaceae

- habit: vivace bulbeuse

- habitat_candidate: sous-bois frais, lumière printanière

- phenology_candidate: feuilles printemps puis dormance

- propagation_candidate: plants de provenance contrôlée

- uses_candidate: culture condimentaire sous identification experte

- risk_notes: confusion mortelle avec colchique ou muguet; pas de cueillette guidée par catalogue

- priority_measurements: identité experte, couverture, phénologie

Pistes : S12-08, S12-12, S12-22


### P12-0036 — Artichaut / cardon (*Cynara cardunculus*)

- family: Asteraceae

- habit: herbacée vivace

- habitat_candidate: soleil, sol profond, climat compatible

- phenology_candidate: capitules ou côtes selon groupe cultivé

- propagation_candidate: œilletons ou semis selon cultivar

- uses_candidate: artichaut: capitules; cardon: pétioles

- risk_notes: gel, distinction des groupes, épines

- priority_measurements: cultivar, survie hivernale, récolte spécifique

Pistes : S12-08, S12-12


### P12-0035 — Asperge (*Asparagus officinalis*)

- family: Asparagaceae

- habit: herbacée vivace

- habitat_candidate: soleil, sol profond drainé

- phenology_candidate: turions au printemps

- propagation_candidate: griffes ou semis

- uses_candidate: légume vivace

- risk_notes: attendre établissement; baies non alimentaires, drainage

- priority_measurements: turions marchands, vigueur après récolte

Pistes : S12-08, S12-12


### P12-0039 — Ciboule (*Allium fistulosum*)

- family: Amaryllidaceae

- habit: vivace en touffe

- habitat_candidate: soleil, sol drainé frais

- phenology_candidate: feuilles printemps-automne

- propagation_candidate: semis, division

- uses_candidate: légume-condiment

- risk_notes: ravageurs des Allium, rotation

- priority_measurements: talles, repousse, masse comestible

Pistes : S12-08, S12-12


### P12-0038 — Ciboulette (*Allium schoenoprasum*)

- family: Amaryllidaceae

- habit: vivace bulbeuse

- habitat_candidate: soleil à mi-ombre, sol frais

- phenology_candidate: feuilles saison de croissance, fleurs printemps-été

- propagation_candidate: division, semis

- uses_candidate: condiment, fleurs pour insectes

- risk_notes: allergies possibles; toxicité des Allium pour animaux domestiques

- priority_measurements: repousse, floraison, masse de feuilles

Pistes : S12-08, S12-12


### P12-0118 — Fraisier cultivé (*Fragaria × ananassa*)

- family: Rosaceae

- habit: vivace stolonifère hybride

- habitat_candidate: soleil, sol frais drainé

- phenology_candidate: fruits selon remontance

- propagation_candidate: stolons de plants sains

- uses_candidate: fruits, couverture basse temporaire

- risk_notes: botrytis, virus, renouvellement

- priority_measurements: rendement sain, remontance, densité

Pistes : S12-08, S12-12


### P12-0040 — Oseille commune (*Rumex acetosa*)

- family: Polygonaceae

- habit: herbacée vivace

- habitat_candidate: sol frais, soleil à mi-ombre

- phenology_candidate: feuilles jeunes au printemps

- propagation_candidate: semis, division

- uses_candidate: légume-feuille acidulé

- risk_notes: oxalates; ne pas recommander en grandes quantités

- priority_measurements: repousse, qualité des feuilles, montaison

Pistes : S12-08, S12-12


### P12-0042 — Raifort (*Armoracia rusticana*)

- family: Brassicaceae

- habit: vivace racinaire

- habitat_candidate: soleil à mi-ombre, sol profond frais

- phenology_candidate: racines automne-hiver

- propagation_candidate: fragments racinaires contrôlés

- uses_candidate: condiment

- risk_notes: repousse difficile à éliminer, irritant

- priority_measurements: diamètre racines, repousses hors zone

Pistes : S12-08, S12-12


### P12-0037 — Rhubarbe cultivée (*Rheum × hybridum*)

- family: Polygonaceae

- habit: herbacée vivace hybride

- habitat_candidate: sol frais profond, mi-ombre possible

- phenology_candidate: pétioles printemps-début été

- propagation_candidate: division de souche

- uses_candidate: pétioles culinaires

- risk_notes: feuilles toxiques; identification du matériel cultivé

- priority_measurements: nombre de pétioles, vigueur de souche

Pistes : S12-08, S12-12


### P12-0041 — Topinambour (*Helianthus tuberosus*)

- family: Asteraceae

- habit: vivace tubéreuse

- habitat_candidate: soleil, sol meuble

- phenology_candidate: tubercules automne-hiver

- propagation_candidate: tubercules sains

- uses_candidate: tubercule, biomasse

- risk_notes: forte persistance des tubercules, inuline parfois mal tolérée

- priority_measurements: rendement net, extension hors planche

Pistes : S12-08, S12-12


## 12.14 — Cultures potagères

Identifier le groupe cultivé, le cycle, les rotations sanitaires et le rendement comestible. Les calendriers varient selon le site.


### P12-0055 — Ail cultivé (*Allium sativum*)

- family: Amaryllidaceae

- habit: bulbeuse

- habitat_candidate: soleil, sol drainé

- phenology_candidate: bulbes été

- propagation_candidate: caïeux sains

- uses_candidate: bulbe condimentaire

- risk_notes: pourritures, virus, rotation Allium

- priority_measurements: calibre, état sanitaire, pertes en stockage

Pistes : S12-11, S12-12, S12-13


### P12-0046 — Betterave / blette (*Beta vulgaris*)

- family: Amaranthaceae

- habit: bisannuelle cultivée en annuelle

- habitat_candidate: soleil, sol frais

- phenology_candidate: racines ou feuilles selon groupe

- propagation_candidate: semis

- uses_candidate: racine ou feuilles, selon cultivar

- risk_notes: montaison, confusion des groupes, oxalates

- priority_measurements: groupe cultivé, masse par organe

Pistes : S12-11, S12-12, S12-13


### P12-0045 — Carotte cultivée (*Daucus carota*)

- family: Apiaceae

- habit: bisannuelle cultivée en annuelle

- habitat_candidate: sol meuble sans obstacles

- phenology_candidate: racines été-hiver

- propagation_candidate: semis direct

- uses_candidate: racine

- risk_notes: mouche, levée lente, confusion des Apiacées sauvages

- priority_measurements: levée, calibre, racines déclassées

Pistes : S12-11, S12-12, S12-13


### P12-0047 — Choux cultivés (*Brassica oleracea*)

- family: Brassicaceae

- habit: bisannuelle ou annuelle selon groupe

- habitat_candidate: soleil, sol fertile frais

- phenology_candidate: récolte variable selon groupe

- propagation_candidate: semis, plants

- uses_candidate: feuilles, inflorescences ou tiges selon cultivar

- risk_notes: hernie, piérides, rotation; une espèce plusieurs cultures

- priority_measurements: groupe cultivé, taux marchand

Pistes : S12-11, S12-12, S12-13


### P12-0053 — Concombre (*Cucumis sativus*)

- family: Cucurbitaceae

- habit: annuelle grimpante

- habitat_candidate: soleil, chaleur, humidité régulière

- phenology_candidate: été

- propagation_candidate: semis, plants

- uses_candidate: fruit

- risk_notes: oïdium, amertume, distinction parthénocarpie

- priority_measurements: rendement par semaine, pertes

Pistes : S12-11, S12-12, S12-13


### P12-0051 — Courgette / certaines courges (*Cucurbita pepo*)

- family: Cucurbitaceae

- habit: annuelle rampante ou buissonnante

- habitat_candidate: soleil, chaleur, eau

- phenology_candidate: été-automne

- propagation_candidate: semis après protection du froid

- uses_candidate: fruits selon cultivar

- risk_notes: courges amères à jeter; pollinisation et hybridation des semences

- priority_measurements: type de fruit, kg/plant, amertume signalée

Pistes : S12-11, S12-12, S12-13, S12-23


### P12-0058 — Céleri branche / rave (*Apium graveolens*)

- family: Apiaceae

- habit: bisannuelle cultivée en annuelle

- habitat_candidate: sol frais, fertilité, eau

- phenology_candidate: fin été-automne

- propagation_candidate: semis, plants

- uses_candidate: pétioles ou organe renflé selon groupe

- risk_notes: allergène, montaison, septoriose

- priority_measurements: groupe cultivé, rendement, eau

Pistes : S12-11, S12-12, S12-13


### P12-0049 — Laitue (*Lactuca sativa*)

- family: Asteraceae

- habit: annuelle

- habitat_candidate: soleil à mi-ombre en été, sol frais

- phenology_candidate: successions hors fortes chaleurs

- propagation_candidate: semis ou plants

- uses_candidate: feuilles

- risk_notes: montaison, limaces, chaleur

- priority_measurements: temps de cycle, taux de pommes commercialisables

Pistes : S12-11, S12-12, S12-13


### P12-0048 — Navet / chou chinois (*Brassica rapa*)

- family: Brassicaceae

- habit: annuelle ou bisannuelle

- habitat_candidate: sol frais, lumière

- phenology_candidate: cycles printemps-automne

- propagation_candidate: semis

- uses_candidate: racines ou feuilles selon groupe

- risk_notes: montaison, altises, hernie

- priority_measurements: groupe, durée du cycle, dégâts

Pistes : S12-11, S12-12, S12-13


### P12-0054 — Oignon (*Allium cepa*)

- family: Amaryllidaceae

- habit: bisannuelle cultivée en annuelle

- habitat_candidate: soleil, sol drainé

- phenology_candidate: bulbes été selon photopériode

- propagation_candidate: semis, bulbilles

- uses_candidate: bulbe, condiment

- risk_notes: montaison, mildiou, conservation après séchage

- priority_measurements: type jours longs/courts, matière sèche, pertes

Pistes : S12-11, S12-12, S12-13


### P12-0057 — Panais (*Pastinaca sativa*)

- family: Apiaceae

- habit: bisannuelle

- habitat_candidate: sol meuble profond

- phenology_candidate: racines automne-hiver

- propagation_candidate: semis direct de semence récente

- uses_candidate: racine

- risk_notes: sève photosensibilisante, confusion sauvage

- priority_measurements: levée, racines saines, durée de culture

Pistes : S12-11, S12-12, S12-13


### P12-0056 — Poireau (groupe cultivé) (*Allium ampeloprasum*)

- family: Amaryllidaceae

- habit: bisannuelle

- habitat_candidate: sol profond frais, lumière

- phenology_candidate: récolte été-hiver selon variété

- propagation_candidate: semis, plants

- uses_candidate: fût et feuilles

- risk_notes: teigne, mouche mineuse, rouille

- priority_measurements: groupe cultivé, diamètre du fût

Pistes : S12-11, S12-12, S12-13


### P12-0044 — Pomme de terre (*Solanum tuberosum*)

- family: Solanaceae

- habit: annuelle de culture, tubéreuse

- habitat_candidate: sol meuble drainé, lumière

- phenology_candidate: plantation printemps, récolte été-automne

- propagation_candidate: plants tubercules certifiés

- uses_candidate: tubercules, amidon

- risk_notes: mildiou, glycoalcaloïdes; écarter tubercules verts ou amers

- priority_measurements: kg/m², pertes, stockage

Pistes : S12-11, S12-12, S12-13


### P12-0052 — Potiron et certaines courges (*Cucurbita maxima*)

- family: Cucurbitaceae

- habit: annuelle rampante

- habitat_candidate: soleil, chaleur, espace

- phenology_candidate: fruits mûrs automne

- propagation_candidate: semis

- uses_candidate: fruits, graines de variétés adaptées

- risk_notes: courges amères à jeter, gel et blessures de stockage

- priority_measurements: surface occupée, poids, durée de conservation

Pistes : S12-11, S12-12, S12-13, S12-23


### P12-0043 — Tomate (*Solanum lycopersicum*)

- family: Solanaceae

- habit: annuelle de culture

- habitat_candidate: soleil, chaleur, sol drainé

- phenology_candidate: cycle estival, fruits jusqu'au froid

- propagation_candidate: semis, plants ou greffe

- uses_candidate: fruit

- risk_notes: mildiou, gel, parties vertes non alimentaires

- priority_measurements: rendement, pertes, jours de culture

Pistes : S12-11, S12-12, S12-13


### P12-0050 — Épinard (*Spinacia oleracea*)

- family: Amaranthaceae

- habit: annuelle

- habitat_candidate: sol frais, saisons douces

- phenology_candidate: printemps et automne selon climat

- propagation_candidate: semis

- uses_candidate: feuilles

- risk_notes: montaison sous chaleur/jours longs, oxalates

- priority_measurements: date de montaison, rendement par coupe

Pistes : S12-11, S12-12, S12-13


## 12.15 — Grains, légumineuses et oléagineux

Mesurer les récoltes sèches, le taux de décorticage et les pertes. Séparer production alimentaire et couvert.


### P12-0065 — Avoine cultivée (*Avena sativa*)

- family: Poaceae

- habit: annuelle céréalière

- habitat_candidate: saison fraîche, sol drainé

- phenology_candidate: printemps-été selon variété

- propagation_candidate: semis

- uses_candidate: grain, couvert, fourrage selon conduite

- risk_notes: grain vêtu, maladies, contaminants

- priority_measurements: rendement décortiqué, matière sèche

Pistes : S12-13, S12-14, S12-15


### P12-0066 — Blé tendre (*Triticum aestivum*)

- family: Poaceae

- habit: annuelle céréalière

- habitat_candidate: soleil, sol drainé

- phenology_candidate: cycle hiver ou printemps

- propagation_candidate: semis

- uses_candidate: farine, paille

- risk_notes: gluten, fusarioses, mycotoxines, verse

- priority_measurements: grain sec, qualité boulangère, analyses

Pistes : S12-13, S12-14, S12-15


### P12-0061 — Fève (*Vicia faba*)

- family: Fabaceae

- habit: annuelle

- habitat_candidate: saison fraîche, sol frais drainé

- phenology_candidate: printemps-début été

- propagation_candidate: semis

- uses_candidate: graines, symbiose azotée

- risk_notes: favisme chez personnes déficitaires en G6PD; pucerons

- priority_measurements: rendement, nodulation, verse

Pistes : S12-13, S12-14, S12-15


### P12-0059 — Haricot commun (*Phaseolus vulgaris*)

- family: Fabaceae

- habit: annuelle naine ou grimpante

- habitat_candidate: soleil, sol réchauffé drainé

- phenology_candidate: gousses été ou grains secs automne

- propagation_candidate: semis

- uses_candidate: gousses/grains, fixation symbiotique potentielle

- risk_notes: grains crus/insuffisamment cuits toxiques; nodulation variable

- priority_measurements: type, rendement sec, nodulation

Pistes : S12-13, S12-14, S12-15


### P12-0062 — Lentille cultivée (*Lens culinaris*)

- family: Fabaceae

- habit: annuelle

- habitat_candidate: soleil, sol drainé, maturité sèche

- phenology_candidate: cycle printemps-été

- propagation_candidate: semis

- uses_candidate: grains secs, symbiose azotée

- risk_notes: verse, humidité à maturité

- priority_measurements: rendement sec, taux d'impuretés

Pistes : S12-13, S12-14, S12-15


### P12-0068 — Lin cultivé (*Linum usitatissimum*)

- family: Linaceae

- habit: annuelle

- habitat_candidate: soleil, climat tempéré, sol drainé

- phenology_candidate: printemps-été

- propagation_candidate: semis

- uses_candidate: fibre ou graines selon variété

- risk_notes: usage alimentaire soumis à conditions; verse

- priority_measurements: type huile/fibre, rendement sec, qualité

Pistes : S12-13, S12-14, S12-15


### P12-0060 — Pois cultivé (*Pisum sativum*)

- family: Fabaceae

- habit: annuelle

- habitat_candidate: saisons fraîches, sol drainé

- phenology_candidate: printemps-début été

- propagation_candidate: semis

- uses_candidate: pois frais ou secs, symbiose azotée

- risk_notes: chaleur, ascochytose, rotation légumineuses

- priority_measurements: rendement sec/frais distinct, nodules

Pistes : S12-13, S12-14, S12-15


### P12-0063 — Sarrasin (*Fagopyrum esculentum*)

- family: Polygonaceae

- habit: annuelle

- habitat_candidate: sol drainé, hors gel

- phenology_candidate: cycle court estival

- propagation_candidate: semis

- uses_candidate: grain, couvert rapide, fleurs

- risk_notes: gel, égrenage, allergie possible

- priority_measurements: rendement décortiqué, floraison, couverture

Pistes : S12-13, S12-14, S12-15


### P12-0064 — Seigle (*Secale cereale*)

- family: Poaceae

- habit: annuelle céréalière

- habitat_candidate: soleil, sol drainé, saison fraîche

- phenology_candidate: semis automne souvent, récolte été

- propagation_candidate: semis

- uses_candidate: grain, couvert hivernal, biomasse

- risk_notes: ergot, verse, gestion de résidus

- priority_measurements: grain sec, biomasse, contaminants

Pistes : S12-13, S12-14, S12-15


### P12-0067 — Tournesol (*Helianthus annuus*)

- family: Asteraceae

- habit: annuelle

- habitat_candidate: soleil, chaleur, sol drainé

- phenology_candidate: floraison été, graines fin été

- propagation_candidate: semis

- uses_candidate: huile, graines, fleurs

- risk_notes: oiseaux, sclérotinia, maturité

- priority_measurements: huile extractible, rendement sec, pertes

Pistes : S12-13, S12-14, S12-15


## 12.16 — Couverts, fourrages et biomasse

Évaluer la compétition, la destruction, la biomasse et la nodulation. Aucune fixation ni restitution chiffrée n’est supposée.


### P12-0078 — Consoude officinale (*Symphytum officinale*)

- family: Boraginaceae

- habit: vivace

- habitat_candidate: sol frais à humide, soleil à mi-ombre

- phenology_candidate: fleurs printemps-été, repousse après coupe

- propagation_candidate: division contrôlée

- uses_candidate: biomasse, fleurs

- risk_notes: alcaloïdes pyrrolizidiniques; pas d'usage alimentaire, expansion

- priority_measurements: MS récoltée, analyses NPK, rejets

Pistes : S12-14, S12-15, S12-16


### P12-0077 — Fraisier des bois (*Fragaria vesca*)

- family: Rosaceae

- habit: vivace stolonifère

- habitat_candidate: lisière claire, sol frais

- phenology_candidate: fruits printemps-été selon souche

- propagation_candidate: stolons, semis

- uses_candidate: fruits, couverture basse

- risk_notes: concurrence, sensibilité sécheresse, qualité sanitaire

- priority_measurements: couverture %, fruits sains, expansion

Pistes : S12-14, S12-15, S12-16


### P12-0074 — Lotier corniculé (*Lotus corniculatus*)

- family: Fabaceae

- habit: vivace

- habitat_candidate: soleil, sols plutôt drainés

- phenology_candidate: floraison printemps-été

- propagation_candidate: semis

- uses_candidate: couvert, fleurs, fixation potentielle

- risk_notes: installation lente, concurrence des graminées

- priority_measurements: couverture, persistance, floraison

Pistes : S12-14, S12-15, S12-16


### P12-0072 — Luzerne (*Medicago sativa*)

- family: Fabaceae

- habit: vivace

- habitat_candidate: sol profond drainé, plutôt non acide

- phenology_candidate: plusieurs coupes saison

- propagation_candidate: semis, inoculation si nécessaire

- uses_candidate: fourrage, symbiose azotée

- risk_notes: asphyxie, acidité, météorisation; pas de ration universelle

- priority_measurements: MS par coupe, état des nodules

Pistes : S12-14, S12-15, S12-16


### P12-0076 — Moutarde blanche (*Sinapis alba*)

- family: Brassicaceae

- habit: annuelle

- habitat_candidate: soleil, sol drainé

- phenology_candidate: cycle court hors gel marqué

- propagation_candidate: semis

- uses_candidate: couvert rapide, piégeage de N minéral

- risk_notes: rotation choux, grenaison, pas de fixation

- priority_measurements: N absorbé, couverture, date de destruction

Pistes : S12-14, S12-15, S12-16


### P12-0075 — Phacélie (*Phacelia tanacetifolia*)

- family: Boraginaceae

- habit: annuelle

- habitat_candidate: soleil, sol drainé

- phenology_candidate: floraison selon date de semis

- propagation_candidate: semis

- uses_candidate: couvert, nectar/pollen candidats

- risk_notes: gel, auto-semis; ne fixe pas l'azote

- priority_measurements: biomasse, couverture, visites

Pistes : S12-14, S12-15, S12-16


### P12-0069 — Trèfle blanc (*Trifolium repens*)

- family: Fabaceae

- habit: vivace stolonifère

- habitat_candidate: sol frais, soleil à mi-ombre

- phenology_candidate: floraison saison de croissance

- propagation_candidate: semis

- uses_candidate: couverture, symbiose azotée, fleurs

- risk_notes: concurrence hydrique, météorisation au pâturage selon conduite

- priority_measurements: couverture %, biomasse, nodules

Pistes : S12-14, S12-15, S12-16


### P12-0071 — Trèfle incarnat (*Trifolium incarnatum*)

- family: Fabaceae

- habit: annuelle

- habitat_candidate: soleil, sol drainé

- phenology_candidate: automne-printemps selon climat

- propagation_candidate: semis

- uses_candidate: couvert et floraison, fixation potentielle

- risk_notes: destruction avant grenaison selon objectif, gel variable

- priority_measurements: biomasse à destruction, nodulation

Pistes : S12-14, S12-15, S12-16


### P12-0070 — Trèfle violet (*Trifolium pratense*)

- family: Fabaceae

- habit: vivace de courte durée

- habitat_candidate: sol frais drainé, soleil

- phenology_candidate: fleurs printemps-été

- propagation_candidate: semis

- uses_candidate: fourrage, couvert, fixation potentielle

- risk_notes: persistance variable, rotation, pâturage à gérer

- priority_measurements: MS/ha, nodulation, pérennité

Pistes : S12-14, S12-15, S12-16


### P12-0073 — Vesce velue (*Vicia villosa*)

- family: Fabaceae

- habit: annuelle

- habitat_candidate: sol drainé, lumière

- phenology_candidate: couvert hivernal selon climat

- propagation_candidate: semis

- uses_candidate: couvert, biomasse, fixation potentielle

- risk_notes: grenaison et destruction, toxicité animale possible; pas d'usage fourrager automatique

- priority_measurements: biomasse, taux de destruction, nodulation

Pistes : S12-14, S12-15, S12-16


## 12.17 — Plantes aromatiques et PPAM

Séparer plante fraîche, sèche, extrait et huile essentielle. Aucune indication thérapeutique ni posologie.


### P12-0088 — Aneth (*Anethum graveolens*)

- family: Apiaceae

- habit: annuelle

- habitat_candidate: soleil, drainage

- phenology_candidate: feuilles puis ombelles été

- propagation_candidate: semis direct

- uses_candidate: aromate, fleurs pour insectes

- risk_notes: montaison et auto-semis, confusion en sauvage

- priority_measurements: date floraison, masse feuilles/graines

Pistes : S12-12, S12-20, S12-21


### P12-0086 — Basilic (*Ocimum basilicum*)

- family: Lamiaceae

- habit: annuelle de culture

- habitat_candidate: chaleur, soleil, sol frais

- phenology_candidate: été, gel sensible

- propagation_candidate: semis, bouture

- uses_candidate: aromate

- risk_notes: mildiou, froid, montée à fleurs

- priority_measurements: masse par coupe, pertes

Pistes : S12-12, S12-20, S12-21


### P12-0085 — Lavande vraie (*Lavandula angustifolia*)

- family: Lamiaceae

- habit: sous-arbrisseau

- habitat_candidate: soleil, sol très drainé

- phenology_candidate: fleurs été

- propagation_candidate: bouture pour cultivar

- uses_candidate: fleurs, parfum, ressource florale

- risk_notes: humidité hivernale, distinction lavandin

- priority_measurements: masse sèche, floraison, survie

Pistes : S12-12, S12-20, S12-21


### P12-0084 — Menthe poivrée (*Mentha × piperita*)

- family: Lamiaceae

- habit: hybride vivace rhizomateux

- habitat_candidate: sol frais, lumière à mi-ombre

- phenology_candidate: fleurs été

- propagation_candidate: division, bouture

- uses_candidate: aromatique

- risk_notes: expansion, identité clonale; huile essentielle non équivalente à feuille

- priority_measurements: surface colonisée, masse sèche

Pistes : S12-12, S12-20, S12-21


### P12-0083 — Mélisse (*Melissa officinalis*)

- family: Lamiaceae

- habit: vivace

- habitat_candidate: soleil doux à mi-ombre, sol frais

- phenology_candidate: fleurs été

- propagation_candidate: division, semis

- uses_candidate: aromatique, fleurs

- risk_notes: auto-semis, qualité après séchage; usage médicinal distinct

- priority_measurements: biomasse sèche, expansion

Pistes : S12-12, S12-20, S12-21


### P12-0082 — Origan commun (*Origanum vulgare*)

- family: Lamiaceae

- habit: vivace

- habitat_candidate: soleil, sol drainé

- phenology_candidate: fleurs été

- propagation_candidate: semis, division, bouture

- uses_candidate: aromate, ressources florales

- risk_notes: qualité aromatique dépend de souche; expansion

- priority_measurements: masse sèche, floraison

Pistes : S12-12, S12-20, S12-21


### P12-0087 — Persil (*Petroselinum crispum*)

- family: Apiaceae

- habit: bisannuelle

- habitat_candidate: sol frais, soleil à mi-ombre

- phenology_candidate: feuilles année 1, fleurs année 2

- propagation_candidate: semis

- uses_candidate: aromate

- risk_notes: confusions graves avec Apiacées sauvages; uniquement matériel identifié

- priority_measurements: levée, masse par coupe

Pistes : S12-12, S12-20, S12-21


### P12-0081 — Romarin (*Salvia rosmarinus*)

- family: Lamiaceae

- habit: arbuste persistant

- habitat_candidate: soleil, drainage, hiver doux ou abrité

- phenology_candidate: floraison variable avec climat

- propagation_candidate: bouture

- uses_candidate: aromate, fleurs

- risk_notes: gel humide; ancien nom Rosmarinus officinalis

- priority_measurements: survie hiver, biomasse sèche

Pistes : S12-12, S12-20, S12-21


### P12-0080 — Sauge officinale (*Salvia officinalis*)

- family: Lamiaceae

- habit: sous-arbrisseau

- habitat_candidate: soleil, sol drainé

- phenology_candidate: feuillage persistant ou semi-persistant, fleurs printemps-été

- propagation_candidate: bouture

- uses_candidate: condiment, ressource florale

- risk_notes: pas d'inférence de répulsion; préparations concentrées à encadrer

- priority_measurements: biomasse sèche, chémotype si pertinent

Pistes : S12-12, S12-20, S12-21


### P12-0079 — Thym commun (*Thymus vulgaris*)

- family: Lamiaceae

- habit: sous-arbrisseau

- habitat_candidate: soleil, sol sec drainé

- phenology_candidate: fleurs printemps-été

- propagation_candidate: bouture, semis

- uses_candidate: aromate, fleurs

- risk_notes: excès d'eau; huile essentielle distincte du condiment

- priority_measurements: masse sèche, survie hiver, floraison

Pistes : S12-12, S12-20, S12-21


## 12.18 — Fleurs, PPAM et sentinelles toxiques

Une ressource florale ne garantit pas une régulation des ravageurs. Les sentinelles toxiques ne sont pas des recommandations.


### P12-0090 — Achillée millefeuille (*Achillea millefolium*)

- family: Asteraceae

- habit: vivace

- habitat_candidate: soleil, sol drainé

- phenology_candidate: fleurs été

- propagation_candidate: division, semis

- uses_candidate: habitat et ressources florales candidates

- risk_notes: complexe taxonomique, allergie, expansion

- priority_measurements: identité, floraison, couverture

Pistes : S12-16, S12-20, S12-21, S12-30


### P12-0092 — Bleuet des champs (*Centaurea cyanus*)

- family: Asteraceae

- habit: annuelle

- habitat_candidate: soleil, sol ouvert

- phenology_candidate: floraison printemps-été

- propagation_candidate: semis

- uses_candidate: ressource florale, fleur coupée

- risk_notes: provenance locale, herbicides, auto-semis

- priority_measurements: densité, durée floraison

Pistes : S12-16, S12-20, S12-21, S12-30


### P12-0093 — Bourrache (*Borago officinalis*)

- family: Boraginaceae

- habit: annuelle

- habitat_candidate: soleil, sol drainé frais

- phenology_candidate: floraison été

- propagation_candidate: semis

- uses_candidate: ressource florale candidate

- risk_notes: alcaloïdes pyrrolizidiniques; ne pas recommander ingestion, auto-semis

- priority_measurements: floraison, visites, extension

Pistes : S12-16, S12-20, S12-21, S12-30


### P12-0120 — Colchique d'automne (*Colchicum autumnale*)

- family: Colchicaceae

- habit: vivace à corme

- habitat_candidate: prairie fraîche

- phenology_candidate: feuilles printemps, fleurs automne

- propagation_candidate: observation uniquement dans ce catalogue

- uses_candidate: sentinelle toxicologique, pas de recommandation de culture

- risk_notes: toxique potentiellement mortel; confusion avec ail des ours

- priority_measurements: identité experte, localisation, exclusion des récoltes

Pistes : S12-16, S12-20, S12-21, S12-22, S12-30


### P12-0119 — Digitale pourpre (*Digitalis purpurea*)

- family: Plantaginaceae

- habit: bisannuelle ou courte vivace

- habitat_candidate: lisière claire, sol drainé

- phenology_candidate: rosette puis hampe florale

- propagation_candidate: observation de populations, pas de diffusion près de cultures alimentaires

- uses_candidate: ressource florale potentielle; sentinelle toxicologique

- risk_notes: toutes parties toxiques; aucune utilisation alimentaire ou médicinale domestique

- priority_measurements: identité, emplacement, accès enfants/animaux

Pistes : S12-16, S12-20, S12-21, S12-30


### P12-0091 — Matricaire camomille (*Matricaria chamomilla*)

- family: Asteraceae

- habit: annuelle

- habitat_candidate: soleil, sol drainé

- phenology_candidate: capitules printemps-été

- propagation_candidate: semis

- uses_candidate: PPAM, fleurs

- risk_notes: synonymes à réconcilier, allergies; pas de posologie

- priority_measurements: masse de capitules secs, identité

Pistes : S12-16, S12-20, S12-21, S12-30


### P12-0095 — Millepertuis perforé (*Hypericum perforatum*)

- family: Hypericaceae

- habit: vivace

- habitat_candidate: soleil, sol drainé

- phenology_candidate: fleurs été

- propagation_candidate: semis, division

- uses_candidate: PPAM, ressources florales

- risk_notes: interactions médicamenteuses majeures, photosensibilisation; pas d'automédication

- priority_measurements: identité, biomasse, expansion

Pistes : S12-16, S12-20, S12-21, S12-28, S12-30


### P12-0096 — Salicaire commune (*Lythrum salicaria*)

- family: Lythraceae

- habit: vivace

- habitat_candidate: sol humide, soleil

- phenology_candidate: fleurs été

- propagation_candidate: semis, division

- uses_candidate: ressource florale, habitat de rive

- risk_notes: statut local, propagation; ne pas introduire hors aire adaptée

- priority_measurements: densité, floraison, niveau d'eau

Pistes : S12-16, S12-20, S12-21, S12-30


### P12-0089 — Souci officinal (*Calendula officinalis*)

- family: Asteraceae

- habit: annuelle ou courte vivace selon climat

- habitat_candidate: soleil, sol drainé

- phenology_candidate: floraison prolongée hors gel fort

- propagation_candidate: semis

- uses_candidate: fleur, auxiliaires candidats, PPAM

- risk_notes: allergies Asteraceae; pas de promesse de contrôle ravageurs

- priority_measurements: nombre de fleurs, visites, masse sèche

Pistes : S12-16, S12-20, S12-21, S12-30


### P12-0094 — Échinacée pourpre (*Echinacea purpurea*)

- family: Asteraceae

- habit: vivace

- habitat_candidate: soleil, sol drainé

- phenology_candidate: fleurs été-automne

- propagation_candidate: semis, division

- uses_candidate: ornement, PPAM, fleurs

- risk_notes: allergies et précautions médicinales; identité

- priority_measurements: survie, biomasse, floraison

Pistes : S12-16, S12-20, S12-21, S12-30


## 12.19 — Plantes aquatiques et de berge

Contrôler la provenance, la profondeur, l’hydrologie et le statut local avant toute introduction. Éviter la diffusion hors bassin.


### P12-0099 — Iris des marais (*Iris pseudacorus*)

- family: Iridaceae

- habit: vivace rhizomateuse

- habitat_candidate: berge humide, soleil à mi-ombre

- phenology_candidate: fleurs printemps-été

- propagation_candidate: division en milieu contrôlé

- uses_candidate: habitat, ornement

- risk_notes: toxique, expansion importante, réglementation locale à vérifier

- priority_measurements: extension, floraison, profondeur

Pistes : S12-17, S12-18, S12-19


### P12-0097 — Jonc épars (*Juncus effusus*)

- family: Juncaceae

- habit: vivace en touffe

- habitat_candidate: sol saturé, berges

- phenology_candidate: tiges persistantes, floraison saison chaude

- propagation_candidate: division, semis

- uses_candidate: habitat, structure de rive

- risk_notes: extension, ne prouve pas épuration; pas de prélèvement sauvage non autorisé

- priority_measurements: densité, niveau d'eau, extension

Pistes : S12-17, S12-18, S12-19


### P12-0098 — Laîche des rives (*Carex riparia*)

- family: Cyperaceae

- habit: vivace rhizomateuse

- habitat_candidate: berge humide, faible profondeur

- phenology_candidate: croissance printemps-été

- propagation_candidate: division, plants

- uses_candidate: stabilisation candidate, habitat

- risk_notes: vigueur, concurrence, vérifier provenance

- priority_measurements: recouvrement, extension rhizomes

Pistes : S12-17, S12-18, S12-19


### P12-0100 — Massette à larges feuilles (*Typha latifolia*)

- family: Typhaceae

- habit: vivace rhizomateuse

- habitat_candidate: eau peu profonde, sol saturé

- phenology_candidate: croissance été, inflorescences persistantes

- propagation_candidate: division, plants

- uses_candidate: habitat, biomasse

- risk_notes: forte expansion; ne pas confondre avec solution d'assainissement certifiée

- priority_measurements: surface couverte, biomasse, niveau d'eau

Pistes : S12-17, S12-18, S12-19


### P12-0102 — Nénuphar blanc (*Nymphaea alba*)

- family: Nymphaeaceae

- habit: vivace aquatique enracinée

- habitat_candidate: eau calme, lumière

- phenology_candidate: feuilles flottantes et fleurs saison chaude

- propagation_candidate: plants de provenance autorisée

- uses_candidate: ombre aquatique, habitat

- risk_notes: statut de protection local, couverture excessive

- priority_measurements: profondeur, couverture, oxygène dissous

Pistes : S12-17, S12-18, S12-19


### P12-0104 — Petite lentille d'eau (*Lemna minor*)

- family: Araceae

- habit: flottante

- habitat_candidate: eau stagnante riche, lumière

- phenology_candidate: croissance rapide en saison douce

- propagation_candidate: multiplication végétative spontanée

- uses_candidate: indicateur et biomasse de surface

- risk_notes: prolifération, risque anoxie, pas d'usage alimentaire sur eau non contrôlée

- priority_measurements: couverture, O2 dissous, nutriments

Pistes : S12-17, S12-18, S12-19


### P12-0103 — Populage des marais (*Caltha palustris*)

- family: Ranunculaceae

- habit: vivace

- habitat_candidate: berge humide, soleil à mi-ombre

- phenology_candidate: fleurs printemps

- propagation_candidate: division, semis

- uses_candidate: habitat de rive, fleurs

- risk_notes: plante toxique, ne pas ingérer; protection locale

- priority_measurements: survie, niveau d'eau, floraison

Pistes : S12-17, S12-18, S12-19


### P12-0101 — Roseau commun (*Phragmites australis*)

- family: Poaceae

- habit: vivace rhizomateuse

- habitat_candidate: zone humide, lumière

- phenology_candidate: tiges annuelles, rhizomes persistants

- propagation_candidate: plants adaptés, division contrôlée

- uses_candidate: habitat, biomasse, filtration sous conception spécialisée

- risk_notes: extension forte, risque hydrologique; pas d'efficacité d'épuration garantie

- priority_measurements: densité, extension, qualité d'eau mesurée

Pistes : S12-17, S12-18, S12-19


## 12.20 — Champignons cultivés et mycorhiziens

Règne distinct des plantes. La souche, le substrat et la maîtrise des contaminations priment sur un rendement théorique.


### P12-0109 — Champignon de Paris (*Agaricus bisporus*)

- family: Agaricaceae

- habit: champignon saprotrophe

- habitat_candidate: compost spécialisé et couche de gobetage

- phenology_candidate: cycles contrôlés

- propagation_candidate: blanc et substrat professionnel

- uses_candidate: sporophores

- risk_notes: maîtrise hygiène, température et contamination; pas de cueillette sauvage

- priority_measurements: kg/m², taux de contamination, énergie

Pistes : S12-25, S12-26, S12-27


### P12-0108 — Hydne hérisson (*Hericium erinaceus*)

- family: Hericiaceae

- habit: champignon lignicole

- habitat_candidate: bois feuillu ou blocs préparés

- phenology_candidate: fructification selon souche

- propagation_candidate: blanc certifié

- uses_candidate: production de sporophores cultivés

- risk_notes: ne pas prélever en nature; statut de protection local, pas d'allégation santé

- priority_measurements: rendement par bloc, contamination

Pistes : S12-25, S12-26, S12-27


### P12-0106 — Pleurote en huître (*Pleurotus ostreatus*)

- family: Pleurotaceae

- habit: champignon saprotrophe

- habitat_candidate: substrat lignocellulosique préparé

- phenology_candidate: cycles de fructification selon souche

- propagation_candidate: blanc sur substrat préparé

- uses_candidate: sporophores, valorisation de résidus propres

- risk_notes: contaminations, spores en local fermé; ventilation

- priority_measurements: rendement biologique, taux de lots contaminés

Pistes : S12-25, S12-26, S12-27


### P12-0105 — Shiitaké (*Lentinula edodes*)

- family: Omphalotaceae

- habit: champignon saprotrophe

- habitat_candidate: bois feuillu ou substrat formulé, humidité contrôlée

- phenology_candidate: fructification selon souche et température

- propagation_candidate: blanc certifié sur bois ou blocs

- uses_candidate: production de sporophores, valorisation du bois

- risk_notes: contamination, cuisson appropriée, réaction cutanée possible

- priority_measurements: kg frais/kg substrat sec, temps d'incubation

Pistes : S12-25, S12-26, S12-27


### P12-0107 — Strophaire à anneau rugueux (*Stropharia rugosoannulata*)

- family: Strophariaceae

- habit: champignon saprotrophe

- habitat_candidate: copeaux propres, humidité, extérieur

- phenology_candidate: fructification variable selon météo

- propagation_candidate: blanc identifié sur lit de copeaux

- uses_candidate: production fongique et décomposition

- risk_notes: confusions avec autres champignons, aucune identification par fiche

- priority_measurements: kg/m², durée de colonisation, identité vérifiée

Pistes : S12-25, S12-26, S12-27


### P12-0110 — Truffe noire du Périgord (*Tuber melanosporum*)

- family: Tuberaceae

- habit: champignon ectomycorhizien

- habitat_candidate: hôte compatible, sol et climat adaptés

- phenology_candidate: production pluriannuelle incertaine

- propagation_candidate: plants mycorhizés contrôlés

- uses_candidate: diversification à long terme

- risk_notes: aucun rendement garanti; contrôle des mycorhizes et contexte pédoclimatique

- priority_measurements: colonisation, pH, survie hôtes, récolte

Pistes : S12-25, S12-26, S12-27


## Bibliographie

- S12-01 — Royal Botanic Gardens, Kew. Plants of the World Online : présentation du référentiel. https://powo.science.kew.org/about — Taxonomie des plantes vasculaires, cadre WCVP; aucune résolution individuelle exécutée

- S12-02 — World Flora Online. Download data. https://www.worldfloraonline.org/downloadData — Téléchargement de référentiel taxonomique

- S12-03 — GBIF. Species Matching. https://www.gbif.org/tool/35eY57p7P4ifcF5RF6SKRZ/species-matching — Réconciliation des noms, pas validation agronomique

- S12-04 — TDWG. Darwin Core List of Terms. https://dwc.tdwg.org/list/ — Interopérabilité taxons, événements et observations

- S12-05 — Kattge et al. (2020). TRY plant trait database – enhanced coverage and open access. https://doi.org/10.1111/gcb.14904 — Article de référence sur les mesures de traits, notice consultée

- S12-06 — Tichý et al. (2023). Ellenberg-type indicator values for European vascular plant species. https://doi.org/10.1111/jvs.13168 — Indicateurs harmonisés, 8 908 espèces; ne sont pas des tolérances absolues

- S12-07 — FloraVeg.EU. Download. https://www.floraveg.eu/download/ — Accès aux données écologiques européennes

- S12-08 — NC State Extension. Extension Gardener Plant Toolbox. https://plants.ces.ncsu.edu/ — Point d'accès horticole, contexte nord-américain; notices individuelles non extraites

- S12-09 — RHS. Fruit trees: choosing the best. https://www.rhs.org.uk/fruit/fruit-trees/choosing-the-best — Principes de pollinisation et choix des fruitiers

- S12-10 — RHS. Rootstocks for fruit. https://www.rhs.org.uk/fruit/fruit-trees/rootstocks — Repères de tailles par porte-greffe

- S12-11 — University of Minnesota Extension. Gardening in Minnesota. https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota — Guides cultures et petits fruits, climat continental nord-américain

- S12-12 — RHS. Grow your own fruit, vegetables & herbs. https://www.rhs.org.uk/advice/grow-your-own — Portail de guides horticoles

- S12-13 — GEVES. Catalogue officiel des espèces et variétés de plantes cultivées en France. https://www.geves.fr/catalogue/ — Identité variétale et information réglementaire, vérifier inscription réelle

- S12-14 — SARE (2007). Managing Cover Crops Profitably: Legume Cover Crops. https://www.sare.org/publications/managing-cover-crops-profitably/legume-cover-crops/ — Gestion et fonctions des légumineuses; contexte américain

- S12-15 — SARE (2007). Managing Cover Crops Profitably: Nonlegume Cover Crops. https://www.sare.org/publications/managing-cover-crops-profitably/nonlegume-cover-crops/ — Céréales et couverts non légumineux

- S12-16 — RHS. Plants for Pollinators. https://www.rhs.org.uk/science/research/plants-for-pollinators/ — Ressources florales et choix horticoles, pas preuve de bénéfice par paire

- S12-17 — RHS. Choosing Pond Plants. https://www.rhs.org.uk/ponds/pond-plants — Strates aquatiques et choix de plantes

- S12-18 — RHS. Aquatic Weeds. https://www.rhs.org.uk/weeds/aquatic-weeds — Vigueur et risques de propagation en bassin

- S12-19 — Commission européenne. Invasive alien species. https://environment.ec.europa.eu/topics/nature-and-biodiversity/invasive-alien-species_en — Cadre réglementaire UE, listes évolutives

- S12-20 — ANSES. Compléments alimentaires à base de plantes : meilleure information. https://www.anses.fr/fr/actualite/complements-alimentaires-base-plantes-meilleure-information-consommateurs — Précautions et interactions médicinales

- S12-21 — EMA. European Union monographs and list entries. https://www.ema.europa.eu/en/human-regulatory-overview/herbal-medicinal-products/european-union-monographs-list-entries — Monographies par substance et préparation

- S12-22 — ANSES. Gare aux confusions entre colchique et ail des ours. https://www.anses.fr/fr/article/gare-aux-confusions-entre-colchique-ail-ours — Risque de confusion potentiellement mortelle

- S12-23 — ANSES. Attention aux courges amères. https://www.anses.fr/fr/actualite/attention-aux-courges-ameres — Risque cucurbitacines

- S12-24 — ANSES. Marrons et châtaignes : éviter les confusions. https://www.anses.fr/fr/actualite/marrons-chataignes-comment-eviter-confusions — Confusion châtaigne et marron d'Inde

- S12-25 — Cornell Small Farms. Methods of Commercial Mushroom Cultivation. https://smallfarms.cornell.edu/resources/methods-of-commercial-mushroom-cultivation-in-the-northeastern-united-states/ — Méthodes de culture fongique, conditions à adapter

- S12-26 — Cornell Small Farms. Mycology 101. https://smallfarms.cornell.edu/resources/specialty-mushroom-cultivation/mycology-101-2/ — Saprotrophie et mycorhizes, distinction des modes trophiques

- S12-27 — ANSES. Cueillette des champignons : attention aux intoxications. https://www.anses.fr/fr/content/cueillette-des-champignons-attention-aux-intoxications — Risques alimentaires et identification

- S12-28 — EMA. Hyperici herba. https://www.ema.europa.eu/en/medicines/herbal/hyperici-herba-0 — Accès aux monographies et précautions sur le millepertuis

- S12-29 — TRY. Plant Trait Database. https://www.try-db.org/ — Portail de données et conditions de réutilisation

- S12-30 — ANSES. Confusion entre plantes toxiques et plantes comestibles. https://www.anses.fr/fr/article/confusion-entre-plantes-toxiques-plantes-comestibles — Toxicovigilance et précautions de cueillette