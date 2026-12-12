# Annexes détaillées — tome 10

Transcription textuelle des pages 35–56 du PDF ; consulter les CSV pour les tableaux structurés et les SVG pour les graphiques.

## Page 35

ANNEXE A / 01
Panier alimentaire de référence

Sept postes illustrent les arbitrages entre énergie, protéines, lipides, diversité et surface. Toutes les
valeurs de rendement et de composition ci-dessous sont des hypothèses arrondies. Les graines
oléagineuses sont comptées comme huile extraite uniquement ; le tourteau est exclu. Les noix sont
exprimées en masse décortiquée au rendement brut.

Produit
Surface m²
Y brut kg/m²
Fraction utile
Coeff. procédé
kg finaux

Céréales sèches
600
0,40
0,85
1,000
204,0

Légumineuses sèches
400
0,18
0,85
1,000
61,2

Pommes de terre
250
2,50
0,80
1,000
500,0

Oléagineux → huile
500
0,20
0,95
0,266
25,3

Légumes divers
350
2,00
0,80
1,000
560,0

Fruits frais
250
1,20
0,80
1,000
240,0

Noix décortiquées
250
0,15
0,75
1,000
28,1

Produit
kcal/kg
Prot. g/kg
Lip. g/kg
kcal/an

Céréales sèches
3 400
110
20
693 600

Légumineuses sèches
3 400
230
15
208 080

Pommes de terre
770
20
1
385 000

Oléagineux → huile
9 000
0
1 000
227 430

Légumes divers
350
15
2
196 000

Fruits frais
500
5
2
120 000

Noix décortiquées
6 500
150
650
182 812

Total : 2 600 m² nets ; 2 012 922 kcal ; 60,33 kg de protéines ; 50,65 kg de lipides. La fraction
foncière productive supposée est de 70 %, soit 3 714 m² bruts. Cette hypothèse englobe allées,
rotations et fonctions annexes dans ce modèle simplifié.

Les teneurs doivent être remplacées par des lignes Ciqual documentées (S10-02) et les rendements par des mesures.
Les acides gras, fibres, glucides, vitamines et minéraux ne sont pas calculés par ce panier.

## Page 36

ANNEXE A / 02
Répartition énergétique et nutritionnelle

Figure 10.01 — Contributions énergétiques simulées des sept postes. Création originale ; données panier.csv.

Le panier couvre 125,3 % du budget calorique de deux équivalents adultes, mais seulement 81,1 %
d’un objectif lipidique illustratif fixé à 35 % de l’énergie du besoin. Il fournit 60,3 kg de protéines
brutes, pour une référence de 42,4 kg/an (deux adultes de 70 kg, S10-04).

Ne pas confondre le taux calorique et la qualité du régime

Une mise à l’échelle visant exactement 100 % du besoin calorique réduit tous les postes. Elle ne
corrige donc pas mécaniquement le déficit lipidique. La part énergétique lipidique du panier reste
proche de 22,6 %, contre l’objectif fictif de 35 %. Les autres macronutriments et les micronutriments
doivent être analysés sur des aliments précisément identifiés.

Indicateur
Mode de calcul
Valeur pour deux adultes

Couverture calories
Énergie panier / 1 606 000
125,3 %

Couverture protéines brutes
Protéines / 42,413 kg
142,3 %

Couverture lipides
Lipides / 62,46 kg (cible fictive)
81,1 %

B12, iode, D, minéraux
Données manquantes
Non évalués

## Page 37

ANNEXE A / 03
Dimensionner différents foyers

La table met à l’échelle le panier constant pour atteindre une fraction de la demande énergétique
annuelle. Une surface foncière brute de 1 000 m² ne correspond pas nécessairement à 1 000 m² de
planches. Les résultats supposent 70 % de fraction productive ; changer cette fraction dans le modèle
selon le plan réel.

Éq. adultes
Cible %
Surface nette m²
Surface foncière m²
kcal/an
Lipides kg/an

1
25
259
370
200 750
5,1

1
50
519
741
401 500
10,1

1
75
778
1 111
602 250
15,2

1
100
1 037
1 482
803 000
20,2

2
25
519
741
401 500
10,1

2
50
1 037
1 482
803 000
20,2

2
75
1 556
2 223
1 204 500
30,3

2
100
2 074
2 963
1 606 000
40,4

4
25
1 037
1 482
803 000
20,2

4
50
2 074
2 963
1 606 000
40,4

4
75
3 112
4 445
2 409 000
60,6

4
100
4 149
5 927
3 212 000
80,8

