# 8.01 — Santé végétale, phytopathologie et risque épidémique

> Résumé scientifique. La santé d'une culture dépend de l'état de l'hôte, de la présence et de la virulence d'un agent, de l'environnement et de la durée d'exposition. Une protection efficace commence par le diagnostic et la réduction des facteurs de risque, et non par le choix d'une recette de traitement.

## Le triangle de la maladie

La phytopathologie étudie les causes, le développement et le contrôle des maladies végétales. Une maladie infectieuse suppose une interaction entre un hôte compatible et un agent capable de l'infecter. La température, l'humectation des feuilles, l'aération du couvert, le stade de développement, la nutrition et l'état hydrique modulent le résultat. Le temps constitue une quatrième dimension : une exposition brève et une succession de nuits humides ne sont pas équivalentes. Les dommages abiotiques ne nécessitent pas d'agent infectieux. Une brûlure, une carence ou une asphyxie racinaire peut produire des symptômes très proches d'une infection.

Un **symptôme** correspond à une modification de la plante (chlorose, nécrose, déformation, flétrissement). Un **signe** correspond à un indice de l'organisme responsable (mycélium, sporulation, insecte, excréments). Un signe de champignon sur une feuille morte peut toutefois appartenir à un colonisateur secondaire. La seule présence d'ADN d'un microorganisme ne démontre ni sa viabilité ni son rôle causal. L'identification doit tenir compte de la distribution des lésions, des tissus affectés, du contexte et des résultats analytiques. R08-01, R08-02.

![Figure 8.01 — Triangle de la maladie et dimension temporelle](../05-illustrations/svg/figure-08-01.svg)

*Source et lecture : schéma conceptuel original ; hôte, agent et environnement sont des facteurs nécessaires à l'infection dans le modèle simplifié, non des variables directement multipliables.*

## Infection et épidémiologie

La chaîne de transmission comprend une source d'inoculum, une voie de dispersion, une entrée dans l'hôte, une phase de colonisation et parfois une production de nouvel inoculum. Les sources primaires sont notamment les semences, plants, résidus, repousses, sol, eau et hôtes alternatifs. La période d'incubation sépare l'infection des premiers symptômes ; la période de latence sépare l'infection de la production d'inoculum infectieux. Elles diffèrent selon l'agent et le climat. Une parcelle apparemment saine peut déjà contenir des individus infectieux.

Dans une maladie polycyclique, les nouvelles lésions peuvent engendrer plusieurs cycles secondaires pendant la saison. Le mildiou de la pomme de terre en est un exemple. Dans un modèle logistique exploratoire, la proportion symptomatique y évolue selon dy/dt = r y (1 − y), avec r en jour⁻¹. La solution est y(t) = 1 / [1 + (1/y₀ − 1) exp(−rt)]. Si y₀ = 0,02 et r = 0,20/jour (hypothèses), y(14) ≈ 0,251. Le taux r n'est pas une constante biologique : il change avec la météo, la résistance, les mesures prises et la densité. Le modèle ignore la distribution des foyers et ne prédit pas une date de traitement.

## Mesurer avant d'interpréter

Incidence I = 100 n/N, où n est le nombre de plants symptomatiques parmi N observés. Sévérité S = 100 × proportion moyenne de tissu affecté, ou moyenne d'une échelle validée convertie selon sa définition. Une incidence de 40 % sur des feuilles faiblement tachées ne vaut pas une perte de récolte de 40 %. Une plante légèrement infectée par un virus systémique peut néanmoins devenir une source épidémique importante. Les trois grandeurs incidence, sévérité et rendement commercialisable doivent être enregistrées séparément.

Un échantillon de 50 plants avec 5 symptomatiques donne I = 10 %. L'intervalle de Wilson à 95 % est approximativement 4,3–21,4 % sous échantillonnage binomial indépendant. Le regroupement des foyers rend souvent cet intervalle trop optimiste. L'absence de symptômes dans 30 plants ne démontre pas l'absence de maladie ; sous hypothèse d'indépendance et de détection parfaite, la règle approximative 3/N donne une borne haute de 10 % à 95 %. L'échantillonnage est donc une décision de mesure, pas une assurance sanitaire.

## Protocole initial

Cartographier les lots et stades, parcourir les bordures et l'intérieur avec un itinéraire stable, prendre des photos du plant entier puis des deux faces des feuilles et des racines si nécessaire. Décrire la date de début, les opérations des deux semaines précédentes, les pluies et températures, la variété, le substrat et l'origine du matériel. Marquer les foyers sans transporter de terre ni de matériel suspect vers un lot sain. Pour une suspicion d'organisme réglementé, arrêter les déplacements et contacter l'autorité compétente (8.12) avant de prélever ou détruire.

Niveau de preuve : A pour les fondements de la phytopathologie ; modèles et valeurs d'exemple = calculs hypothétiques. Les paramètres locaux sont à mesurer. Voir tome 3 pour la physiologie et tome 4 pour l'humidité des couverts.

# 8.02 — Champignons, oomycètes et autres agents telluriques

> Résumé scientifique. Les agents dits « cryptogamiques » ne constituent pas une catégorie taxonomique homogène. Leur mode de nutrition, leurs propagules et leur écologie déterminent les leviers de prévention.

## Colonisation, spores et modes de nutrition

Les champignons vrais possèdent généralement une paroi contenant chitine et glucanes. Les oomycètes appartiennent aux straménopiles ; leurs parois sont surtout riches en glucanes et souvent en cellulose. Cette différence est importante, notamment parce que des cibles biochimiques antifongiques ne sont pas nécessairement présentes chez les oomycètes. La classification pratique « mildiou » désigne plusieurs maladies différentes ; les hôtes et agents sont à préciser. Les oomycètes produisent chez certaines espèces des zoospores mobiles en eau libre. Des oospores peuvent servir à la survie à long terme. Les champignons produisent une diversité de spores sexuées et asexuées ; certains forment des sclérotes résistants.

Les biotrophes se nourrissent de cellules vivantes et peuvent développer des haustoria, structures spécialisées d'échange avec l'hôte. Les nécrotrophes tuent des tissus et exploitent la matière morte. Les hémibiotrophes commencent par une phase de colonisation de tissu vivant puis évoluent vers une phase nécrotrophe. La résistance hypersensible peut limiter un biotrophe mais ne constitue pas toujours une réponse favorable à un nécrotrophe. Les stratégies de défense et de gestion doivent tenir compte du mode de vie du pathogène.

## Mildiou et oïdium : deux épidémiologies

Chez la tomate et la pomme de terre, Phytophthora infestans se propage notamment à partir de tissus infectés. Des pluies, une longue humectation et une température compatible favorisent l'épidémie. Les premières lésions peuvent être irrégulières et humides ; une sporulation claire sur leur face inférieure par temps humide constitue un indice, pas une confirmation. Chez les cucurbitacées, Pseudoperonospora cubensis produit souvent des zones chlorotiques délimitées par les nervures et un feutrage inférieur. Les espèces d'oïdium, comme Podosphaera xanthii, peuvent se développer sans film d'eau libre sur la feuille ; les taches farineuses superficielles et la propagation par conidies sont typiques. L'ombrage et un couvert dense peuvent favoriser certains oïdiums. Il est donc erroné d'utiliser la même règle d'humidité pour toutes les maladies foliaires. R08-02, R08-03, R08-04.

