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