Sensibilité au rendement

À surface et composition identiques, une baisse uniforme de 30 % du rendement fait passer un
objectif de 100 % à 70 % ; un gain uniforme de 20 % porte la couverture à 120 %. Pour préserver la
cible avec un rendement bas, multiplier la surface de référence par 1/0,70 = 1,43, sous réserve d’eau,
travail et semences supplémentaires.

Attention : agrandir la surface ne résout pas un déficit de qualité du régime. Une optimisation multi-nutriments
nécessite une matrice de composition précise et des contraintes de rotations, eau, travail, stockage et budget.

## Page 38

ANNEXE A / 04
Optimisation sous contraintes

Un problème de programmation linéaire peut définir x_i comme surface nette du poste i. Avec a_ij =
apport net du nutriment j par m², le modèle minimise la surface totale ou les achats sous contraintes.
Les coefficients sont calculés en amont : rendement × fraction utile × coefficient de transformation ×
densité nutritive.

Contrainte
Formulation
Donnée nécessaire

Apports minimaux
Σ a_ij x_i ≥ objectif_j
Composition et référence adaptée

Surface
Σ x_i ≤ A disponible
Plan des parcelles

Eau
Σ w_it x_i ≤ W_t
Bilan par période t

Travail
Σ h_it x_i ≤ H_t
Temps par période

Rotation
Occupation par famille ≤ plafond
Plan pluriannuel

Stock
S_t ≥ réserve ; bilan mensuel
Récoltes, pertes, consommation

Limites hautes
Σ a_ij x_i ≤ limite_j si pertinente
Référence nutritionnelle adaptée

Si le problème est infaisable, l’algorithme ne doit pas forcer une solution. Il faut introduire des achats
externes, réduire une cible ou modifier l’assolement, puis vérifier les conséquences nutritionnelles et
agronomiques. Une solution mathématique n’est pas un plan de culture : les coefficients peuvent
dépendre de la surface, du voisinage, de l’année et de l’organisation du travail.

Contrôles préalables

Identifier les unités de chaque colonne ; différencier valeurs manquantes et zéros ; interdire les
surfaces négatives ; vérifier les bilans de masse ; analyser la sensibilité aux rendements, aux pertes et
aux prix ; contrôler les flux croisés entre animaux, sol, transformation et consommation humaine.

## Page 39

ANNEXE B / 01
Stock hivernal : bilan mensuel

Exemple fictif d’une denrée homogène : stock initial local de 100 kg, demande 25 kg/mois, perte
mensuelle de 2 % du stock d’ouverture, récoltes de 100 kg en septembre et 150 en octobre. Les
récoltes sont supposées disponibles avant le prélèvement du mois.

Mois
Début kg
Récolte kg
Pertes kg
Servi kg
Déficit kg
Fin kg

Jan
100,0
0,0
2,0
25,0
0,0
73,0

Fév
73,0
0,0
1,5
25,0
0,0
46,5

Mar
46,5
0,0
0,9
25,0
0,0
20,6

Avr
20,6
0,0
0,4
20,2
4,8
0,0

Mai
0,0
0,0
0,0
0,0
25,0
0,0

Juin
0,0
0,0
0,0
0,0
25,0
0,0

Juil
0,0
0,0
0,0
0,0
25,0
0,0

Août
0,0
0,0
0,0
0,0
25,0
0,0

Sep
0,0
100,0
0,0
25,0
0,0
75,0

Oct
75,0
150,0
1,5
25,0
0,0
198,5

Nov
198,5
0,0
4,0
25,0
0,0
169,5

Déc
169,5
0,0
3,4
25,0
0,0
141,1

Figure 10.02 — Stock de clôture et déficit mensuel. Modèle sans achat de secours.

Demande annuelle 300 kg ; demande non servie 104,8 kg ; stock de fin 141,1 kg. Le déficit de printemps apparaît
malgré une récolte concentrée en automne.

## Page 40

ANNEXE B / 02
Citerne et irrigation : bilan mensuel

Hypothèses : toiture horizontale projetée 150 m², coefficient 0,80 ; citerne 20 m³, stock d’ouverture
10 m³ ; pluies et demandes fictives. On suppose que la collecte du mois arrive avant la
consommation. Ce calcul agrégé ne remplace pas un modèle journalier.

Mois
Pluie mm
Collecte m³
Demande m³
Servi m³
Déficit m³
Fin m³

Jan
65,0
7,8
0,0
0,0
0,0
17,8

Fév
55,0
6,6
0,0
0,0
0,0
20,0

