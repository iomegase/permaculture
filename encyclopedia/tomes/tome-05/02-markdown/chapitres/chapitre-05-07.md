# 5.07 — Dimensionnement spatial, densité et simulation

## 5.07.1 — Densité, surface et marges d'accès

Pour un réseau rectangulaire régulier de pas e entre rangs et s sur le rang, D_th = 10 000/(e × s), en arbres ha⁻¹. Cette densité théorique ne tient compte ni des bordures ni des zones non plantables. La densité réelle N/A est calculée à partir du nombre de points implantés et de la surface brute en hectares. Un carré de 8 × 8 m représente 156,25 arbres ha⁻¹ théoriques ; une plantation de 30 × 10 m, 33,33 arbres ha⁻¹. Le choix dépend de la finalité, pas d'une valeur optimale universelle.

Pour deux couronnes de rayons projetés r₁ et r₂, prévoir une distance entre axes au moins égale à r₁ + r₂ + p si l'on souhaite conserver un passage libre p. Ce critère géométrique est conservateur pour des couronnes non symétriques et n'inclut ni racines ni ombre. Deux arbres de rayons 2,5 m et 2 m nécessitent 5,7 m d'écart pour un passage de 1,2 m. Un rang conduit en haie fruitière peut volontairement présenter un recouvrement, mais il faut alors conserver des allées indépendantes.

Pour un rectangle de largeur W, une marge m de chaque côté et un pas e, le nombre maximal d'axes régulièrement espacés est ⌊(W−2m)/e⌋ + 1, si W ≥ 2m. Appliquer le calcul sur l'autre dimension et vérifier chaque point. Les rayons adultes, les limites foncières, les réseaux et les zones protégées doivent être traités par contraintes spatiales, pas seulement par une moyenne de densité.

## 5.07.2 — Mesurer la surface réellement cultivable

Supposons un hectare carré avec des bandes d'arbres de 4 m de largeur, trois rangs de 90 m et des tournières de 5 m à chaque extrémité. Surface des bandes : 3 × 4 × 90 = 1 080 m². Tournières : 2 × 5 × 100 = 1 000 m². Surface cultivable inter-rangs : 10 000 − 1 080 − 1 000 = 7 920 m². Ne pas soustraire la même surface une deuxième fois : les bandes s'arrêtent aux tournières dans cet exemple.

Si la culture produit 4 t/ha cultivé, sa production est 3,168 t sur l'hectare brut. Un rendement de 3,168 t/ha brut n'indique pas en lui-même un effet physiologique des arbres : une partie de la diminution par rapport à 4 t/ha est simplement liée à l'emprise. Pour distinguer emprise et concurrence, définir le rendement par hectare cultivé, le rendement par hectare brut et la fraction cultivée. La production des arbres et de leur sous-étage peut ensuite être ajoutée dans un indicateur multi-produit correctement défini.

## 5.07.3 — Évolution de la fermeture du couvert

En première approximation, si N arbres ont des houppiers circulaires de rayon r et ne se chevauchent pas, la fraction de couverture est F = Nπr²/A. Pour six arbres sur 600 m², r = 2,25 m donne 15,9 %. À r = 3,5 m, F = 38,5 % à condition que les couronnes ne se chevauchent pas et soient entièrement dans la parcelle. Dès que la distance entre deux arbres devient inférieure à la somme des rayons, calculer une union de polygones ou rasteriser le plan ; plafonner simplement la somme à 100 % ne corrige pas les erreurs locales. Une projection de 40 % peut créer des zones totalement ombragées et d'autres très éclairées.

![Figure 5.07 — Densité théorique selon les pas de plantation](../../05-illustrations/svg/figure-05-07.svg)

*Source et lecture : modèle géométrique original D = 10 000/(e × s). Valeurs hors bordures, sans recommandation agronomique.*

Un outil de design numérique peut représenter les arbres par des objets paramétrés par âge : position, diamètre de couronne, hauteur, indice foliaire saisonnier, espèce, cultivar et porte-greffe. Pour chaque cellule de la grille, évaluer les recouvrements et l'accès. Calculer des ombres à plusieurs dates, puis confronter les résultats aux mesures. Le modèle Hi-sAFe (R05-10) va plus loin en couplant des processus spatiaux et temporels de croissance ; sa disponibilité ne dispense pas de choisir des paramètres valides pour les espèces et l'échelle du jardin.

## 5.07.4 — Optimisation multicritère et choix de compromis

Définir d'abord les contraintes éliminatoires (habitat protégé, sol hydromorphe pour un cultivar sensible, accès impossible, besoin d'eau dépassant les ressources, pollinisation irréalisable). Les solutions admissibles peuvent être comparées selon des critères normalisés : production alimentaire, coût d'implantation, eau, travail, habitats et risque. Éviter qu'un score esthétique élevé compense une incompatibilité biologique grave. Documenter les pondérations et tester leur sensibilité.

Exemple : deux variantes reçoivent des scores fictifs de production, biodiversité et facilité d'entretien. A = 0,8 ; 0,5 ; 0,7. B = 0,6 ; 0,9 ; 0,4. Avec pondérations 0,5 ; 0,3 ; 0,2, A obtient 0,69, B 0,65. Avec 0,3 ; 0,5 ; 0,2, A obtient 0,63 et B 0,71. Le changement de classement illustre les préférences du concepteur, et non une découverte scientifique. Conserver les scores élémentaires et la justification. Le tome 6 développe le calcul de compatibilité des guildes.