![Figure 8.02 — Cycle schématique d'une maladie polycyclique](../05-illustrations/svg/figure-08-02.svg)

*Source et lecture : synthèse originale de phytopathologie (R08-01 à R08-04). La persistance et la voie de dispersion varient avec l'espèce ; ce cycle n'est pas une description spécifique de toutes les maladies.*

## Pourritures, fontes des semis et maladies vasculaires

Botrytis cinerea colonise volontiers les tissus sénescents, les blessures et les organes humides. Les résidus et la condensation sous abri peuvent entretenir la pression ; l'aération, la maîtrise du climat et l'enlèvement soigneux des tissus contaminés peuvent réduire l'inoculum. Sclerotinia spp. forment des sclérotes qui persistent dans le sol et possèdent de nombreux hôtes. Fusarium et Verticillium peuvent coloniser le système vasculaire ; leurs symptômes se confondent parfois avec un défaut d'alimentation en eau. Le terme fonte des semis regroupe diverses causes, parmi lesquelles Pythium, Rhizoctonia et Phytophthora. Une humidité excessive, une faible oxygénation et un substrat contaminé peuvent contribuer à une destruction avant ou après levée.

La hernie des Brassicacées est causée par Plasmodiophora brassicae, un protiste parasite obligatoire et non un champignon vrai. Les racines hypertrophiées compromettent l'absorption d'eau. Les spores de repos persistent longtemps ; une courte rotation ne suffit pas à assainir un foyer. Le pH, la disponibilité calcique, l'humidité et les cultivars influencent le risque, sans justifier un chaulage aveugle. Voir tome 2 pour le pouvoir tampon et le bilan de correction. R08-05.

## Application : maîtriser les voies de contamination

| Source possible | Mesure préventive | Limite |
|---|---|---|
| Plants ou tubercules | Fournisseur fiable, inspection, traçabilité | Infection latente possible |
| Résidus et repousses | Gestion selon le pathogène ; élimination des hôtes relais | Ne pas tout composter sans validation sanitaire |
| Eau et éclaboussures | Irrigation localisée, drainage fonctionnel | Ne bloque pas la dispersion aérienne |
| Sol et outils | Rotation adaptée aux hôtes, nettoyage avant changement de parcelle | Longue persistance de certains agents |
| Condensation en serre | Mesurer température/humidité, ventiler et gérer la densité | Risque de refroidissement et pertes d'eau |

Une résistance variétale peut être qualitative (un ou quelques gènes majeurs) ou quantitative (plusieurs loci, effet partiel). Sa durabilité dépend de la diversité et de l'évolution des populations pathogènes. Elle doit compléter les mesures agronomiques, pas les remplacer.

Niveau de preuve : A pour la taxonomie et les mécanismes généraux, B/C pour les résultats de gestion dépendants de l'hôte. Les fiches 8.17 fournissent des diagnostics différentiels et des contrôles concrets.

# 8.03 — Bactéries, virus, viroïdes et organismes réglementés

Les bactéries phytopathogènes peuvent se multiplier dans les espaces intercellulaires, les vaisseaux ou des tissus lésés. Elles entrent souvent par des ouvertures naturelles ou des blessures ; des outils, semences, éclaboussures et insectes peuvent contribuer à la dissémination. Les bactéries pectinolytiques responsables de certaines pourritures molles dégradent des constituants de la lamelle moyenne, désorganisant le tissu. D'autres bactéries produisent des effecteurs qui modifient les défenses de l'hôte, ou perturbent les tissus conducteurs. Les symptômes typiques ne sont pas exclusifs : une tache angulaire, un halo ou un suintement est un indice à corroborer. R08-01, R08-06.

Les virus végétaux sont des agents infectieux qui dépendent de la cellule hôte pour leur multiplication. Leur génome est porté par de l'ARN ou de l'ADN, et des protéines de mouvement facilitent chez beaucoup d'entre eux le passage entre cellules par les plasmodesmes, puis la dissémination à longue distance. Les viroïdes sont de petits ARN circulaires non codants qui exploitent les mécanismes cellulaires de l'hôte. Des virus différents peuvent provoquer une mosaïque, une chlorose, des déformations ou un rabougrissement similaires ; certaines infections restent asymptomatiques.

La transmission par pucerons peut être non persistante (acquisition et inoculation rapides au cours de sondages brefs), semi-persistante ou persistante selon le virus. Le contrôle tardif du vecteur ne garantit donc pas la prévention d'un virus transmis rapidement. D'autres agents sont transmis par thrips, aleurodes, nématodes, semences ou contact. Le virus du fruit rugueux brun de la tomate (ToBRFV), par exemple, est particulièrement associé aux voies mécaniques et au matériel contaminé. Les statuts réglementaires évoluent : ne pas se fonder sur un ancien classement. Lutter contre un virus n'est pas traiter une colonie de pucerons ; ces deux objectifs exigent des indicateurs distincts.

## Diagnostic analytique

| Méthode | Principe | Limites essentielles |
|---|---|---|
| Microscopie | Observation de structures ou organismes | Sensibilité, compétence et confusions morphologiques |
| Culture microbiologique | Croissance d'un organisme viable | Nombreux agents non cultivables ou exigeants |
| ELISA | Reconnaissance antigène-anticorps | Dépend de la spécificité du réactif et de la concentration |
| PCR / qPCR | Amplification d'une séquence ADN | Détection de cible, pas preuve automatique de causalité |
| RT-PCR | Rétrotranscription puis amplification d'ARN | Qualité et conservation de l'ARN |
| Séquençage | Identification de séquences présentes | Interprétation et contamination ; abondance relative biaisée |

En présence d'un résultat positif, vérifier si le prélèvement, le test et la plante sont compatibles avec la conclusion. Les contrôles positif, négatif et interne permettent de repérer des erreurs techniques, des inhibiteurs ou une contamination. Une valeur de Ct n'est pas une mesure universelle de charge infectieuse comparable entre laboratoires. Les tests commerciaux et protocoles officiels ont des performances propres.

## Bio-sécurité opérationnelle

Séparer les lots nouveaux, documenter leur provenance, travailler du sain vers le suspect, nettoyer physiquement les surfaces avant toute désinfection autorisée pour le support et respecter les conditions d'emploi. Éviter la taille sur plantes mouillées lorsqu'elle augmente la transmission. Ne pas redistribuer des plants présentant des signes atypiques. Les agents systémiques ne sont en général pas guéris par les pulvérisations de préparations végétales. Sur une virose confirmée, la conduite porte sur la prévention des nouvelles infections, les plants sains, les vecteurs pertinents et la gestion du foyer. R08-06, R08-07.

La réglementation de la santé des végétaux est distincte de celle des produits phytopharmaceutiques. Le règlement UE 2016/2031 impose notamment des obligations de notification pour les organismes de quarantaine ; vérifier le statut à jour via EPPO et l'autorité nationale. En cas de doute sérieux, suspendre les déplacements et suivre les consignes du service régional de l'alimentation. R08-08, R08-09. Les protocoles de prélèvement et de destruction ne doivent pas être improvisés dans ce cas.

Niveau de preuve : A pour les mécanismes infectieux et les principes de diagnostic, B/C pour l'efficacité des mesures individuelles ; textes officiels classés séparément. Questions ouvertes : durée de persistance selon le support, résistance variétale durable, performance locale des tests.

# 8.04 — Troubles physiologiques et diagnostic différentiel

Un trouble abiotique se propage souvent selon une structure physique : gradient de sol, ligne d'irrigation, exposition solaire, application d'un produit ou épisode climatique. Cependant, un pathogène tellurique peut suivre les mêmes gradients. Observer les plantes saines et comparer des zones qui diffèrent par un seul facteur. Les racines sont souvent l'organe diagnostique le plus informatif lors d'un flétrissement, d'une chlorose généralisée ou d'un arrêt de croissance.

## Eau et nutrition

La nécrose apicale des fruits de tomate et de poivron est associée à un déséquilibre d'approvisionnement local en calcium dans les tissus en croissance. Le calcium est transporté surtout par le xylème avec les flux d'eau ; les fruits, peu transpirants, peuvent être mal alimentés même si le sol contient suffisamment de calcium. Croissance rapide, salinité, irrégularité des apports hydriques et fonctionnement racinaire modifient le risque. Le diagnostic n'est donc pas une indication automatique de chaulage. Une nécrose apicale n'est pas transmissible comme un mildiou, bien que des microorganismes puissent secondairement coloniser les tissus.

Une chlorose des jeunes feuilles avec nervures vertes peut signaler une disponibilité insuffisante de fer, notamment à pH élevé ; une chlorose des feuilles âgées évoque entre autres une carence en azote ou magnésium. Ces indices reposent sur la mobilité interne des nutriments mais ne sont pas spécifiques. Une racine asphyxiée réduit l'absorption de plusieurs éléments simultanément. Un apport fertilisant peut empirer une salinité excessive. Voir tome 2 pour analyse du sol et tome 3 pour transport et métabolisme.

## Stress thermique, salin et phytotoxicité

Le gel extracellulaire induit des gradients osmotiques et une déshydratation cellulaire ; une chaleur excessive peut perturber membranes, protéines et appareil photosynthétique. Une tache blanchie côté soleil, limitée aux fruits exposés après effeuillage, est compatible avec une brûlure solaire. Les phytotoxicités peuvent provenir d'une concentration trop élevée, d'un adjuvant, d'un mélange incompatible, d'une application sur tissus sensibles, d'une forte température ou de la dérive d'un produit. Les bordures ou la trajectoire d'un équipement fournissent alors des indices précieux.

Le déficit de pression de vapeur (VPD) s'estime à partir de la pression de vapeur saturante es(T) = 0,6108 exp[17,27 T/(T+237,3)] en kPa, et de l'humidité relative HR : VPD ≈ es(T)(1 − HR/100) à température feuille égale à l'air. À 25 °C et 80 % HR, VPD ≈ 0,63 kPa. Si les feuilles sont plus froides que l'air, la condensation est possible malgré une HR ambiante inférieure à 100 %. La mesure de la température foliaire et du point de rosée est plus informative qu'une consigne universelle de ventilation.

## Arbre de diagnostic

![Figure 8.03 — Orientation du diagnostic phytosanitaire](../05-illustrations/svg/figure-08-03.svg)

*Source et lecture : arbre original construit à partir des principes de diagnostic d'ePhytia R08-01 ; les branches sont des hypothèses et non des identifications certaines.*

| Observation | Vérification immédiate | Ne pas conclure trop vite |
|---|---|---|
| Flétrissement en journée | Humidité en profondeur, récupération nocturne, collet | Une plante malade peut aussi récupérer temporairement |
| Chlorose interveinale | Âge des feuilles, pH, CE, analyse de tissus | La couleur seule ne détermine pas une carence |
| Taches après pulvérisation | Date, produit, parcelle témoin, exposition | Une infection peut coexister |
| Pourriture apicale | Extrémité florale, régularité des apports | Un calcium total élevé ne garantit pas sa disponibilité locale |
| Déformation généralisée | Historique des herbicides, virus, température | Ne pas multiplier les traitements empiriques |

Cas fictif : 12 plants sur une ligne de 20 flétrissent, alors que les autres lignes restent turgescentes. Avant de conclure à Fusarium, vérifier le débit des goutteurs, la pression, la profondeur humide, puis inspecter les racines et les vaisseaux. Une réparation de l'irrigation est pertinente si le défaut est démontré ; l'absence d'amélioration impose une réévaluation.

Niveau de preuve : A pour les mécanismes physiologiques ; C pour la valeur prédictive d'indices visuels isolés. Les conditions de diagnostic sont consignées dans le registre.

# 8.05 — Immunité végétale : perception, signalisation et réponses locales

> Résumé scientifique. Les plantes n'ont pas un système immunitaire adaptatif comparable à celui des vertébrés, mais possèdent des réseaux de perception et de défense spécialisés. La protection constitutive, l'immunité déclenchée par motifs et l'immunité déclenchée par effecteurs s'articulent et se renforcent.

## Barrières et perception moléculaire

La cuticule, les cires, les parois, les trichomes et la compartimentation limitent l'accès aux tissus. Des composés préformés (phytoanticipines) peuvent inhiber certains agents. Les phytoalexines sont des métabolites produits ou fortement accumulés en réponse à une agression. Chez les Brassicacées, la compartimentation des glucosinolates et de la myrosinase permet, après rupture de tissus, la formation de produits de dégradation qui varient selon le substrat et les conditions. La présence d'un système de défense chimique dans une espèce ne démontre pas que son extrait protège une autre espèce au champ.

Des récepteurs de reconnaissance de motifs (PRR) à la surface cellulaire détectent notamment des motifs microbiens conservés (MAMP/PAMP) et certains signaux de dommages (DAMP). Exemple expérimental : chez Arabidopsis thaliana, le récepteur FLS2 reconnaît un fragment de flagelline bactérienne. La perception entraîne des modifications des complexes de récepteurs, des phosphorylations, une augmentation transitoire de calcium cytosolique, l'activation de cascades MAP kinases et de NADPH oxydases, puis la production d'espèces réactives de l'oxygène (ROS) et des changements d'expression génétique. Des dépôts de callose, des modifications de parois, des peptides et protéines de défense peuvent limiter la colonisation.

Les agents pathogènes délivrent des effecteurs qui modifient les fonctions de l'hôte et peuvent inhiber des réponses de défense. Les récepteurs intracellulaires NLR (nucleotide-binding leucine-rich repeat) détectent directement ou indirectement certains effecteurs ou leurs conséquences. L'activation de certains NLR produit des assemblages oligomériques appelés résistosomes ; certains fonctionnent comme canaux cationiques. Une mort cellulaire locale, dite réponse hypersensible, peut accompagner la défense, mais n'est ni systématique ni une garantie de résistance. R08-10 à R08-13.

![Figure 8.04 — Réseaux de perception PTI et ETI](../05-illustrations/svg/figure-08-04.svg)

*Source et lecture : schéma original simplifié d'après les revues R08-10 et R08-11 et les travaux expérimentaux R08-12 et R08-13. Les interactions ne forment pas deux cascades indépendantes et universelles.*

## PTI et ETI : dépasser le modèle de deux étages isolés

L'immunité déclenchée par motifs (PTI) et par effecteurs (ETI) sont souvent distinguées pour l'enseignement. Deux études publiées en 2021 dans Nature ont montré, chez des systèmes expérimentaux d'Arabidopsis et de bactéries, que les voies initiées par les récepteurs membranaires et intracellulaires sont interdépendantes. L'activation ETI renforce plusieurs composantes de la PTI, et une perception de motifs adéquate contribue au plein fonctionnement des réponses déclenchées par NLR. Ces résultats actualisent le modèle historique de Jones et Dangl (2006). Ils ne signifient pas que chaque variété cultivée réagit de manière identique à toute application d'un éliciteur. R08-10, R08-12, R08-13.

Les réponses de défense mobilisent de l'énergie, du carbone et de l'azote. Le coût net dépend du type de défense, de sa durée, du milieu et de la pression réelle du pathogène. Une plante vigoureuse n'est pas invulnérable ; inversement un stress modéré ne déclenche pas nécessairement une défense agronomiquement bénéfique. La sélection de gènes de résistance, la gestion de l'environnement et la prévention restent centrales.

## Évaluation d'une résistance

Comparer plusieurs génotypes au même stade dans un dispositif randomisé, sous pression naturelle documentée ou en conditions de recherche autorisées. Mesurer l'incidence, la sévérité et le rendement. Si une variété présente 5 % de surface foliaire atteinte contre 20 % chez le témoin, l'écart est de 15 points et la réduction relative de 75 %. Ces deux nombres ne sont pas équivalents à une réduction de 75 % des pertes commerciales. Une saison et un seul isolat ne permettent pas d'établir la durabilité.

Niveau de preuve : A pour le cadre immunitaire (convergence de travaux), B pour les expériences spécifiques à Arabidopsis ; extrapolation aux préparations maison = D sans validation ciblée. Les mécanismes de photosynthèse et d'allocation sont développés au tome 3.

# 8.06 — Résistance systémique, hormones et métabolites de défense

## SAR : résistance systémique acquise

Une infection locale peut déclencher une résistance accrue dans des tissus éloignés. L'acide salicylique (SA) et la voie de signalisation impliquant NPR1 jouent un rôle majeur dans plusieurs systèmes. Le métabolisme de la lysine via ALD1 et SARD4 contribue à la formation d'acide pipécolique (Pip). L'enzyme FMO1 catalyse sa N-hydroxylation en acide N-hydroxypipécolique (NHP). Les travaux de Hartmann et collaborateurs en 2018 identifient cette voie comme une composante critique de la SAR ; Chen et collaborateurs montrent le rôle de signal mobile du NHP dans Arabidopsis. Les circuits de signalisation impliquent des rétroactions et la coordination avec SA ; ni SA ni NHP ne sont des substituts automatiques aux moyens de protection. R08-14, R08-15.

La résistance systémique acquise peut se manifester par l'accumulation de protéines PR (pathogenesis-related) et un état de préactivation facilitant une réponse ultérieure. Des glucanases et chitinases ont des substrats spécifiques ; leur expression ne garantit pas une réduction observable de chaque maladie. Il faut distinguer induction de marqueurs moléculaires, restriction du pathogène et gain de rendement. Un signal de laboratoire n'établit que le premier ou le deuxième niveau selon la méthode employée.

## ISR : résistance systémique induite

Des microorganismes associés aux racines, dont certaines souches de Pseudomonas, Bacillus et Trichoderma, peuvent induire un état de préparation des défenses à distance. Dans des systèmes classiques d'ISR, les jasmonates (JA) et l'éthylène (ET) interviennent souvent. La nature du signal dépend de la souche, du génotype, du substrat et de l'organisme agresseur. Certains microorganismes exercent aussi une compétition pour des ressources, un antagonisme direct ou un effet sur la nutrition. Le terme ISR ne doit pas recouvrir toutes ces activités indistinctement. R08-16.

Le jasmonate bioactif JA-Ile participe à des complexes de perception comprenant COI1, conduisant à la dégradation de répresseurs JAZ et à la modulation de l'expression de gènes de défense. L'éthylène interagit avec plusieurs voies. Les relations SA/JA peuvent être antagonistes, synergiques ou dépendantes du moment et du tissu. Le raccourci « SA contre biotrophes, JA contre herbivores et nécrotrophes » est pédagogique mais non universel.

![Figure 8.05 — SAR et ISR : voies de signalisation systémiques](../05-illustrations/svg/figure-08-05.svg)

*Source et lecture : synthèse originale à partir de R08-14, R08-15 et R08-16. Les voies représentées sont des exemples établis, non une carte exhaustive des interactions hormonales.*

## Priming, éliciteurs et résistance réelle

Le priming désigne un état dans lequel une réponse ultérieure est modifiée, souvent plus rapide ou plus intense après stimulation. Pour le démontrer, il faut comparer l'état basal puis la réponse au défi dans au moins quatre conditions : témoin sans défi, témoin avec défi, stimulus sans défi et stimulus avec défi. Un accroissement basal des protéines PR seul ne suffit pas à établir un priming. Une interaction statistique entre stimulation et défi peut apporter une information, mais son interprétation dépend des mesures et du modèle.

Le chitosane, polymère dérivé de la chitine, peut selon sa formulation exercer des effets sur les microorganismes et induire des réponses végétales. La masse moléculaire, le degré de désacétylation, le pH et la forme chimique modifient ses propriétés. Une revue de terrain indique une efficacité très variable des substances de base selon les conditions ; un essai sur cinq années en vigne étudie des stratégies comprenant des formulations de chitosane. Cela ne démontre pas un effet universel de tout chitosane dans toutes les cultures. R08-17, R08-18.

## Plan expérimental minimal

Sur des parcelles comparables, sélectionner un indicateur principal avant essai (par exemple l'aire sous la courbe de progression de maladie), un indicateur de phytotoxicité et le rendement. Randomiser les modalités dans des blocs ; conserver un témoin conforme à la stratégie agronomique et légale. Ne pas propager un pathogène dans une ferme pour tester un produit. Une expérience d'inoculation relève d'une installation et d'autorisations appropriées. Examiner les éventuels effets de formulation, notamment l'eau, le pH et les coformulants. Pour les essais utilisant des produits non autorisés, vérifier préalablement le cadre légal de recherche.

Niveau de preuve : A/B pour SAR et ISR dans les systèmes étudiés, B/C pour certaines formulations appliquées au champ ; D pour les extrapolations non testées. Données scientifiques insuffisantes pour fixer un « programme immunitaire » universel à base de purins.

# 8.07 — Ravageurs : cycles biologiques, identification et dynamique

Les ravageurs sont définis relativement à une culture et à un dommage, pas par leur seule présence. Une population de pucerons peut nourrir des auxiliaires, transmettre un virus ou réduire la croissance : les conséquences dépendent de l'espèce, de la période et du contexte. Les insectes à métamorphose complète présentent œuf, larve, nymphe et adulte ; les insectes à métamorphose incomplète passent par plusieurs stades juvéniles ressemblant à l'adulte. Le stade responsable des dommages peut différer du stade détecté par un piège.

## Principaux groupes

| Groupe | Dommage ou enjeu | Indice de terrain |
|---|---|---|
| Pucerons | Succion du phloème, miellat, transmission de virus | Colonies, exuvies, feuilles crispées |
| Aleurodes | Succion, miellat, virus pour certaines espèces | Adultes et stades fixés sous feuilles |
| Thrips | Lésions superficielles, virus pour certaines espèces | Argentures, points noirs, fleurs atteintes |
| Acariens tétranyques | Ponctuations et perte de surface active | Acariens sous feuille, parfois toile |
| Chenilles | Défoliation, perforation ou galerie | Larves, déjections, dégâts caractéristiques |
| Coléoptères | Défoliation ou attaques racinaires selon espèces | Adultes, larves, encoches, trous |
| Mollusques | Destruction de jeunes plants et feuilles | Traces de mucus, observation nocturne |
| Nématodes phytoparasites | Atteintes racinaires, parfois transmission virale | Galles ou lésions, confirmation de laboratoire |

Les pucerons peuvent se multiplier par parthénogenèse au cours de la saison. Une augmentation rapide peut être suivie d'un effondrement dû à la météo, aux ennemis naturels, au manque de ressources ou à la dispersion. La dynamique ne se déduit donc pas de la seule présence d'une colonie. Les aleurodes et acariens peuvent se maintenir dans des serres occupées toute l'année ; la continuité d'hôtes modifie leur cycle. R08-01, R08-19.

## Sommes thermiques : outil de prévision, pas calendrier fixe

Pour un seuil de développement Tb, un modèle simple de degrés-jours utilise DJ = max(0, (Tmax+Tmin)/2 − Tb). L'accumulation commence à un repère biologique (biofix) défini pour l'espèce et la population ; les seuils supérieur et inférieur peuvent nécessiter des méthodes plus précises. Exemple fictif : pour Tb = 10 °C et trois journées de températures moyennes 15, 18 et 9 °C, le cumul est 5+8+0 = 13 °C·j. Un modèle validé peut rapprocher le stade d'éclosion d'un calendrier de suivi. Il ne faut pas inventer le seuil pour le carpocapse ou une autre espèce, ni transférer un modèle d'une région à une autre sans contrôle.

## Prévention spécifique

Filets : sélectionner maillage, résistance, ventilation et fermeture selon le ravageur ; éviter de couvrir une parcelle déjà infestée et prévoir la pollinisation si nécessaire. Pièges englués : utiles pour des tendances de vol sous abri, mais pas des mesures directes de densité sur plantes. Pièges à phéromones : spécifique à l'espèce et souvent au sexe, ils renseignent la dynamique du vol ; une absence de capture ne prouve pas l'absence de dégâts. Confusion sexuelle : méthode distincte du piégeage, visant à perturber les rencontres entre partenaires ; elle dépend de la pression, de la géométrie des parcelles et du dispositif homologué. R08-20.

Les nématodes sont écologiquement diversifiés. Les espèces libres participant aux chaînes trophiques du sol ne sont pas assimilables aux espèces phytoparasites. Pour une suspicion de Meloidogyne ou de nématode à kyste, confirmer le taxon avant de construire une rotation. L'efficacité d'un couvert ou d'une variété résistante dépend de l'espèce ou population. Ne pas disperser le sol suspect sur d'autres parcelles.

Niveau de preuve : A pour la biologie générale ; B/C pour les dispositifs et seuils spécifiques. Les fiches de diagnostic distinguent ravageur, stade nuisible et méthodes de suivi.

# 8.08 — Protection intégrée : seuils, surveillance et décision

> Résumé scientifique. La protection intégrée organise des mesures préventives et curatives proportionnées, avec surveillance et évaluation. L'éradication de tout organisme n'est ni l'objectif biologique ni un objectif réaliste dans un agroécosystème ouvert.

L'annexe III de la directive 2009/128/CE établit des principes généraux de lutte intégrée : prévention, observation, décision éclairée, préférence pour des moyens non chimiques efficaces lorsque possible, sélection des interventions limitant les effets indésirables, gestion des résistances et examen des résultats. L'application pratique dépend des cultures, de la réglementation et des contraintes de l'exploitation. R08-21.

## Plan de surveillance reproductible

Définir l'unité d'échantillonnage : plante entière, feuille d'un étage donné, piège-jour ou mètre linéaire de rang. Sur un bloc de 500 m², un exemple de plan consiste en cinq stations réparties entre bord et intérieur, chacune comprenant dix plantes sélectionnées à l'avance. Les stations constituent des sous-échantillons ; elles ne sont pas cinq exploitations indépendantes. Suivre la même unité d'une date à l'autre ou utiliser une procédure aléatoire explicitée. Photographier les cas douteux. Les pièges sont datés, espacés selon le dispositif et rapportés à leur durée d'exposition.

Pour un comptage de 34 pucerons sur 20 feuilles, la densité moyenne est 1,7/feuille ; la variance et la proportion de feuilles infestées renseignent la distribution. À densité moyenne égale, une colonie localisée demande une réponse différente d'une infestation homogène. Si 8 captures sont observées en 4 jours sur 2 pièges, le taux moyen est 1 capture/piège/jour, à condition que les deux pièges soient fonctionnels pendant les quatre jours.

## Seuil économique et seuil d'action

Un modèle classique du seuil de dommage économique s'écrit EIL = C / (V × I × D × K), où C est le coût d'intervention en €/ha, V la valeur de production en €/kg, I le dommage par individu, D la perte de rendement par unité de dommage en kg/ha et K la fraction de dommage évitée. Les unités d'I et D doivent être compatibles avec la densité recherchée. Une version agrégée utilise L, perte de rendement par unité de densité : EIL = C/(V L K). Exemple fictif : C = 120 €/ha, V = 2 €/kg, L = 15 kg/ha pour une unité de densité, K = 0,6 ; EIL = 6,67 unités de densité. Il s'agit d'une construction économique illustrative, pas d'un seuil de pucerons.

Le seuil d'action précède le seuil de dommage si l'intervention demande du temps ou si la population croît. En présence de risque sanitaire réglementé ou de transmission virale, le seul raisonnement économique n'est pas suffisant. Les seuils doivent aussi intégrer les pollinisateurs, les auxiliaires, la qualité de récolte et les effets non ciblés. Un seuil d'intervention validé peut être disponible dans un BSV, une fiche technique locale ou un modèle d'aide à la décision ; il n'est pas remplacé par le calcul fictif ci-dessus. R08-22.

![Figure 8.06 — Décision en protection intégrée](../05-illustrations/svg/figure-08-06.svg)

*Source et lecture : logigramme original inspiré des principes de l'annexe III de R08-21 ; les décisions réglementaires priment sur un seuil économique.*

## Quantifier une intervention

L'aire sous la courbe de progression de la maladie (AUDPC) approxime l'intégrale de sévérité dans le temps par trapèzes : AUDPC = Σ [(yᵢ + yᵢ₊₁)/2] (tᵢ₊₁ − tᵢ), exprimée en %·jours si y est en pourcentage. Pour les sévérités 5, 15, 30 % aux jours 0, 7, 14, AUDPC = 227,5 %·j. Une autre modalité 5, 10, 15 % donne 140 %·j. La réduction relative est 38,5 %, sous réserve de comparabilité. Elle ne signifie pas une augmentation de rendement de 38,5 %. Le classeur contient ces deux trajectoires.

Pour un ravageur mesuré avant/après, la correction de Henderson-Tilton tient compte de l'évolution du témoin : efficacité = 100[1 − (T_après/T_avant)(C_avant/C_après)]. Avec T_avant=40, T_après=15, C_avant=50 et C_après=60, l'efficacité calculée est 68,75 %. Sans réplicats indépendants ni données d'incertitude, cette estimation descriptive ne prouve pas un effet causal. Les dénominateurs nuls rendent le calcul indéfini ; il ne faut pas remplacer arbitrairement un zéro par 1.

Niveau de preuve : A pour les principes de décision et de mesure ; les exemples sont fictifs. L'efficacité, les coûts et les seuils spécifiques nécessitent des données locales.

# 8.09 — Lutte biologique : prédateurs, parasitoïdes et microorganismes

La lutte biologique utilise des organismes vivants pour limiter une population nuisible. Le biocontrôle au sens du droit français est une catégorie plus large comprenant notamment des agents et produits fondés sur des mécanismes naturels ; son statut n'est pas identique à celui de l'agriculture biologique. La lutte biologique par conservation vise à préserver les ennemis naturels déjà présents. La lutte augmentative consiste à introduire des auxiliaires en quantité déterminée ; l'introduction classique visant une implantation durable exige une évaluation réglementaire et écologique particulière.

## Prédateurs et parasitoïdes

Un prédateur consomme généralement plusieurs proies au cours de son développement ou de sa vie. Un parasitoïde utilise un hôte individuel, à l'intérieur ou à l'extérieur duquel se développe sa descendance, causant généralement sa mort. Chez les parasitoïdes de pucerons, une momie peut révéler le développement du parasitoïde ; une ouverture ronde témoigne souvent de l'émergence, mais l'identification précise peut nécessiter un spécialiste. Des hyperparasitoïdes attaquent les parasitoïdes eux-mêmes, limitant parfois le service rendu.

| Auxiliaire ou groupe | Cible habituelle | Condition importante |
|---|---|---|
| Coccinellidae aphidiphages | Colonies de pucerons | Larves et adultes selon espèce ; disponibilité des proies |
| Syrphidae aphidiphages | Pucerons au stade larvaire | Adultes souvent floricoles ; ressources florales |
| Chrysoperla spp. | Petits arthropodes, pucerons | Stade larvaire, sensibilité aux interventions |
| Aphidius spp. | Certaines espèces de pucerons | Identification de l'hôte, climat et hyperparasitisme |
| Encarsia formosa | Aleurodes, notamment sous serre | Espèce cible, température, historique des traitements |
| Phytoseiulus persimilis | Tétranyques | Humidité, température et densité de proies |
| Orius spp. | Thrips et autres petites proies | Ressources complémentaires, conditions sous abri |
| Trichogramma spp. | Œufs de certains lépidoptères | Synchronisation avec la ponte, espèce autorisée |

Ces relations sont des indications de groupes fonctionnels, pas des prescriptions de lâchers. Le choix du taxon, le nombre d'individus, la fréquence et les conditions d'implantation doivent être validés pour la culture et l'usage, et respecter le régime d'introduction applicable. R08-19.

![Figure 8.07 — Régulation trophique et voies indirectes](../05-illustrations/svg/figure-08-07.svg)

*Source et lecture : réseau conceptuel original. Les flèches indiquent la consommation ou le soutien d'une fonction ; un auxiliaire peut lui-même être une proie.*

## Microorganismes de biocontrôle

Des préparations de Bacillus thuringiensis destinées à certaines chenilles contiennent des protéines insecticides qui, après ingestion par une larve sensible, perturbent l'épithélium intestinal ; la souche, la toxine, le stade et la spécificité conditionnent l'effet. Des champignons entomopathogènes tels que certaines souches de Beauveria ou Metarhizium peuvent infecter les arthropodes à travers la cuticule ; leur efficacité dépend notamment de la formulation et du microclimat. Des nématodes entomopathogènes associés à des bactéries symbiotiques recherchent certains hôtes dans les conditions appropriées. Des antagonistes microbiens de maladies végétales peuvent agir par compétition, antibiose, parasitisme ou induction de défense. Aucune souche ne doit être assimilée à toutes celles de son genre.

Il ne faut pas fabriquer ou multiplier artisanalement un agent microbien de traitement à partir de matériel de culture contaminé. La pureté, l'identité, la concentration viable, l'efficacité et la sécurité ne sont alors pas garanties. Utiliser uniquement des préparations dont le statut et les conditions sont vérifiés, et éviter les rejets vers les milieux naturels. Pour les agents phytopharmaceutiques, consulter E-Phy ; pour les macro-organismes, vérifier le cadre spécifique, notamment en cas d'organismes non indigènes. R08-23, R08-24.

## Modèle proie-prédateur et limites

Dans un modèle de Lotka-Volterra, dP/dt = aP − bPA et dA/dt = ebPA − mA, P représente la densité de proies et A la densité d'auxiliaires ; a et m sont des taux temporels, b une interaction calibrée et e une conversion. La forme suppose une rencontre proportionnelle aux densités et des ressources non limitantes pour les proies. Un modèle de réponse fonctionnelle de type II, f(P)=aP/(1+ahP), introduit un temps de manipulation h ; le nombre de proies consommées par prédateur et par jour sature à 1/h. Avec des paramètres fictifs a=0,2 et h=0,1 j, pour P=20 dans l'unité retenue, f(P)=2,86 proies/jour et le maximum théorique est 10. Les modèles ne déterminent pas un taux de lâcher sans calibration.

Niveau de preuve : A pour les principes écologiques et les mécanismes de groupes, B/C pour les performances locales. Les résultats d'un lâcher sous serre ne sont pas transférables à une parcelle ouverte.

# 8.10 — Substances naturelles et molécules actives : de la chimie à l'efficacité

> Résumé scientifique. La nature d'origine d'une molécule ne définit ni sa toxicité ni son efficacité. Pour un effet phytosanitaire, l'exposition à la substance active, son mode d'action, son devenir et la sensibilité de la cible comptent davantage que son étiquette « naturelle ».

## Classes chimiques et modes d'action

Les produits végétaux contiennent des mélanges de substances hydrophiles et lipophiles. Les terpénoïdes proviennent notamment des voies du mévalonate et du MEP ; les phénoliques comprennent des composés issus de la voie du shikimate et de la phénylpropanoïdie ; les alcaloïdes regroupent des molécules azotées de structures et d'activités très diverses. La composition varie selon le génotype, l'organe, le stade, l'environnement, le séchage et la conservation. Une huile essentielle n'est pas une infusion concentrée : son mode d'extraction et sa composition sont différents.

| Famille ou substance | Exemple de mode d'action étudié | Limite de transposition |
|---|---|---|
| Terpénoïdes volatils | Perturbation de comportements, membranes ou systèmes nerveux selon molécule | Volatilité, formulation, effets non ciblés |
| Pyréthrines | Perturbation des canaux sodiques neuronaux | Insectes utiles et organismes aquatiques exposés ; statut produit |
| Azadirachtine | Effets sur alimentation et développement de certains insectes | Formulation, espèce et stade ; ne pas assimiler à toute huile de neem |
| Dérivés de glucosinolates | Produits de dégradation biologiquement actifs | Conditions d'hydrolyse, phytotoxicité, dispersion |
| Composés soufrés d'Allium | Réactivité avec des groupes thiols, activité antimicrobienne in vitro | Instabilité et composition variables |
| Salicylates | Interaction possible avec les voies de défense | Salicine, acide salicylique et aspirine ne sont pas interchangeables |
| Chitosane | Interactions avec surfaces microbiennes, élicitation | Forme chimique, masse moléculaire et désacétylation |
| Bicarbonates | Modification du milieu de surface, effet sur certains champignons | Risque salin et phytotoxicité ; sel et usage exacts |

Le mode d'action d'une molécule isolée n'est pas celui d'un extrait non caractérisé. Les travaux sur les insecticides botaniques soulignent l'écart fréquent entre les bioessais expérimentaux et les produits utilisables en conditions de production. Une substance active d'origine végétale peut être irritante, allergisante ou toxique ; une substance synthétique peut présenter un profil de risque différent. La décision doit reposer sur les caractéristiques et les conditions réelles d'usage, pas sur l'opposition naturel/synthétique. R08-25, R08-26.

## Exposition, dose-réponse et persistance

L'efficacité d'un produit dépend de sa concentration au site cible et de la durée d'exposition. Une relation dose-réponse simplifiée peut être représentée par E = Emax × Cʰ/(EC50ʰ + Cʰ), où EC50 est la concentration donnant la moitié de l'effet maximal et h un coefficient de forme. Ce modèle peut décrire une réponse in vitro ; EC50 sur milieu de culture n'est pas une dose en g/ha. Il faut prendre en compte dépôt sur les feuilles, photodégradation, adsorption, pluie, biodégradation, croissance du couvert et accès à la cible.

Pour une décroissance de premier ordre, C(t) = C₀ exp(−kt), et t½ = ln(2)/k. Un composé dont la demi-vie hypothétique est 2 jours passe de 10 à 1,25 mg/L en 6 jours en système fermé répondant au modèle. Une concentration sur feuille réelle ne suit pas nécessairement cette loi : les pluies et le renouvellement des tissus créent des discontinuités. Ne pas employer ce modèle pour déterminer un délai avant récolte. Seules les conditions réglementaires applicables et les données de résidus pertinentes fixent les usages autorisés.

![Figure 8.08 — De l'activité in vitro à l'efficacité agronomique](../05-illustrations/svg/figure-08-08.svg)

*Source et lecture : chaîne de preuve originale inspirée de R08-17 et R08-25. Chaque étape nécessite des données ; une flèche n'implique pas que la suivante soit satisfaite.*

## Lire une expérimentation de traitement naturel

Exiger l'identité botanique et la partie utilisée, l'origine du matériel, le procédé, le solvant, la concentration de matière végétale et, si possible, les molécules dosées. Vérifier si l'étude mesure une inhibition sur boîte de Petri, une mortalité d'insectes confinés, un dommage sur plante entière ou un résultat agronomique. Un résultat statistiquement significatif peut rester trop faible pour présenter un intérêt économique. Le coût inclut collecte, préparation, filtrage, temps, matériel, applications et éventuelles pertes de qualité.

Une revue de terrain portant sur les substances de base conclut que certaines peuvent compléter ou, selon le contexte, remplacer certains traitements ; les résultats dépendent fortement du couple culture-agent, de la substance et des modalités. Un essai en vigne sur cinq campagnes constitue un niveau de preuve plus proche de l'usage agricole qu'une simple inhibition in vitro, mais ne s'étend pas aux autres cultures ou à d'autres formulations. R08-17, R08-18.

Les effets sur les organismes non ciblés doivent être évalués indépendamment. La disparition des pucerons accompagnée d'une diminution de parasitoïdes ou d'une brûlure foliaire n'est pas nécessairement un bénéfice net. Voir chapitres 8.12 à 8.16 pour les exigences d'emploi et les indicateurs.

# 8.11 — Préparations végétales : méthodes, standardisation et fiches d'usage

## Quatre procédés distincts

La macération aqueuse extrait des substances solubles à température modérée. La température, le temps, le rapport matière/eau et l'agitation influencent le rendement. Une macération prolongée peut devenir une fermentation, donc modifier la composition. L'infusion utilise un apport d'eau chaude puis un temps de contact ; la décoction maintient la matière dans l'eau chauffée pendant un temps spécifié. La température peut améliorer l'extraction de certains composés et dégrader d'autres. La fermentation transforme des molécules grâce à une activité microbienne et peut générer des acides organiques, des composés azotés et des gaz. Une odeur ou un arrêt des bulles ne démontre ni stabilité chimique, ni stérilité, ni activité phytosanitaire.

Ces procédés sont décrits à des fins de compréhension. Les paramètres opérationnels de fabrication et d'application doivent provenir d'une fiche d'usage officielle correspondant à la substance, au procédé et à la culture. Une préparation à base de végétaux consommables destinée à la biostimulation n'est pas automatiquement autorisée en tant que fongicide ou insecticide. R08-27 à R08-31.

| Procédé | Paramètres à tracer | Indice de qualité insuffisant |
|---|---|---|
| Macération | Partie, masse sèche/fraîche, eau, température, durée | Couleur ou odeur seule |
| Infusion | Température initiale, durée, volume final, filtration | Température de départ sans courbe de refroidissement |
| Décoction | Rapport masse/eau, durée de chauffage, évaporation, refroidissement | Masse de plante sans distinction frais/sec |
| Fermentation | Matière, pH, température, durée, récipient, conditions d'aération | Fin du dégagement gazeux seule |

Pour toute préparation conforme : identifier l'espèce avec certitude, exclure matériel souillé, conserver la traçabilité du lot et utiliser des récipients dédiés. Éviter les mélanges improvisés, les concentrés non vérifiés, les applications sur fleurs et les rejets dans l'eau. Ne pas stocker une préparation fermentante dans un récipient hermétique susceptible de monter en pression. Les préparations ne sont pas des denrées alimentaires. Respecter les restrictions de manipulation, d'exposition, de stockage et de récolte propres au cadre applicable.

## Concentrations : matière végétale et principe actif

Le rapport C₀=m/V correspond à une charge nominale de matière végétale (g/L). Si 100 g de plante fraîche contiennent 20 % de matière sèche, la matière sèche introduite est 20 g. Le rendement d'extraction d'un composé et sa teneur dans la matière sèche sont des variables distinctes. Si la teneur hypothétique est 10 mg/g sec et le rendement d'extraction 40 %, 20 g secs fournissent théoriquement 80 mg du composé ; dans 2 L, la concentration calculée vaut 40 mg/L. Ces hypothèses ne correspondent à aucune espèce particulière. Il faut une mesure analytique pour les transformer en données réelles.

La dilution obéit à C₁V₁ = C₂V₂ si le soluté est conservé. Pour une dilution par un facteur 10, un volume de concentré est complété par neuf volumes de solvant jusqu'au volume final. Une dilution « à 10 % » désigne ici 10 % de concentré dans le volume final ; elle ne signifie pas ajouter 10 % d'eau au concentré. Le classeur inclut des calculs de dilution à partir de valeurs entrées par l'utilisateur, non des doses automatiques d'application.

![Figure 8.09 — Chaîne de traçabilité d'une préparation végétale](../05-illustrations/svg/figure-08-09.svg)

*Source et lecture : schéma original ; aucune des étapes ne vaut validation de l'activité ou de l'innocuité d'une préparation.*

## Fiches documentaires : prêle, ortie, saule et autres substances

**Prêle des champs — Equisetum arvense.** L'approbation européenne initiale comme substance de base date de 2014 (R08-32). Le document officiel belge qui reprend des conditions du rapport d'examen SANCO/12386/2013 présente une décoction pour certaines cultures : partie aérienne sèche conforme, 200 g dans 10 L, trempage 30 min, chauffage à ébullition 45 min, refroidissement, filtration et dilution au dixième ; charge théorique finale 2 g/L de matière sèche, utilisation dans les 24 h. Le document distingue une variante à 225 g/10 L (2,25 g/L finaux) pour certaines autres cultures. Il est indispensable de différencier E. arvense des espèces voisines, notamment E. palustre. Il s'agit d'une transcription synthétique de paramètres documentés, pas d'une autorisation générique en France ; vérifier les annexes actualisées du rapport européen, la cible, la culture et les conditions avant tout emploi. R08-33. L'hypothèse d'une action de la silice ne suffit pas à démontrer le mécanisme de la décoction.

**Ortie — Urtica spp.** Approbation initiale en 2017 (R08-34). Les usages approuvés ne couvrent pas toute forme de purin, et les macérations phytosanitaires doivent être distinguées des préparations biostimulantes. Consulter le rapport d'examen applicable à l'usage : partie, état sec ou frais, ratio, temps de contact, éventuelle dilution, cible, stade, nombre d'applications et intervalle avant récolte. La recette de fermentation de longue durée souvent citée pour la fertilité n'est pas interchangeable avec le procédé phytosanitaire. Le présent tome ne fournit pas de dosage d'ortie prêt à appliquer : les annexes techniques à jour n'ont pas été contrôlées dans leur intégralité.

**Écorce de saule — Salix spp. cortex.** Approbation initiale en 2015 (R08-35) pour des usages définis dans le rapport d'examen. Les composés phénoliques, dont des salicylates, suscitent un intérêt pour la défense induite, mais l'effet du mélange n'est pas déductible de la présence de salicine. L'infusion réglementaire doit être distinguée d'une décoction empirique d'un rameau entier. Espèce, partie et qualité, procédé et dose restent à vérifier selon le rapport d'examen actualisé. Aucune substitution par aspirine ou ajout empirique de salicylates n'est recommandé.

**Chitosane et chlorhydrate de chitosane.** Il s'agit de substances distinctes à ne pas confondre avec des extraits de plantes. La forme chimique, la qualité, les usages et la solubilité déterminent le produit utilisable. Des travaux de terrain en vigne documentent certaines stratégies (R08-18), mais ne justifient pas une fabrication artisanale à partir de déchets animaux. Vérifier la fiche officielle de la forme exacte et ses restrictions (R08-31).

**Lécithines, bicarbonate de sodium, lait ou lactosérum.** Exemples de substances figurant dans le cadre européen des substances de base, avec des usages et spécifications qui doivent être consultés séparément. La présence d'un aliment dans la cuisine ne dispense pas de vérifier les conditions phytosanitaires. Les dépôts, le pH, les sels, les résidus et la conservation peuvent constituer des contraintes. Ne pas assimiler bicarbonate de sodium et bicarbonate de potassium, lait et lactosérum, ni une formulation alimentaire à un produit autorisé pour un usage donné. R08-31, R08-36.

**Consoude, ail, tanaisie, absinthe, huiles essentielles.** Les préparations végétales de ces plantes sont souvent citées par les praticiens. Leur composition et leur sécurité varient ; certaines espèces contiennent des composés toxiques. Les usages de biostimulation et de protection ne sont pas interchangeables. Données scientifiques insuffisantes pour une posologie générale et un calendrier phytosanitaire universel. L'absence de recette ici est volontaire et ne présume pas l'absence de résultats spécifiques. Voir les études et la base européenne avant d'envisager un usage.

## Registre et contrôle d'un lot

Attribuer un identifiant unique. Noter date, opérateur, matière et fournisseur, partie, identification botanique, état sec/frais, masse, volume initial et final, procédé, température, durée, pH si pertinent, filtration, dilution, date limite d'emploi, destination, justification et référence d'autorisation. Enregistrer les observations de phytotoxicité et le devenir des reliquats. Si une donnée obligatoire manque, suspendre l'usage. La fiche de fabrication fournie en annexe et le registre CSV permettent d'appliquer cette démarche sans présumer une autorisation.

Niveau de preuve : B/C pour les performances rapportées d'usages spécifiques, D pour les recettes extrapolées ; les textes réglementaires ne sont pas des essais d'efficacité. Les coûts sont à calculer avec les prix et temps réels, et les valeurs d'exemple dans le classeur sont fictives.

# 8.12 — Réglementation française et européenne : vérifier avant l'emploi

Le cadre réglementaire est un ensemble de règles qui évoluent. Ce chapitre présente une démarche de vérification, non une liste exhaustive d'autorisations. Une référence dans un ouvrage ne remplace ni la fiche E-Phy à jour, ni le rapport d'examen de la Commission, ni l'étiquette et les conditions spécifiques applicables. Les exigences de la catégorie d'utilisateur, de la protection de l'eau, de la sécurité du travail, de la santé des végétaux et des pollinisateurs peuvent s'ajouter.

## Catégories à ne pas confondre

| Catégorie | Référence principale | Vérification à effectuer |
|---|---|---|
| Produit phytopharmaceutique (PPP) | Règlement CE 1107/2009 | AMM, produit exact, usage, conditions, catégorie d'utilisateur |
| Substance de base | Art. 23 du règlement et partie C du règlement 540/2011 | Substance et qualité exactes, rapport d'examen et usages |
| PNPP à usage biostimulant | CRPM L.253-1 et cahiers des charges applicables | Composition, procédé, statut, fonction revendiquée |
| Produit de biocontrôle | CRPM L.253-6 et cadre des listes pertinentes | Statut, AMM pour PPP ou régime des macro-organismes |
| Produit utilisable en AB | Règlement UE 2018/848, règlement 2021/1165, annexe I | Compatibilité AB et autorisation d'usage nationales |
| Macro-organisme non indigène | Régime français spécifique | Souche/organisme, territoire et décision ou dispense pertinente |

Le règlement CE 1107/2009 encadre les produits destinés à la protection des plantes. Les substances de base approuvées relèvent d'un régime spécifique : leurs usages sont définis par les conditions d'approbation, notamment les rapports d'examen. Une approbation au niveau européen d'une substance active n'est pas une autorisation de n'importe quel produit formulé. L'article L.253-1 définit les PNPP françaises par leur composition en substances de base ou en substances naturelles à usage biostimulant et leur procédé. L'arrêté du 14 juin 2021 approuve un cahier des charges pour les PNPP biostimulantes issues de parties consommables. Les usages phytosanitaires ne sont pas conférés par la seule conformité à ce cahier des charges. R08-27 à R08-31, R08-37.

## Procédure de décision

1. Définir la fonction revendiquée : protection contre un organisme nuisible, stimulation nutritionnelle, correction d'un trouble physiologique ou autre usage. Déterminer le régime applicable avant de choisir la substance.
2. Pour un PPP, rechercher la dénomination et, le cas échéant, le numéro d'AMM dans E-Phy. Contrôler le statut, le couple culture-usage, le stade, la dose, le mode d'application, le nombre maximal, l'intervalle, le délai avant récolte et les autres prescriptions. Si le produit est retiré, vérifier les dates limites de distribution et d'utilisation éventuellement applicables.
3. Pour une substance de base, partir de la liste de la Commission et consulter son rapport d'examen, notamment annexes de préparation et d'usages. Comparer matière, qualité, procédé, culture, cible, stade et dose. Ne pas recopier une recette commerciale comme source de droit.
4. Si la production est certifiée biologique, vérifier l'admissibilité de la substance et du produit au regard du règlement bio et des exigences de l'organisme certificateur. « Biocontrôle », « faible risque », « naturel » et « utilisable en agriculture biologique » ne sont pas synonymes.
5. Vérifier les conditions de protection des pollinisateurs, les zones et distances de sécurité, les conditions météorologiques, les équipements de protection et obligations liées à l'utilisateur. Enregistrer la vérification datée et l'usage effectivement réalisé.

![Figure 8.10 — Arbre de décision réglementaire](../05-illustrations/svg/figure-08-10.svg)

*Source et lecture : arbre original à partir de R08-23, R08-27 à R08-31, R08-37 à R08-39. Il ne rend pas une décision administrative.*

## Protection des pollinisateurs, santé humaine et milieu aquatique

L'arrêté français du 20 novembre 2021 encadre les applications phytopharmaceutiques pendant la floraison et sur les zones de butinage, avec des conditions d'emploi et des modalités particulières. Consulter la version en vigueur et les conditions de l'autorisation du produit ; un traitement nocturne n'est pas, à lui seul, une autorisation et ne garantit pas l'absence d'effet résiduel. R08-38. Les abeilles sauvages, les bourdons et les autres insectes floricoles doivent être pris en compte, pas seulement les ruches domestiques. Éviter la contamination des mares, fossés, habitats auxiliaires et eaux de surface. Les règles professionnelles de tenue de registre et de qualification doivent être vérifiées selon la catégorie et le statut du produit ou de l'utilisateur.

L'Anses évalue notamment les risques et bénéfices associés à l'introduction de macro-organismes non indigènes. Une espèce vendue à l'étranger ne doit pas être importée ni libérée sans vérification de la souche, du territoire et des règles applicables. R08-24, R08-39. Enfin, la santé des végétaux (R08-08) impose des obligations propres, indépendantes du traitement choisi.

## Cas pratiques

Un jardinier souhaite pulvériser une infusion maison contre une maladie de tomate. La première question est celle du régime phytosanitaire, non celle de la facilité de préparation. Une substance de base reconnue doit être utilisée selon les conditions de son usage précis ; une PNPP autorisée uniquement à visée biostimulante ne fournit pas de base juridique pour cet objectif. Un maraîcher souhaitant introduire un auxiliaire doit vérifier son identité et le cadre applicable ; la simple mention de l'espèce dans une fiche technique est insuffisante. Pour ces deux situations, faute d'une vérification complète, ne pas appliquer ou libérer.

Les textes cités ont été identifiés au 10 décembre 2026 ; les versions consolidées et autorisations doivent être relues à la date d'utilisation. La présente revue ne constitue pas un audit exhaustif de toutes les décisions nationales et locales.

# 8.13 — Biodiversité fonctionnelle, chaînes alimentaires et réseaux trophiques

La biodiversité comporte des niveaux génétiques, spécifiques et écosystémiques. La biodiversité fonctionnelle décrit la distribution de caractères ou de rôles écologiques : morphologie florale, période d'activité, régime alimentaire, capacité de dispersion, profondeur racinaire ou comportement de nidification. Une grande richesse spécifique peut coexister avec l'absence d'une fonction particulière. Deux espèces capables de remplir une même fonction peuvent différer par leur réponse à la sécheresse, au gel ou aux perturbations ; cette diversité de réponse peut contribuer à la stabilité.

## Chaînes, réseaux et effets indirects

Les producteurs primaires convertissent l'énergie lumineuse en biomasse. Les herbivores exploitent les tissus, les consommateurs secondaires exploitent d'autres animaux, les détritivores fragmentent la matière et les microorganismes la transforment. La plupart des espèces ne se rangent pas dans une chaîne unique : omnivorie, changement de régime entre stades, parasitisme et compétition produisent des réseaux. Les ressources d'une haie peuvent soutenir des ennemis naturels, mais aussi des organismes susceptibles d'endommager une culture. Une araignée peut capturer un ravageur ou un pollinisateur ; un oiseau peut manger à la fois des chenilles et des fruits.

La régulation dite descendante (top-down) dépend de la prédation et du parasitisme. La régulation ascendante (bottom-up) dépend des ressources et de la qualité des plantes hôtes. Un apport azoté élevé peut, selon les plantes et insectes, modifier les ressources alimentaires de l'herbivore. Des fourmis peuvent protéger certaines colonies de pucerons en échange de miellat et réduire l'accès des auxiliaires. Les interventions doivent examiner ces voies indirectes plutôt que simplement chercher à maximiser le nombre d'insectes prédateurs.

## Résultats de synthèses et limites

Dainese et collaborateurs (2019) ont assemblé 89 études et 1 475 sites pour examiner la relation entre biodiversité, pollinisation, régulation biologique et rendement. Les analyses soutiennent un rôle de la richesse des organismes fournisseurs de services, indépendamment de certaines mesures d'abondance ; l'hétérogénéité des systèmes et les analyses statistiques ne permettent pas de fixer un gain local universel. R08-40.

Tamburini et collaborateurs (2020) ont recensé 98 méta-analyses. Leur méta-analyse de second ordre rassemble 5 160 études originales et 41 946 comparaisons. En moyenne, la diversification renforce plusieurs services écosystémiques sans baisse moyenne détectée du rendement ; cette conclusion agrégée ne garantit pas l'absence de pertes sur une parcelle donnée. Les pratiques, comparateurs et indicateurs diffèrent et certaines études originales peuvent intervenir dans plusieurs synthèses. R08-41.

À l'inverse d'une relation simple entre proportion d'habitats naturels et suppression des ravageurs, Karp et collaborateurs (2018) ont analysé 132 études et 6 759 sites. Les réponses des ennemis naturels, ravageurs et dommages à la composition du paysage sont variables et ne se laissent pas réduire à une règle générale. R08-42. Ces résultats ne contredisent pas l'intérêt de la conservation des habitats ; ils montrent que la régulation des ravageurs doit être mesurée pour chaque système, avec des mécanismes plausibles et des comparateurs adéquats.

![Figure 8.11 — Échelle des preuves : paysages, bandes fleuries et services](../05-illustrations/svg/figure-08-11.svg)

*Source et lecture : nombres de sites, d'études et de comparaisons rapportés par R08-40 à R08-42 ; unités différentes non mises sur une même échelle de grandeur. La couverture d'une synthèse ne représente pas directement son effet.*

## Richesse, abondance et diversité

Richesse S = nombre de taxons observés à un niveau de détermination défini. Abondance N = nombre d'individus observés selon une unité d'effort. Pour les proportions pᵢ des taxons, l'indice de Shannon H = −Σ pᵢ ln(pᵢ) et le nombre effectif de taxons de Hill d'ordre 1 = exp(H). Pour les comptages fictifs 40, 30, 20, 10, H ≈ 1,280 et exp(H) ≈ 3,60. La richesse est 4 ; le nombre effectif tient compte de l'équitabilité. Deux jeux de données issus d'efforts de collecte différents ne sont pas directement comparables sans standardisation ou méthode d'estimation adaptée.

Un indicateur fonctionnel doit être choisi selon la question : visites florales compatibles avec la fécondation, proportion de pucerons parasités, densité de graines d'adventices consommées ou activité de décomposition. Une hausse de richesse n'est pas une mesure directe de chacun de ces services. Le plan de suivi sépare habitat, organisme et fonction.

# 8.14 — Pollinisateurs sauvages et infrastructures agroécologiques

## Pollinisation : distinguer visite et service

La pollinisation est le transfert de pollen vers un stigmate compatible. Elle ne se confond pas avec la visite florale, ni avec la fécondation, ni avec le rendement final. Des espèces autogames, anémogames ou dépendantes d'insectes répondent différemment à l'offre de pollinisateurs. Même chez une culture entomophile, un fruit peut avorter pour des raisons hydriques, nutritionnelles ou thermiques. La compatibilité des cultivars et la synchronisation de floraison sont également déterminantes (voir tome 6).

Les bourdons, abeilles solitaires, syrphes, autres diptères, coléoptères et lépidoptères participent à des degrés variables à la pollinisation. Les abeilles domestiques constituent un pollinisateur géré, non un substitut à toutes les espèces sauvages. Garibaldi et collaborateurs (2013) ont comparé 41 systèmes culturaux dans le monde et constaté une association positive entre visites d'insectes sauvages et nouaison, même en présence d'abeilles domestiques. L'ampleur relative des relations diffère selon les systèmes ; ce résultat ne signifie pas que doubler le nombre d'insectes doublera le rendement. R08-43.

## Bandes fleuries et haies : résultats quantitatifs

Albrecht et collaborateurs (2020), à partir d'une synthèse quantitative de travaux sur les aménagements floraux, ont observé en moyenne une augmentation de 16 % des services de régulation des ravageurs dans les champs adjacents à des bandes fleuries par rapport aux témoins. Les résultats pour la pollinisation et le rendement étaient plus variables ; les haies ne présentaient pas le même effet moyen détecté sur la régulation. L'amélioration du service n'est ni un nombre universel de ravageurs éliminés ni un gain de rendement de 16 %. Le rôle de la distance, de l'âge et de la diversité des aménagements mérite un suivi. R08-44.

Tschumi et collaborateurs (2015) ont étudié des bandes florales conçues pour favoriser les ennemis du criocère des céréales. Dans cette étude suisse comparant 10 champs de blé d’hiver avec bandes fleuries à 15 champs témoins, les densités de larves, les adultes de seconde génération et les dégâts aux plantes ont diminué respectivement de 40 %, 53 % et 61 % par rapport aux témoins. Le dispositif concernait des céréales et une cible spécifique ; les proportions de milieux non cultivés autour des parcelles couvraient 8–75 %. On ne peut appliquer directement ces pourcentages aux pucerons de serre ou aux jardins-forêts. R08-45.

![Figure 8.12 — Résultats publiés sur les bandes fleuries](../05-illustrations/svg/figure-08-12.svg)

*Source et lecture : R08-44 (méta-analyse, service de régulation) et R08-45 (expérience ciblée, céréales). Les pourcentages représentent des variables et dispositifs différents ; aucune moyenne entre ces quatre résultats n'est calculée.*

## Concevoir une infrastructure florale

Définir les organismes et périodes visés. Maintenir une continuité de fleurs de morphologies variées et des ressources de nidification, sans chercher à imposer une liste universelle d'espèces. Les floraisons précoces d'espèces ligneuses, les herbacées de printemps et d'été, et les ressources tardives peuvent former un complément saisonnier. Les abeilles terricoles ont besoin de substrats adaptés et de secteurs non perturbés ; les espèces cavicoles exploitent selon leur biologie des tiges, cavités ou bois. Une seule ruche ou un seul hôtel à insectes ne compense pas une absence de ressources ou un habitat contaminé. Les dispositifs artificiels doivent être adaptés et entretenus pour éviter la concentration de parasites.

| Groupe végétal candidat | Période indicative en climat tempéré | Fonction à examiner |
|---|---|---|
| Saule local, prunellier, autres ligneux adaptés | Fin d'hiver et printemps | Ressources florales précoces |
| Aubépine, fruitiers en fleur | Printemps | Ressources florales et structure de haie |
| Achillée, centaurées, ombellifères locales | Printemps à été selon espèces | Nectar accessible à différents insectes |
| Trèfles et lotier adaptés | Printemps à automne | Ressources pour certaines abeilles ; couverture |
| Lierre indigène, floraison tardive | Fin d'été et automne | Ressources tardives ; gestion sur supports appropriés |

Ce calendrier est un cadre de conception, non une donnée phénologique mesurée. Adapter le choix aux communautés locales, au sol, à la rusticité, aux risques d'invasion, à la toxicité pour les animaux et aux plantes hôtes des ravageurs. Privilégier des plants ou semences adaptés d'origine maîtrisée. Une bande fleurie ne doit pas servir de réservoir incontrôlé d'un agent réglementé.

## Calcul de la nouaison et du coût spatial

Sur des fleurs marquées, nouaison = 100 × fruits présents au stade fixé / nombre initial de fleurs. Comparer un lot accessible aux insectes, un lot avec exclusion appropriée et, si pertinent, une pollinisation manuelle contrôlée. Les sachets modifient parfois le microclimat ; éviter de confondre cet effet avec l'effet de la pollinisation. Les essais doivent porter sur des plantes comparables et plusieurs blocs.

Exemple de dimensionnement fictif : une parcelle de 100 m × 50 m comporte deux bandes de 3 m le long des côtés de 100 m. Elles occupent 600 m², soit 12 % de la surface brute. Si la production restante ne change pas par m², la récolte brute baisse de 12 %. Pour retrouver la récolte initiale, le rendement de la surface cultivée devrait augmenter de 1/(1−0,12)−1 = 13,64 %. Le calcul ignore les gains hors rendement, les coûts évités et la valeur de conservation. Il ne constitue pas une recommandation de largeur.

# 8.15 — Faune associée, habitats, corridors et lisières

## Oiseaux, amphibiens, reptiles, mammifères et organismes du sol

Les oiseaux insectivores peuvent exploiter des larves, des insectes adultes et d'autres invertébrés, mais leur effet sur les pertes agricoles dépend de la saison, de la disponibilité des proies et des cultures. Certains oiseaux consomment fruits, graines et jeunes plants. Une haie structurée peut offrir des abris, sites de nidification et ressources hivernales. Préserver les habitats existants, éviter les interventions perturbatrices en période sensible et respecter la protection des espèces et nids. Les nichoirs ne doivent être installés que lorsque leur emplacement, taille, accès, entretien et risque de prédation sont adaptés aux espèces visées.

Les amphibiens utilisent selon les espèces des habitats aquatiques de reproduction et des habitats terrestres pour le repos, l'alimentation ou l'hivernage. Le lien entre mare et milieu terrestre est donc important. Leur présence ne garantit pas une suppression mesurable des limaces. Les reptiles recherchent des gradients thermiques, des refuges et des proies ; les zones de pierres, lisières et végétation structurée peuvent fournir ces conditions. Ne pas capturer, déplacer ou introduire la faune sauvage pour peupler un nouvel habitat.

Les chauves-souris insectivores peuvent consommer de nombreux arthropodes, mais les régimes et services diffèrent selon les espèces et paysages. Les petits mammifères peuvent être insectivores, granivores ou herbivores et exercer des effets ambivalents ; les campagnols sont susceptibles d'endommager racines et jeunes arbres. Éviter les dispositifs pouvant empoisonner secondairement des prédateurs ou capturer sans distinction des espèces protégées. La conservation vise une mosaïque d'habitats fonctionnels plutôt que l'accumulation artificielle de populations.

La faune du sol comprend notamment annélides, collemboles, acariens, nématodes, protozoaires au sens fonctionnel large et divers arthropodes. Leurs activités influencent fragmentation, agrégation, circulation de matière et réseaux microbiens. Certains organismes du sol sont phytoparasites ; certains vers de terre ou autres espèces peuvent poser des problèmes d'introduction hors de leur aire. Ne pas transférer des terres, litières ou organismes d'un milieu à l'autre sans évaluation. Voir tome 2 pour les mécanismes pédologiques.

## Corridors et connectivité

La connectivité structurelle décrit l'organisation spatiale des éléments (haies, prairies, mares, bosquets). La connectivité fonctionnelle dépend de la capacité des organismes à se déplacer entre eux, de la qualité des habitats et des obstacles. Une haie peut être un corridor pour un groupe et une barrière pour un autre. Un réseau connecté peut également favoriser la dispersion d'un organisme envahissant ou d'un pathogène. La connectivité ne se résume donc pas à la longueur totale de haies.

Un modèle simple de coût de déplacement attribue une résistance à chaque maille du paysage, puis cherche un chemin de coût minimal entre deux habitats. Si une trajectoire traverse 50 m de milieu à coût 1 et 30 m à coût 5 par mètre, le coût hypothétique est 200 unités. Ces résistances ne sont pas des propriétés mesurées automatiquement : elles nécessitent des données sur les espèces, ou des hypothèses explicitement documentées. Un résultat cartographique ne démontre pas qu'un corridor est effectivement utilisé.

![Figure 8.13 — Mosaïque de refuges, lisières et corridors](../05-illustrations/svg/figure-08-13.svg)

*Source et lecture : plan conceptuel original sans échelle géographique ; il illustre la continuité d'habitats et les zones à protéger des dérives, non un aménagement exécutable.*

## Gestion des lisières et des haies

Conserver en priorité les éléments anciens et leur continuité, cartographier les arbres à cavités, le bois mort sécurisé, les talus, les zones herbeuses et les secteurs humides. Diversifier la structure verticale et horizontale lorsque cela est compatible avec le milieu. Un entretien alterné par tronçons laisse des refuges et évite la suppression simultanée de toutes les ressources. La taille doit respecter les périodes sensibles et les règles locales, notamment la protection des oiseaux nicheurs ; les obligations liées aux aides agricoles sont à vérifier séparément. La végétation au pied de la haie doit être gérée selon les objectifs, pas systématiquement rasée ou laissée sans surveillance.

Les fonctions hydrologiques et coupe-vent sont traitées dans les tomes 4 et 5. Ici, mesurer les floraisons, l'utilisation par la faune et les effets sur les cultures adjacentes. Le temps d'entretien, l'emprise au sol et la concurrence constituent des coûts réels ; les services de conservation ne se réduisent pas au chiffre d'affaires. Les synthèses R08-40 à R08-44 invitent à contextualiser les gains.

# 8.16 — Mares écologiques, espèces envahissantes et restauration

## Création et gestion des mares

Une mare écologique est un petit milieu aquatique dont la morphologie, l'hydropériode et la végétation offrent des habitats. Une mare d'irrigation et une mare de reproduction des amphibiens peuvent avoir des exigences contradictoires : le pompage en période de reproduction peut provoquer un assèchement ; les poissons peuvent consommer certains œufs et larves ; l'eutrophisation peut limiter l'oxygène et modifier les communautés. Dans un système productif, la séparation entre stockage technique et habitat aquatique mérite d'être envisagée.

Commencer par l'inventaire des zones humides existantes, des écoulements, des espèces protégées, des risques pour les personnes et animaux et des contraintes de droit de l'eau. Ne pas creuser ou drainer une zone humide existante pour créer une mare sans instruction appropriée. Les guides techniques de l'OFB/DREAL et de la LPO décrivent des principes de création et de gestion adaptés au contexte. R08-46, R08-47. Évaluer la perméabilité du sol, les apports et pertes, la topographie et le risque de débordement. Les matériaux et techniques d'étanchéité ne sont pas présélectionnés sans étude du terrain.

Prévoir une variation de profondeurs et des pentes permettant l'accès et la sortie de la faune. Conserver une zone tampon limitant engrais, sédiments et dérive phytosanitaire. Éviter l'introduction de poissons, de plantes d'origine incertaine ou d'animaux prélevés dans d'autres milieux pour une mare destinée à la biodiversité, sauf avis spécialisé justifié et conforme. Laisser s'établir la colonisation naturelle. Prévoir une prévention des chutes et noyades adaptée au site, notamment si des enfants ou du bétail fréquentent les lieux.

![Figure 8.14 — Coupe fonctionnelle d'une mare écologique](../05-illustrations/svg/figure-08-14.svg)

*Source et lecture : profil pédagogique original avec cotes d'exemple, inspiré des principes R08-46 et R08-47. Ni profondeur ni pente ne sont des prescriptions ; les conditions géotechniques, écologiques, réglementaires et de sécurité priment.*

Exemple de bilan hydrique fictif : à surface moyenne de 30 m², une perte nette d'eau de 4 mm/j correspond à 0,12 m³/j, soit 120 L/j. Sur 20 jours, sans apport et à surface constante, la perte serait 2,4 m³. En réalité la surface mouillée peut varier avec le niveau, et l'infiltration dépend du substrat. La conception doit considérer les années sèches et la fonction écologique recherchée. Une mare temporaire n'est pas nécessairement un habitat dégradé ; certaines espèces sont adaptées à l'assèchement saisonnier.

## Espèces exotiques envahissantes (EEE)

Une espèce exotique est introduite hors de son aire naturelle par l'activité humaine. Une espèce exotique envahissante se propage et engendre des impacts négatifs, selon le contexte et les définitions applicables. Une espèce indigène très dominante n'est pas une EEE par définition, bien qu'elle puisse gêner une production. Le classement réglementaire, les impacts écologiques et le risque agronomique constituent des dimensions distinctes. R08-48.

Les voies d'introduction comprennent plants, terre, engins, déchets verts, animaux, eau et échanges. La stratégie suit la prévention, détection précoce, évaluation du foyer, intervention autorisée et surveillance de la recolonisation. Ne pas déplacer des fragments végétatifs, graines ou terre contaminée. Certaines espèces se propagent à partir de petits fragments ; une coupe ou un broyage non maîtrisé peut aggraver le foyer. Identifier d'abord le taxon et consulter une fiche de gestion locale ou un spécialiste. Ne pas imposer de technique identique à la renouée, à l'ambroisie et aux plantes aquatiques envahissantes. Les mesures de destruction et d'élimination peuvent être encadrées.

## Restauration écologique : trajectoire et référence

Définir l'écosystème de référence ou l'objectif de fonctionnement (prairie, lisière, mare, haie, milieu ouvert). Laisser une succession spontanée peut restaurer certains processus mais aussi conduire à une fermeture incompatible avec la conservation d'espèces de milieux ouverts. L'objectif n'est pas toujours une forêt. Identifier les contraintes hydriques, pédologiques, historiques et les sources de recolonisation ; comparer des scénarios de régénération passive, gestion ciblée ou plantation. Réduire les pressions responsables avant d'introduire de nouvelles espèces.

Un plan de restauration précise indicateurs, état initial, échéances, interventions réversibles et points d'arrêt. Exemple : mesurer la couverture d'un taxon envahissant par quadrats fixes et la richesse d'espèces locales, suivre l'érosion et les zones mises à nu. Une diminution de l'envahissante de 60 à 20 % de recouvrement est une réduction de 40 points (66,7 % relativement), mais n'atteste pas à elle seule une restauration : le sol pourrait être nu et sensible à une nouvelle colonisation. La réussite est évaluée sur plusieurs indicateurs et saisons.

Niveau de preuve : A/B pour les mécanismes de restauration et risques liés aux introductions ; les profils et bilans présentés sont hypothétiques et les résultats des aménagements dépendent de la station.

# 8.17 — Répertoire de diagnostic : maladies, ravageurs et troubles

Les fiches ci-après sont des aides à l'orientation. Elles ne remplacent pas une identification analytique. Les mesures proposées sont prioritairement culturales, physiques ou de surveillance. Aucun traitement produit ou dosage universel n'est prescrit. Pour les organismes potentiellement réglementés, suivre le chapitre 8.12 avant de déplacer des échantillons. Les identifiants D08 sont stables et les fiches sont également fournies en JSON et CSV.

### D08-01 — Mildiou des solanacées

**Agent ou cause :** Phytophthora infestans (oomycète). **Hôtes :** Tomate, pomme de terre.

**Signes et diagnostic différentiel.** Taches irrégulières brunâtres, progression rapide, parfois duvet clair en bordure sous feuille. À distinguer de : Alternariose, brûlure, autres pourritures.

**Confirmation.** Examiner bordure active par temps humide ; diagnostic laboratoire si doute.

**Prévention et conduite.** Plants sains, ventilation, limiter mouillage foliaire, gérer repousses et résidus infectés selon contexte. **Suivi :** Relever nouvelles lésions et humidité ; isoler les foyers sans disperser les spores. Références : R08-02.

### D08-02 — Oïdium des cucurbitacées

**Agent ou cause :** Podosphaera xanthii et autres Erysiphales. **Hôtes :** Courgette, concombre, courge.

**Signes et diagnostic différentiel.** Feutrage poudreux blanc sur limbe, puis sénescence. À distinguer de : Résidus de pulvérisation, mildiou, sénescence.

**Confirmation.** Loupe puis microscopie si nécessaire.

**Prévention et conduite.** Cultivar moins sensible, aération, densité adaptée ; retrait raisonné de feuilles fortement atteintes. **Suivi :** Noter pourcentage de surface touchée sur feuilles de même âge. Références : R08-03, R08-04.

### D08-03 — Mildiou des cucurbitacées

**Agent ou cause :** Pseudoperonospora cubensis. **Hôtes :** Concombre, courge.

**Signes et diagnostic différentiel.** Taches anguleuses jaunes limitées par nervures ; sporulation sombre en face inférieure selon conditions. À distinguer de : Bactériose angulaire, carence, oïdium.

**Confirmation.** Observer dessous des feuilles ; laboratoire.

**Prévention et conduite.** Ventilation, irrigation sans mouillage prolongé, surveillance météo. **Suivi :** Cartographier extension aux nouvelles feuilles. Références : R08-03.

### D08-04 — Pourriture grise

**Agent ou cause :** Botrytis cinerea. **Hôtes :** Tomate et nombreuses cultures.

**Signes et diagnostic différentiel.** Pourriture sur tissus lésés ou sénescents, sporulation grise. À distinguer de : Sclérotiniose, pourriture bactérienne.

**Confirmation.** Observer spores et tissus ; confirmation si nécessaire.

**Prévention et conduite.** Réduire condensation, éviter blessures, retirer tissus malades en limitant dispersion. **Suivi :** Suivre humidité nocturne, blessures et nouveaux foyers. Références : R08-52.

### D08-05 — Sclérotiniose

**Agent ou cause :** Sclerotinia spp.. **Hôtes :** Laitue, haricot et autres hôtes.

**Signes et diagnostic différentiel.** Pourriture humide, mycélium blanc, sclérotes noirs possibles. À distinguer de : Botrytis, pourritures bactériennes.

**Confirmation.** Rechercher sclérotes et confirmer agent.

**Prévention et conduite.** Rotation avec non-hôtes selon espèce ; aération ; éviter dissémination des sclérotes. **Suivi :** Cartographier foyers pluriannuels. Références : R08-53.

### D08-06 — Alternariose de la tomate

**Agent ou cause :** Alternaria spp.. **Hôtes :** Tomate.

**Signes et diagnostic différentiel.** Taches nécrotiques parfois concentriques, souvent feuilles âgées. À distinguer de : Mildiou, septoriose, sénescence.

**Confirmation.** Microscopie ou analyse si symptômes non typiques.

**Prévention et conduite.** Plants sains, limiter éclaboussures, rotation et gestion de résidus. **Suivi :** Photographier évolution sur feuilles repérées. Références : R08-54.

### D08-07 — Fonte des semis

**Agent ou cause :** Complexe Pythium, Rhizoctonia, Fusarium et autres. **Hôtes :** Pépinières.

**Signes et diagnostic différentiel.** Non-levée, étranglement ou pourriture au collet, plantules couchées. À distinguer de : Excès d'eau, salinité, stress thermique.

**Confirmation.** Examiner racines et collet ; analyse du substrat et agents.

**Prévention et conduite.** Substrat sain, arrosage adapté, hygiène des contenants, éviter semis trop denses. **Suivi :** Comparer pertes par lot et plateau. Références : R08-01, R08-06.

### D08-08 — Flétrissement vasculaire

**Agent ou cause :** Fusarium ou Verticillium, autres causes. **Hôtes :** Tomate, aubergine.

**Signes et diagnostic différentiel.** Flétrissement progressif parfois unilatéral ; brunissement vasculaire possible. À distinguer de : Sécheresse, asphyxie, bactériose, nématodes.

**Confirmation.** Coupe prudente et analyse ; pas d'identification par brunissement seul.

**Prévention et conduite.** Cultivars ou porte-greffes adaptés, hygiène et gestion des hôtes. **Suivi :** Suivre mortalité par zone et historique de rotation. Références : R08-01, R08-06.

### D08-09 — Hernie du chou

**Agent ou cause :** Plasmodiophora brassicae (protiste). **Hôtes :** Brassicacées.

**Signes et diagnostic différentiel.** Racines déformées en masses, flétrissement diurne. À distinguer de : Galles de nématodes, défaut de drainage.

**Confirmation.** Examiner racines ; laboratoire en cas de doute.

**Prévention et conduite.** Limiter transfert de terre, rotation longue adaptée, drainage et pH raisonné selon analyse. **Suivi :** Suivre foyers sur plusieurs années ; ne pas supposer disparition rapide. Références : R08-05, R08-58.

### D08-10 — Bactériose foliaire

**Agent ou cause :** Pseudomonas, Xanthomonas et autres. **Hôtes :** Tomate, autres légumes.

**Signes et diagnostic différentiel.** Taches parfois huileuses, halo, nécrose ; symptômes non spécifiques. À distinguer de : Champignons, phytotoxicité, carence.

**Confirmation.** Isolation ou test moléculaire par laboratoire.

**Prévention et conduite.** Semences et plants sains, éviter manipulation humide, désinfecter matériel selon protocole. **Suivi :** Tracer lots et extension ; confirmer avant choix d'action. Références : R08-01, R08-06.

### D08-11 — Chancre bactérien suspect

**Agent ou cause :** Clavibacter michiganensis et autres. **Hôtes :** Tomate.

**Signes et diagnostic différentiel.** Flétrissement, lésions vasculaires, parfois taches sur fruits. À distinguer de : Fusariose, blessures, autres bactéries.

**Confirmation.** Contacter service compétent ; test de laboratoire.

**Prévention et conduite.** Isoler le lot, hygiène stricte ; éviter greffage et circulation de plants suspects. **Suivi :** Vérifier statut réglementaire selon matériel et organisme ; pas de transfert non conseillé. Références : R08-06, R08-08, R08-09.

### D08-12 — Virus TYLCV suspect

**Agent ou cause :** Tomato yellow leaf curl virus. **Hôtes :** Tomate.

**Signes et diagnostic différentiel.** Enroulement, jaunissement, nanisme, baisse de croissance. À distinguer de : Carence, stress hydrique, herbicide, autres virus.

**Confirmation.** Test viral et identification des aleurodes.

**Prévention et conduite.** Plants sains, filet adapté, gérer vecteurs et plantes hôtes ; aucune guérison virale curative démontrée. **Suivi :** Tracer lots, observer jeunes feuilles et vecteurs ; vérifier statut. Références : R08-07, R08-08, R08-09.

### D08-13 — Mosaïques virales

**Agent ou cause :** Virus divers, dont CMV et potyvirus selon culture. **Hôtes :** Cucurbitacées, solanacées.

**Signes et diagnostic différentiel.** Mosaïque, déformation, croissance irrégulière. À distinguer de : Nutrition, herbicide, viroses multiples.

**Confirmation.** Analyse virologique ; symptôme insuffisant.

**Prévention et conduite.** Plants sains ; réduire transmission mécanique ou vectorielle selon virus. **Suivi :** Tracer dates d'apparition, lots et distribution. Références : R08-03, R08-06.

### D08-14 — Galles racinaires

**Agent ou cause :** Meloidogyne spp.. **Hôtes :** Tomate et cultures sensibles.

**Signes et diagnostic différentiel.** Galles, racines altérées, faible vigueur par plages. À distinguer de : Hernie, nodosités symbiotiques, autres stress.

**Confirmation.** Examen des racines et analyse nématologique ; déterminer espèce.

**Prévention et conduite.** Plants et substrats sains ; rotation déterminée par gamme d'hôtes réelle. **Suivi :** Mesurer incidence et rendement ; éviter transport de terre. Références : R08-55.

### D08-15 — Pucerons

**Agent ou cause :** Aphididae. **Hôtes :** Nombreuses cultures.

**Signes et diagnostic différentiel.** Colonies, exuvies, miellat, déformation ; momies éventuelles. À distinguer de : Aleurodes, psylles, stress.

**Confirmation.** Loupe, identification de l'espèce et auxiliaires.

**Prévention et conduite.** Surveillance des jeunes pousses, exclusion adaptée, conserver auxiliaires et limiter excès d'azote. **Suivi :** Compter individus par feuille et colonies parasitées ; surveiller risque viral. Références : R08-56.

### D08-16 — Aleurodes

**Agent ou cause :** Trialeurodes vaporariorum, Bemisia tabaci. **Hôtes :** Tomate, concombre sous abri.

**Signes et diagnostic différentiel.** Petits adultes blancs et stades immatures sous feuilles, miellat. À distinguer de : Pucerons, cochenilles.

**Confirmation.** Loupe, détermination de l'espèce si nécessaire.

**Prévention et conduite.** Filets compatibles ventilation, plants contrôlés, auxiliaires adaptés. **Suivi :** Pièges standardisés et examen dessous de feuilles ; vérifier risques réglementés. Références : R08-06, R08-07, R08-24.

### D08-17 — Thrips

**Agent ou cause :** Thysanoptera. **Hôtes :** Légumes et fleurs.

**Signes et diagnostic différentiel.** Stries argentées, points fécaux, déformations. À distinguer de : Acariens, brûlure, virose.

**Confirmation.** Battage et loupe ; analyse si suspicion virale.

**Prévention et conduite.** Contrôler plants, surveiller fleurs et abris, auxiliaires adaptés. **Suivi :** Compter captures par piège-jour et individus par fleur. Références : R08-06, R08-09.

### D08-18 — Acariens tétranyques

**Agent ou cause :** Tetranychus spp.. **Hôtes :** Cultures sous abri et plein champ.

**Signes et diagnostic différentiel.** Piqûres chlorotiques, bronzage, toiles en forte infestation. À distinguer de : Thrips, carence, dessiccation.

**Confirmation.** Loupe sur face inférieure ; distinguer acariens prédateurs.

**Prévention et conduite.** Éviter stress hydrique, surveiller zones chaudes, prédateurs adaptés si usage autorisé. **Suivi :** Compter feuilles occupées et prédateurs. Références : R08-03, R08-06, R08-24.

### D08-19 — Chenilles des choux

**Agent ou cause :** Pieris, Plutella et autres. **Hôtes :** Brassicacées.

**Signes et diagnostic différentiel.** Trous, défoliation, frass, larves. À distinguer de : Limaces, altises, dégâts mécaniques.

**Confirmation.** Identifier œufs, larves et dégâts.

**Prévention et conduite.** Filets avant ponte avec fermeture correcte ; inspection et préservation auxiliaires. **Suivi :** Compter larves vivantes et dommages selon stade. Références : R08-58.

### D08-20 — Altises

**Agent ou cause :** Phyllotreta spp. notamment. **Hôtes :** Brassicacées.

**Signes et diagnostic différentiel.** Petits trous multiples, jeunes plants fortement touchés. À distinguer de : Limaces, autres coléoptères.

**Confirmation.** Observer coléoptères sauteurs.

**Prévention et conduite.** Filets adaptés et protection des levées, implantation vigoureuse. **Suivi :** Suivre pourcentage de plantules endommagées. Références : R08-58.

### D08-21 — Limaces et escargots

**Agent ou cause :** Gastéropodes. **Hôtes :** Semis, laitues, jeunes plants.

**Signes et diagnostic différentiel.** Morsures irrégulières, traces de mucus parfois. À distinguer de : Chenilles, oiseaux, autres défoliateurs.

**Confirmation.** Inspection nocturne et abris de suivi.

**Prévention et conduite.** Gestion des abris à proximité des levées, arrosage adapté, protection physique. **Suivi :** Compter captures par abri et nuit sans assimiler à densité totale. Références : R08-03, R08-58.

### D08-22 — Nécrose apicale

**Agent ou cause :** Désordre physiologique lié à distribution locale du calcium. **Hôtes :** Tomate, poivron.

**Signes et diagnostic différentiel.** Lésion sèche et déprimée à extrémité florale. À distinguer de : Pourritures infectieuses secondaires, brûlure.

**Confirmation.** Vérifier irrigation, salinité et croissance ; analyse nutritionnelle.

**Prévention et conduite.** Régulariser eau, préserver racines, corriger salinité ; ne pas chauler sans analyse. **Suivi :** Suivre nouveaux fruits ; les tissus nécrosés ne se réparent pas. Références : R08-57.

### D08-23 — Chlorose ferrique suspecte

**Agent ou cause :** Disponibilité du fer ou dysfonction racinaire. **Hôtes :** Cultures sensibles.

**Signes et diagnostic différentiel.** Jeunes feuilles chlorotiques entre nervures. À distinguer de : Carence Mn, virus, asphyxie, autres stress.

**Confirmation.** Analyse sol et tissu selon contexte ; pH, drainage, racines.

**Prévention et conduite.** Corriger cause de faible disponibilité, drainage et choix de porte-greffe ; pas de dose universelle. **Suivi :** Comparer nouvelles feuilles après correction. Références : R08-01, R08-06.

### D08-24 — Brûlure ou phytotoxicité

**Agent ou cause :** Chaleur, lumière, produit, sel ou mélange. **Hôtes :** Toutes cultures.

**Signes et diagnostic différentiel.** Nécrose exposée, distribution liée aux passages ou événements météo. À distinguer de : Maladies foliaires, déficit hydrique.

**Confirmation.** Reconstituer chronologie des traitements et microclimat ; comparer zone témoin.

**Prévention et conduite.** Arrêter exposition suspecte, corriger conditions, respecter conditions d'emploi. **Suivi :** Documenter lots, météo et évolution sur nouvelles feuilles. Références : R08-01, R08-23.


# 8.18 — Calendriers, protocoles de suivi et gestion adaptative

## Organiser une année de prévention

| Période indicative | Cultures et agents à suivre | Habitat et auxiliaires | Action de contrôle |
|---|---|---|---|
| Janvier–février | Historique, conservation des plants et tubercules | Inventaire des éléments refuges | Préparer plan de rotation, entretien compatible avec les espèces |
| Mars–avril | Levées, fontes, limaces, jeunes pousses | Floraisons précoces, premiers visiteurs | Contrôler substrats, irrigation, filets selon pression |
| Mai–juin | Pucerons, chenilles, maladies foliaires | Pollinisateurs, syrphes, parasitoïdes | Échantillonner bord et intérieur ; vérifier floraison avant toute intervention |
| Juillet–août | Stress hydrique, acariens sous serre, mildious selon météo | Continuité florale, zones fraîches | Mesurer température/humidité, suivre récoltes et foyers |
| Septembre–octobre | Pourritures, maladies de conservation | Fruits de haie, ressources tardives | Évaluer qualité des récoltes, gérer résidus selon diagnostic |
| Novembre–décembre | Bilan et préparation de la saison suivante | Inventaire des habitats, évaluation restauration | Consolider registres, revoir pratiques et indicateurs |

Ce calendrier correspond à un exemple général pour climat tempéré ; les dates réelles suivent la phénologie, les observations et les bulletins sanitaires, et non le mois seul. Il ne programme aucune pulvérisation automatique. Définir pour chaque culture les stades critiques : levée, croissance, floraison, nouaison, maturation, stockage. Utiliser les BSV pertinents, non comme ordres de traitement mais comme source d'information sur la pression régionale et les méthodes d'observation. R08-22.

## Protocole A — Observations phytosanitaires

1. Constituer un plan des parcelles avec identifiants, dates de semis, variétés, mode d'irrigation, précédents, interventions et zones refuges.
2. Sélectionner des stations représentatives ; établir la fréquence initiale d'observation et l'adapter à la croissance, aux alertes sanitaires et aux risques. Noter le nombre de plants examinés, l'organe, le stade, l'incidence et une échelle de sévérité définie.
3. Identifier les symptômes, les signes et les ravageurs ; noter les hypothèses concurrentes et le niveau de confiance. Enregistrer météo, auxiliaires, état hydrique et symptômes sur les plantes témoins.
4. Déterminer l'action en privilégiant la prévention et les mesures spécifiques adaptées. Documenter le diagnostic ou l'avis professionnel, le seuil utilisé, sa source et la vérification réglementaire si nécessaire.
5. Réévaluer avec la même méthode et consigner effets non ciblés, pertes et rendement commercialisable. Une amélioration n'est pas automatiquement causée par l'action.

## Protocole B — Suivi de biodiversité

Pour les pollinisateurs, le SPIPOLL repose sur une observation photographique standardisée de 20 minutes autour d'une plante en fleurs. Respecter le protocole officiel si les observations sont destinées au programme ; noter météo, contexte, plante et durée. R08-49. Les protocoles de l'Observatoire agricole de la biodiversité comprennent notamment des suivis d'abeilles solitaires, de papillons et de vers de terre. R08-50. Un relevé local inspiré d'un programme ne doit pas être annoncé comme conforme sans en respecter toutes les règles.

Pour un suivi propre à l'exploitation, définir un effort comparable (distance parcourue, durée, nombre de stations) et les limites de détection. Utiliser un taxon ou morphogroupe de niveau constant. Pour 3 transects de 50 m parcourus pendant 10 min chacun, exprimer séparément nombre d'observations par 150 m et par 30 min si tous les transects ont effectivement la même méthode. Les visites répétées sur une même station ne sont pas des observations indépendantes de la présence réelle. Ne pas manipuler la faune protégée. Les données géographiques sensibles doivent être traitées selon les recommandations du programme naturaliste.

## Protocole C — Comparaison de pratiques et BACI

Comparer l'aménagement (par exemple une bande fleurie) à des zones témoins comparables et effectuer des mesures avant puis après intervention. Le principe BACI (Before-After Control-Impact) consiste à estimer l'évolution relative de la zone aménagée à celle du témoin. Pour un indice fictif de visites passant de 10 à 18 dans la zone aménagée et de 12 à 15 au témoin, la différence de différences est (18−10)−(15−12)=5 unités. Ce nombre n'est pas une preuve sans réplicats indépendants, variabilité et hypothèse de tendances comparables. Évaluer aussi l'abondance des ravageurs et les dommages afin de distinguer hausse de biodiversité et service de protection.

## Tableau de bord annuel

| Indicateur | Unité | Interprétation |
|---|---|---|
| Incidence par culture et agent | % de plants symptomatiques | Fréquence, non gravité |
| Sévérité et AUDPC | %, %·jours | Progression, à échelle constante |
| Rendement commercialisable | kg/m² net et kg/bloc | Effet productif, pertes séparées |
| Temps d'observation et d'intervention | h/an | Coût et capacité de suivi |
| Visites florales standardisées | visites/20 min | Activité, non population totale |
| Richesse de morphogroupes | nombre par effort constant | Indicateur de diversité observée |
| Habitats semi-naturels | m², m et état qualitatif | Emprise, continuité et qualité |
| Dégâts non ciblés | catégorie et fréquence | Phytotoxicité, faune, habitat |

L'objectif annuel est de vérifier les fonctions écologiques et les performances de culture simultanément. Une intervention réussie à court terme peut compromettre la régulation à long terme ; un aménagement riche en espèces peut consommer trop d'espace pour un objectif de production particulier. La gestion adaptative prévoit ces arbitrages, consigne les décisions et révise les hypothèses en fonction des résultats. L'expertise INRAE sur les pesticides et la biodiversité insiste sur l'importance des effets non ciblés et des services écosystémiques ; les résultats ne se ramènent pas à l'efficacité immédiate contre le ravageur. R08-51.

Les procédures d'hygiène, de diagnostic, de suivi, de préparation documentée, d'évaluation des habitats et de vérification juridique sont fournies sous forme de registres. Les chapitres du tome 8 croisent les connaissances des tomes 2 et 3 (sols et défenses), 4 (hydrologie), 5 et 6 (habitats et associations), 7 (rotations et fertilité), 9 (semences et animaux) et 10 (coûts et indicateurs économiques).