Mar
60,0
7,2
0,0
0,0
0,0
20,0

Avr
55,0
6,6
10,0
10,0
0,0
10,0

Mai
65,0
7,8
25,0
17,8
7,2
0,0

Juin
50,0
6,0
45,0
6,0
39,0
0,0

Juil
35,0
4,2
65,0
4,2
60,8
0,0

Août
40,0
4,8
60,0
4,8
55,2
0,0

Sep
55,0
6,6
25,0
6,6
18,4
0,0

Oct
80,0
9,6
5,0
5,0
0,0
4,6

Nov
85,0
10,2
0,0
0,0
0,0
14,8

Déc
75,0
9,0
0,0
0,0
0,0
20,0

Figure 10.03 — Demande servie, déficit et stock final. Données simulées eau.csv.

Collecte annuelle : 86,4 m³ ; demande 235,0 m³ ; déficit 180,6 m³. Le scénario présente des débordements en saison
humide et une pénurie en été.

## Page 41

ANNEXE B / 03
Bilan hydrique au pas journalier

Pour une citerne de capacité C, le pas journalier permet de représenter les pluies irrégulières et le
décalage entre demande et collecte. Les besoins du sol peuvent être calculés à part, avec stockage
racinaire et pluie efficace. Les jours de pluie ne constituent pas automatiquement des jours sans
irrigation : mesurer l’état du sol et le besoin cultural.

Étape
Équation ou décision

1. Collecte
I_t = pluie_t × surface × coefficient / 1000

2. Débordement
O_t = max(0, S_t−1 + I_t − C)

3. Disponible
D_t = min(C, S_t−1 + I_t)

4. Service
U_t = min(D_t, demande_t)

5. Déficit
F_t = demande_t − U_t

6. Stock
S_t = D_t − U_t

7. Vérification
S_t−1 + I_t = S_t + U_t + O_t

Capacité et service

La taille de la citerne s’optimise en simulant différentes capacités sur plusieurs années de pluie et de
demande. Le taux de service volumique est somme des volumes servis / somme des demandes ; il
peut être complété par le nombre de jours en rupture et la durée maximale de rupture. Un taux élevé
peut masquer une pénurie au stade critique d’une culture.

Qualité et continuité

Prévoir séparation des réseaux, protection contre retour d’eau, accès de maintenance et contrôle
adapté à l’usage. Pour l’eau potable, faire réaliser une analyse des dangers et valider la filière. Les
réglementations locales et restrictions de prélèvement restent indépendantes du bilan volumique.

## Page 42

ANNEXE C / 01
Électricité : surplus annuel, déficit
saisonnier

Installation fictive de 3 kWc, consommation constante de 8 kWh/j. Les productibles mensuels sont
des hypothèses, pas une extraction PVGIS. La concordance parfaite à l’intérieur de chaque mois est
supposée : l’usage local est donc une borne supérieure sans transfert saisonnier.

Mois
PV kWh
Demande kWh
Usage max kWh
Déficit min kWh
Surplus min kWh

Jan
135
248
135
113
0

Fév
195
224
195
29
0

Mar
285
248
248
0
37

Avr
345
240
240
0
105

Mai
390
248
248
0
142

Juin
420
240
240
0
180

Juil
435
248
248
0
187

Août
390
248
248
0
142

Sep
300
240
240
0
60

Oct
240
248
240
8
0

Nov
150
240
150
90
0

Déc
135
248
135
113
0

Figure 10.04 — Énergie produite et demandée par mois. Modèle fictif pv.csv.

Production 3 420 kWh/an ; demande 2 920 kWh/an. Autosuffisance mensuelle agrégée au mieux 87,9 %. Le bilan
annuel excédentaire ne garantit pas l’autonomie réelle.

## Page 43

ANNEXE C / 02
Batterie, chaleur et puissance

Une batterie doit être dimensionnée en énergie et en puissance. La demande critique est définie par
les usages dont l’interruption pose un risque : froid alimentaire, pompage indispensable,
communications, etc. La puissance de pointe doit être mesurée ou vérifiée sur les fiches des
appareils.

Hypothèse de service
Calcul
Résultat illustratif

Batterie 1 jour, 3 kWh/j
3 / (0,8 × 0,9)
4,17 kWh

Batterie 2 jours
6 / (0,8 × 0,9)
8,33 kWh

Batterie 3 jours
9 / (0,8 × 0,9)
12,50 kWh

Bois 5 MWh utiles
5000 / (4 × 0,75)
1 667 kg/an

Bois 8 MWh utiles
8000 / (4 × 0,75)
2 667 kg/an

Bois 12 MWh utiles
12000 / (4 × 0,75)
4 000 kg/an

Simulation électrique horaire

Pour chaque pas, alimenter les charges directement avec la production simultanée. Le surplus charge
la batterie dans la limite de sa capacité et de sa puissance, avec un rendement de charge. En déficit, la
batterie se décharge dans la limite de son énergie utilisable et de sa puissance, avec un rendement de
décharge. Les besoins non servis ou imports doivent être comptés séparément.

Limites techniques

Les exemples négligent l’autodécharge, les charges auxiliaires, le vieillissement et les températures
extrêmes. Une batterie ne peut être choisie uniquement selon une capacité théorique ; sécurité,
conformité et protections relèvent d’un dimensionnement professionnel. La chaleur utile doit être
estimée à partir des besoins réels du bâtiment et du rendement saisonnier, non du seul volume de
bois disponible.

## Page 44

ANNEXE D / 01
Compte économique simplifié

Atelier fictif : charges fixes décaissables 12 000 €/an ; amortissement 5 000 €/an ; travail de
l’exploitant valorisé 18 000 €/an. Les charges variables sont une fraction du CA. Aucun chiffre n’est
une donnée de marché ou une référence fiscale.

Scénario
CA €
Var. €
Excédent avant travail / amort.
€

Résultat économique
€

Bas
42 000
12 600
17 400
-5 600

Central
60 000
18 000
30 000
7 000

Haut
72 000
21 600
38 400
15 400

Choc conjoint
42 000
15 960
14 040
-8 960

Figure 10.06 — Résultats économiques selon quatre scénarios fictifs.

Lecture du seuil

Charges fixes économiques : 35 000 €. À 30 % de coût variable, seuil = 50 000 € de CA. À 38 %, seuil
≈ 56 452 €. Le scénario de choc conjoint (42 000 € de CA et 38 % de coûts variables) produit un
résultat de −8 960 €. Le modèle n’inclut pas fiscalité, cotisations sociales détaillées ni rémunération
du capital ; il ne constitue donc pas une estimation de revenu net personnel.

## Page 45

ANNEXE D / 02
Trésorerie : anticiper la saison creuse

Hypothèses centrales : solde initial 6 000 €, encaissements 60 000 €, charges variables 18 000 €,
charges fixes 12 000 €, prélèvements du foyer 18 000 €, remboursement de principal 4 000 €. Hors
intérêts, fiscalité, TVA et investissements nouveaux. Les soldes négatifs indiquent un besoin de
financement, pas un découvert autorisé.

Mois
Début €
Entrées €
Var. €
Fixes €
Foyer €
Principal €
Fin €

Jan
6 000
1 000
1 800
1 000
1 500
0
2 700

Fév
2 700
1 500
2 200
1 000
1 500
0
-500

Mar
-500
2 000
2 400
1 000
1 500
1 000
-4 400

Avr
-4 400
3 500
2 200
1 000
1 500
0
-5 600

Mai
-5 600
5 500
1 800
1 000
1 500
0
-4 400

Juin
-4 400
7 000
1 500
1 000
1 500
1 000
-2 400

Juil
-2 400
8 000
1 200
1 000
1 500
0
1 900

Août
1 900
8 000
1 100
1 000
1 500
0
6 300

Sep
6 300
7 500
1 000
1 000
1 500
1 000
9 300

Oct
9 300
6 500
900
1 000
1 500
0
12 400

Nov
12 400
5 500
900
1 000
1 500
0
14 500

Déc
14 500
4 000
1 000
1 000
1 500
1 000
14 000

Figure 10.05 — Trésorerie fictive de fin de mois.

Solde annuel final : 14 000 € ; point bas : -5 600 €. Le besoin de financement supplémentaire minimal est de 5 600 €,
avant réserve de précaution.

## Page 46

ANNEXE D / 03
Investissement pluriannuel et sensibilité

Exemple d’une installation fictive coûtant 30 000 € à l’année 0. Flux nets incrémentaux avant
financement et impôts : 3 000, 6 000, 8 000, 9 000 et 9 000 € ; valeur résiduelle de 5 000 € en fin
d’année 5. Taux d’actualisation illustratif 5 %. Les flux sont des hypothèses, indépendantes du
compte économique précédent.

Année
Flux €
Facteur actualisation
Flux actualisé €

0
−30 000
1,000
−30 000

1
3 000
0,952
2 857

2
6 000
0,907
5 442

3
8 000
0,864
6 911

4
9 000
0,823
7 404

5
14 000
0,784
10 969

Valeur actuelle nette du cas central : 3 584 €. Une VAN positive à ce taux ne garantit pas que les flux
seront réalisés. Elle ne tient pas compte des contraintes de financement ni de la valeur sociale ou
écologique non monétaire.

Tester une baisse de 25 % des flux d’exploitation

La VAN du scénario dégradé est de -3 833 €. Le risque de décaissement initial et la disponibilité de
trésorerie doivent rester distincts de la VAN.

Décision progressive

Comparer des alternatives à même service rendu ; rechercher des investissements modulaires ;
intégrer renouvellement et valeur résiduelle ; tester la perte d’un débouché et les retards de
paiement. Demander un prévisionnel adapté avant une décision engageant le patrimoine ou le revenu
du foyer.

## Page 47

ANNEXE D / 04
Étude de cas : ce que démontrent les
microfermes

Les études INRAE sur les microfermes et le Bec Hellouin (S10-27, S10-29) sont pertinentes pour les
questions d’organisation spatiale, d’intensification du travail, de commercialisation et de viabilité.
Elles ne démontrent pas un niveau de revenu généralisable à toutes les fermes ni un taux de
rendement universel. Le contexte, le savoir-faire, les ressources et le périmètre de l’étude influencent
les résultats.

L’étude sur l’agriculture urbaine de petite échelle (S10-30) met en évidence des compromis entre
rendement foncier, travail et ressources. Les synthèses sur la diversification (S10-21 et S10-22)
permettent de justifier l’examen des services écologiques mais ne fournissent pas directement de
coefficients financiers à réutiliser.

Question
Donnée à recueillir
Erreur à éviter

Combien produit-on ?
Masse commercialisable / surface / an
Confondre planches et foncier

Combien gagne-t-on ?
Prix nets, pertes et charges
Assimiler CA et revenu

Quel travail ?
Toutes les heures, y compris vente
Ignorer travail non payé

Quel risque ?
Séries annuelles et scénarios
Extrapoler une bonne saison

Quel effet écologique ?
Indicateurs mesurés et frontière
Promettre un gain universel

Protocole d’expérimentation

Comparer des ateliers sur une campagne au minimum ; inclure des périodes défavorables ; mesurer
les flux monétaires et physiques ; conserver les données brutes ; tester la robustesse à la baisse de
prix et de rendement. Une comparaison descriptive n’identifie pas nécessairement une causalité.

## Page 48

ANNEXE E / 01
Collecte des données et assurance qualité

Bloc
Données minimales
Fréquence

Production
Culture, lot, surface, masse brute et utile, matière sèche
Chaque récolte

Nutrition
Code aliment, état, unité, source, composition
À chaque mise à jour

Stock
Entrées, sorties, pertes, état, provenance
Mensuelle / lot

Eau
Pluie, débit, niveau, demande, usage, qualité
Journalière / selon risque

Énergie
kWh, puissance, combustible, heures de service
Journalière / mensuelle

Travail
Personne, tâche, durée, incident
Quotidienne

Économie
Facture, canal, lot, TVA, date de paiement
À chaque opération

Contrôles de cohérence

Vérifier que les stocks de fin sont non négatifs ou que les déficits sont explicitement représentés.
Comparer masses et unités compatibles ; ne pas assimiler matière sèche et fraîche ; conserver la
provenance ; documenter les coefficients de conversion et l’origine des paramètres. Les données
manquantes doivent être signalées et ne pas devenir des zéros par défaut.

Chaîne d’audit

Les calculs sont reproduits par le script model.py. Les fichiers CSV portent les paramètres et résultats,
et les figures sont dérivées des mêmes données. Le classeur contient les modèles modifiables. Une
mise à jour doit recalculer les résultats, recontrôler les unités et mettre à jour la version.

## Page 49

ANNEXE E / 02
Audit scientifique, limites et questions
ouvertes

Couverture : 30 sujets initiaux, 30 chapitres. Les 33 références ont été identifiées dans des résultats
documentaires en ligne ; les textes intégraux, données primaires et protocoles de sélection n’ont pas
tous été examinés. Ce travail est une revue ciblée et un audit de cohérence, non une revue
systématique ou une validation par des experts indépendants.

Niveaux de preuve : les références nutritionnelles et les guides sanitaires documentent leurs
affirmations spécifiques ; la diversification relève de synthèses quantitatives avec limites
d’extrapolation ; la viabilité de microfermes s’appuie sur études de cas et simulations. Les exemples
numériques et modèles génériques sont de niveau D. Les textes réglementaires ne se classent pas
comme preuves expérimentales.

Limite
Donnée ou validation à obtenir

Nutrition
Extraction Ciqual complète, unités et références individuelles ; évaluation des micronutriments et
de la qualité protéique.

Agronomie
Rendements locaux par culture, années contrastées, rotations et données de conservation.

Eau
Chroniques quotidiennes, qualité, débits d’étiage, contraintes réglementaires.

Énergie
Profil horaire, productible local, pertes, sécurité et dimensionnement professionnel.

Économie
Devis, prix nets réels, coûts sociaux/fiscaux, comptabilité, données de débouchés.

Sanitaire
Procédés validés, équipements, durée de vie, obligations de l’activité.

Questions ouvertes

Quelle part de l’autonomie est limitée par les lipides, les micronutriments, l’eau d’été et les pics de
travail ? Quel niveau de diversification réduit les risques sans accroître excessivement la coordination
? Quels investissements lèvent réellement les goulots d’étranglement ? Quels flux extérieurs
demeurent indispensables ?

## Page 50

ANNEXE F / 01
Repères nutritionnels : sélectionner les
bonnes références

Les références ci-dessous sont celles de l’ANSES pour des adultes en bonne santé, selon les
catégories indiquées. RNP = référence nutritionnelle pour la population ; AS = apport satisfaisant. Ces
repères n’ont pas tous la même signification statistique. L’annualisation sert à dimensionner des flux,
et non à justifier une consommation irrégulière ou excessive.

Nutriment
Type
Population
Repère/j
Total annuel pour 2

Vitamine B9
RNP
18 ans et plus
330 µg/j
240 900 µg

Vitamine B12
AS
18 ans et plus
4 µg/j
2 920 µg

Vitamine C
RNP
18 ans et plus
110 mg/j
80 300 mg

Vitamine D
AS
18 ans et plus
15 µg/j
10 950 µg

Calcium
RNP
25 ans et plus
950 mg/j
693 500 mg

Iode
AS
18 ans et plus
150 µg/j
109 500 µg

Potassium
AS
18 ans et plus
3 500 mg/j
2 555 000 mg

Sélénium
AS
18 ans et plus
70 µg/j
51 100 µg

Source : S10-03, tableaux de références ANSES (consultés le 11 décembre 2026). Les valeurs de grossesse, allaitement,
enfance et situations spécifiques sont à consulter séparément.

Exploiter les données de composition

Pour calculer la vitamine C d’un aliment, multiplier sa masse comestible en kg par sa concentration en
mg/100 g puis par 10. Les unités µg et mg diffèrent d’un facteur mille. Conserver la forme du produit
: une concentration sur matière sèche n’est pas directement applicable à la masse fraîche. Une valeur
« trace » ou non renseignée doit être traitée selon les conventions de la base, et non remplacée
automatiquement par zéro.

Gestion des insuffisances

Calculer le déficit par nutriment et décider quelles sources alimentaires sûres ou achats externes le
couvrent. Pour une alimentation végétalienne, la vitamine B12 exige une source fiable adaptée ; une
production de légumes fermentés ne permet pas de garantir cette couverture. La correction des
besoins individuels doit être examinée avec un professionnel.

## Page 51

ANNEXE F / 02
Comparaison des cultures à surface
identique

Le tableau compare les sept postes du panier selon un rendement énergétique net par m². Les
coefficients sont exclusivement les hypothèses du modèle A. Un choix de cultures ne doit pas être
optimisé sur la seule énergie : la rotation, les protéines, lipides, vitamines, l’eau et le temps de travail
constituent des contraintes indépendantes.

Poste
kcal/m²/an
Prot. g/m²/an
Lipides g/m²/an

Céréales sèches
1 156,0
37,4
6,8

Légumineuses sèches
520,2
35,2
2,3

Pommes de terre
1 540,0
40,0
2,0

Oléagineux → huile
454,9
0,0
50,5

Légumes divers
560,0
24,0
3,2

Fruits frais
480,0
4,8
1,9

Noix décortiquées
731,2
16,9
73,1

Exemple : rééquilibrer un panier

Le panier ramené à 1 606 000 kcal fournit environ 40,4 kg de lipides. L’écart à la cible illustrative de
35 % est de 22,0 kg. Si l’on ajoutait uniquement de l’huile avec le rendement du modèle (0,0505
kg/m²), la surface additionnelle serait d’environ 436 m².

Cet ajout augmenterait simultanément les calories et changerait les proportions de macronutriments :
il n’est pas une solution nutritionnelle équilibrée. Pour garder le total énergétique constant, il faudrait
remplacer d’autres calories, vérifier la diversité des acides gras et recalculer tous les autres
nutriments. Ce problème justifie une optimisation multicritère.

Comparaison avec cultures vivaces

Les noix et fruits ont une phase juvénile. Construire un coefficient de production par âge (mesuré ou
simulé), prévoir des cultures annuelles de transition et intégrer l’espace réellement occupé par les
houppiers et les allées. L’entrée en production détermine également le calendrier financier.

## Page 52

ANNEXE F / 03
Choisir une conservation selon le produit et
le risque

Ce tableau est un outil de présélection de filière. Il ne contient pas de durée de conservation ni de
barème thermique. La décision finale dépend de la recette validée, des caractéristiques du produit,
des conditions d’hygiène et de l’équipement.

Produit
Option à examiner
Point critique

Grains, légumineuses secs
Séchage contrôlé, stockage sec
Humidité, insectes, moisissures ; cuisson adaptée

Tubercules et racines
Stockage ventilé selon espèce
Gel, lumière, pourriture, germination

Fruits sains
Froid, séchage, congélation, conserve
validée

Acidité, humidité, température, emballage

Légumes peu acides
Froid, congélation, séchage ou conserve
validée

Risque botulique en conserve ; traitement à
pression validé

Choux et légumes adaptés
Fermentation suivant recette validée
Sel, température, durée, pH, conservation

Viandes et poissons
Filière de froid ou procédé professionnel
validé

Dangers spécifiques ; pas de séchage improvisé

Huiles
Conditionnement adapté au produit
Oxydation ; huiles aromatisées à risque selon
procédé

Dimensionner une capacité de transformation

Une récolte de 120 kg en quatre jours et une capacité validée de 15 kg/j laissent un excédent de 60
kg sur ces quatre jours. Il faut soit étaler la récolte sans dégrader la qualité, augmenter la capacité
conforme, organiser un stockage sûr ou trouver un autre débouché. L’hypothèse de conservation
intermédiaire doit être validée avant la récolte.

Contrôles

Utiliser les sources S10-10 à S10-17 pour choisir les recettes et procédures adaptées. Un bocal
gonflé ou suspect doit être écarté ; ne jamais goûter pour déterminer sa sécurité. Pour les produits
vendus, faire valider le plan de maîtrise sanitaire et les critères de conformité.

## Page 53

ANNEXE F / 04
Sensibilité de la réserve d’eau à sa capacité

On reprend exactement les pluies et demandes fictives du modèle B, avec une toiture de 150 m², un
coefficient de collecte de 0,80 et un stock d’ouverture de 10 m³. La simulation mensuelle traite la
collecte avant la demande. Elle permet de tester une capacité mais ne représente pas les pluies
journalières ni les débits de captage.

Capacité m³
Déficit m³/an
Débordement m³/an
Service %
Stock final m³

10
190,6
42,0
18,9
10,0

20
180,6
22,0
23,1
20,0

40
162,4
0,0
30,9
23,8

80
162,4
0,0
30,9
23,8

150
162,4
0,0
30,9
23,8

Interprétation

Une réserve plus grande limite le débordement mais ne crée pas de ressource supplémentaire. Même
un stockage très élevé ne suffit pas si les entrées totales sont insuffisantes. Dans le cas simulé, la
collecte annuelle est de 86,4 m³ et la demande de 235 m³ : avec 10 m³ de stock initial, le déficit
théorique minimal est au moins 138,6 m³, avant débordements et stock de clôture.

Hiérarchie des décisions

Mesurer les débits réellement accessibles et les droits d’usage. Diminuer les pertes, distinguer
demande du sol et irrigation brute, choisir les cultures adaptées, puis simuler la taille du stockage. Un
volume d’eau disponible n’est pas une preuve de potabilité. Les prélèvements en période sèche
peuvent être limités même si la citerne est vide.

## Page 54

ANNEXE F / 05
Énergie : simuler une journée avec batterie

Exemple pédagogique au pas de six heures, non dimensionnant. Capacité utilisable fictive 4 kWh ;
charge et décharge à 90 % ; stock initial 1 kWh. La production, les consommations et les contraintes
de puissance sont simplifiées. En pratique, utiliser un pas horaire ou inférieur et les caractéristiques
de l’équipement.

Heures
PV kWh
Charge kWh
Direct kWh
Vers batt.
Depuis batt.
Déficit
Surplus
Stock fin

00–06
0,00
1,20
0,00
0,00
0,90
0,30
0,00
0,00

06–12
2,50
2,00
2,00
0,50
0,00
0,00
0,00
0,45

12–18
5,50
2,40
2,40
3,10
0,00
0,00
0,00
3,24

18–24
0,30
2,40
0,30
0,00
2,10
0,00
0,00
0,91

Production 8,3 kWh ; demande 8,0 kWh ; déficit non servi 0,30 kWh. Le stock de fin (0,91 kWh)
diffère du stock initial : il faut une simulation continue sur plusieurs jours.

Règles de bilan

Le surplus envoyé vers la batterie est un flux entrant avant pertes. L’énergie restituée à la charge est
un flux après pertes. La différence entre énergie stockée et délivrée est une perte de conversion ; ne
pas la comptabiliser deux fois. La charge directe et le surplus résiduel doivent satisfaire le bilan de
production.

Applications

Comparer le déplacement d’une charge de lavage ou de pompage vers les heures ensoleillées à un
agrandissement du stockage. Certaines charges ne sont pas déplaçables. Un résultat énergétique
n’autorise pas à négliger courant de pointe, normes électriques ou dispositifs de protection.

## Page 55

ANNEXE F / 06
Organiser une année de travail et ses pics

Exemple fictif d’un atelier diversifié totalisant 1 800 heures annuelles. La disponibilité mensuelle est
supposée constante à 150 h pour faciliter le calcul. Les congés, les jours fériés, les urgences et les
tâches de remplacement sont à planifier explicitement en situation réelle.

Mois
Demande h
Disponibilité h
Excédent h
Marge inutilisée h

Jan
70
150
0
80

Fév
80
150
0
70

Mar
140
150
0
10

Avr
175
150
25
0

Mai
200
150
50
0

Juin
215
150
65
0

Juil
220
150
70
0

Août
210
150
60
0

Sep
190
150
40
0

Oct
140
150
0
10

Nov
90
150
0
60

Déc
70
150
0
80

Bien que demande et disponibilité annuelles soient égales, 310 heures se concentrent au-delà de la
capacité mensuelle. Les heures inutilisées en hiver ne sont pas transférables à l’identique en été.

Réduire les pics

Échelonner les semis, répartir les périodes de récolte, organiser le lavage et le conditionnement,
mutualiser certaines tâches ou prévoir un renfort saisonnier. Pour une activité de transformation,
décaler les opérations uniquement lorsque la conservation intermédiaire est maîtrisée. Mesurer
l’effet réel sur les heures et la qualité.

Tableau de pilotage hebdomadaire

Prévoir un responsable, une durée et une échéance par tâche. Identifier les soins aux animaux,
arrosages et contrôles sanitaires non reportables. Réserver du temps aux incidents, à la maintenance
et aux déplacements. Le nombre d’heures reste un indicateur incomplet si la pénibilité ou les risques
ne sont pas suivis.

## Page 56

ANNEXE F / 07
Comparer trois ateliers : vente,
transformation, pépinière

Exemples indépendants et fictifs. Chaque atelier utilise un périmètre de coûts explicite et un temps
de travail valorisé à 15 €/h. Les charges communes et investissements doivent être attribués
séparément ; les marges présentées ne sont pas des revenus nets.

Atelier
Unités vendues
Prix €/unité
Coûts directs €
Travail h
Marge après travail
€

Vente légumes
400
3,00
200
30
550

Transformation
240
4,50
470
25
235

Plants
600
2,20
400
36
380

Coût d’opportunité

Dans la ligne transformation, les coûts directs doivent inclure la valeur alternative de la matière
première utilisée si elle pouvait être vendue brute. Dans la ligne plants, les coûts directs incluent les
graines, le substrat, les contenants, l’énergie et les pertes. Pour les légumes, distinguer les frais de
production et de distribution.

Risque de débouché

Si le volume vendu diminue de 25 % et si tous les coûts directs ainsi que le travail sont déjà engagés,
la marge de chaque atelier baisse de 25 % du chiffre d’affaires prévu. Le risque dépend du caractère
périssable du produit, de la capacité de stockage et de la possibilité de reporter les ventes.

Décision

Un atelier doit être retenu après vérification du débouché, du temps disponible, des obligations
sanitaires ou phytosanitaires, et du coût complet. Le bon choix peut être un petit volume
complémentaire plutôt qu’un atelier maximisant le chiffre d’affaires brut. Sources S10-16, S10-26,
S10-28, S10-32 et S10-33.

