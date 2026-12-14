# Base des plantes

Réunit 32 sources dans `database/plantes.sqlite` et en tire des fiches, des associations et des concurrentes.
Python 3.11 ou plus, aucune dépendance. La base (environ 1,1 Go) et les données brutes sont exclues de Git.

## Utiliser

```sh
cd pipelines/base-plantes
python3 plantes.py fiche "ortie dioïque"          # tout ce que la base sait d'une plante
python3 plantes.py associer "tomate"              # bonnes associations, pistes, plantes à éviter
python3 dominer.py "fougère aigle"               # page : ce qui peut dominer une plante (essais, études, pistes non prouvées)
python3 plantes.py concurrentes "Elymus repens"   # plantes et ennemis capables de la freiner
python3 plantes.py paire "tomate" "basilic"       # dossier complet de deux plantes
python3 plantes.py cohabiter "Artemisia absinthium"   # même milieu de vie
python3 plantes.py voisines "Urtica dioica"       # fréquentes dans les mêmes habitats
python3 plantes.py stats
```

Les noms français et scientifiques sont acceptés. Si un nom français désigne plusieurs plantes, l'outil demande lequel.

## Reconstruire

```sh
python3 telecharger.py        # environ 3 Go ; reprend où il s'est arrêté ; clé Permapeople lue dans .env
Rscript telecharger_bien.R ../../data/raw/bien/hauteurs.csv   # demande R et le paquet BIEN ; créer le dossier avant
python3 extraire_globi.py     # une seule fois, quelques minutes
python3 plantes.py construire # environ 2 minutes
python3 test_plantes.py
python3 valider.py            # valeur prédictive des indices
```

`data/manifests/telechargements.tsv` garde l'adresse, la date, la licence et l'empreinte de chaque fichier ; `sources.py` décrit chaque source.

## Données écartées

`database/plantes.ecartees/` garde chaque donnée écartée, en JSON : un fichier par source, avec la raison, le nom proposé à la
relecture quand il existe, et la ligne d'origine (champs vides omis). `_resume.json` compte les données par source et par raison, et
dit ce qui n'est pas recopié. Les fichiers sont refaits à chaque construction ; `GLOBI-extraction.json` l'est par `extraire_globi.py`.

```python
d = json.load(open("database/plantes.ecartees/BIEN.json"))["donnees"]
[x for x in d if x["raison"].startswith("études contradictoires")]
```

## Ce qui classe les associations

1. **Les effets mesurés** au champ ou en serre passent en premier, avec leurs références.
2. **Les pistes calculées** utilisent deux indices seulement, retenus parce qu'ils suivent le rendement (LER) des associations
   mesurées : des hauteurs différentes et peu de ravageurs communs. Le lien est réel mais faible : voir `valider.py`.
   Les pistes se limitent aux plantes cultivées présentes en France, au milieu compatible, non envahissantes ni très toxiques.
3. **Le laboratoire** ne sert qu'à signaler. Environ 99 % des essais d'allélopathie de la base en viennent.
4. **La tradition** (Permapeople) est affichée à part, non vérifiée.

Écartés du classement après essai, mais affichés : la fixation d'azote et les molécules dites allélopathiques.
Le nombre de ces molécules n'a aucun lien avec l'allélopathie mesurée (corrélation nulle sur 1 308 couples).

## Règles

- Un nom n'est rattaché que si un seul taxon convient. Un cas douteux dans World Flora Online est tranché seulement si
  Kew (WCVP) le confirme ; sinon il va dans `nom_non_rattache`.
- BIEN ne sert qu'aux plantes sans hauteur connue. Seuls 16 jeux de données sont retenus, après comparaison avec les hauteurs déjà
  connues ; les semis, les pots, les jeunes arbres et les arbres records sont écartés, comme les valeurs contradictoires.
- Une valeur absente reste absente, et chaque valeur garde sa source.
- L'arachide est nommée par erreur *Apios americana* dans la base des cultures associées : ces 40 lignes sont écartées.

- Relations GloBI : seules celles qui disent qui agit et comment sont importées. « Interagit avec » ou « à côté de » restent dans le
  JSON des données écartées. Visites, vecteurs, mycorhizes et allélopathie signalée sont affichés, jamais utilisés pour classer.

## Limites

- Une absence de donnée n'est jamais une preuve d'innocuité ni d'inefficacité.
- Un LER supérieur à 1 dit que le terrain est mieux utilisé, pas que les deux plantes s'entraident.
- Les plantes très étudiées ont plus de ravageurs et de molécules connus : cela reflète l'effort de recherche.
- Les champignons ne sont pas des plantes de la base ; ils n'y figurent que comme organismes liés.
- TRY n'est pas inclus : il faut en faire la demande depuis un compte personnel.

## Licences

Usage local sans difficulté. Avant toute publication ou vente : FungalRoot interdit l'usage commercial, Permapeople impose
CC BY-SA et réserve son API gratuite aux projets non commerciaux, et plusieurs sources n'ont pas de licence précisée
(voir la table `source`).

## Copie d'essai

`database/plantes.essai.sqlite` est une copie de travail. La base principale n'est jamais ouverte en écriture par ces scripts.

```
python3 essai_effets.py construire        # recrée la copie : effet et niveau de preuve des relations
python3 essai_pladias.py ajouter          # puis Pladias
python3 essai_sources.py ajouter          # puis LEDA, DoPI 2.0 et GRIN Nodulation
python3 essai_sources.py fiche "trèfle blanc"
```

- Ces ajouts sont affichés, jamais calculés : préfixes `PLA_`, `LED_`, `GRI_` et table `visite_fleur`.
- Données écartées, avec la raison : `database/plantes.essai.ecartees/`.
- Les caractères clonaux de Pladias, de LEDA et de GRooT viennent tous de CLO-PLA : une seule preuve, pas trois.
- Pladias : table `communaute_pladias`, plantes typiques, fréquentes ou dominantes de chaque groupement végétal tchèque (codes d'origine). Elle montre qui pousse avec qui, pas qui aide qui. Listes rouges et protection : République tchèque seulement.
- Non repris, car sans donnée nouvelle : les listes de noms Kubát 2002 et Danihelka 2012, et la colonne « nombre de graines par inflorescence » de LEDA.
- GloBI de décembre 2026 : `python3 essai_globi.py ajouter` (à lancer avant LEDA et DoPI). Source `GLOBI-DEC` pour les relations nouvelles ; `observations_decembre` vide pour celles de septembre que décembre ne contient plus. Rien n'est supprimé ni additionné. `python3 essai_globi.py retirer` rend l'état de septembre. Ces relations entrent dans le classement des associations.
- Photos : `python3 essai_photos.py ajouter`. Table `photo` (53 images dans `data/raw/photos/images`, et des liens), table `calendrier_photo` (mois des photos par organe et par zone) et `database/plantes.photos.sqlite` (tous les liens Pl@ntNet). Auteur et licence suivent chaque photo. Pour en rapporter d'autres : `python3 ../../data/raw/photos/telecharger.py 25`, puis `python3 essai_photos.py actualiser`.
- Usages et jardinage : `python3 essai_usages.py ajouter`. Tables `usage_traditionnel` (Duke ; ce que des gens faisaient, pas ce qui marche), vue `danger_duke`, `dose_activite` (doses de molécules, jamais de plante), `rendement_duke` (unité non documentée), `jardinage`, `variete` et `variete_valeur` (Permapeople). Les termes rares restent en anglais.
- Edible Plant Database : `python3 essai_epdb.py ajouter`, à lancer en dernier. Tables `fiche_epdb`, `texte_epdb`, `photo_epdb`. Les photos restent dans `data/raw/epdb/edibleplantdb.zim` ; `essai_epdb.py photos "plante"` copie celles d'une plante. Une description d'acacia y remplace celle de centaines de plantes : retirée quand la famille l'exclut, gardée avec une réserve sinon. Le site écrit « ZZ » devant des plantes surtout médicinales et « ZZZ » devant des plantes presque toutes toxiques : le préfixe est retiré pour les rattacher, et une fiche « ZZZ » ou notée « Poisonous » affiche « Ne pas consommer ». Usage non commercial.
- Fiche illustrée : `python3 fiche_html.py "plante"` écrit `database/apercu/fiche-<nom-latin>.html`. Chiffres tirés de la base, textes français relus dans `fiches/<nom-latin>.json`. La page suit 13 catégories ; `fiche_mots.py` dit où va chaque caractère et donne le terme scientifique suivi de son explication. Les photos d'Edible Plant Database montrent parfois une autre plante : seules celles regardées puis inscrites dans ce fichier sont affichées.
- DoPI : doublons exacts comptés une fois ; niveau de preuve ignoré dans 3 publications où la colonne est corrompue.
- SID (graines) : `python3 essai_sid.py ajouter`. Aucun essai de germination sous 50 % n'y figure : seules les réussites sont publiées. Pas de licence de redistribution confirmée.
- `python3 essai_indices.py` teste si ces caractères prévoient les effets déjà mesurés entre plantes. Les règles de décision sont en tête du fichier, fixées avant les résultats.
- Composition des aliments : `python3 essai_nutrition.py ajouter`. Ciqual 2025, FoodData Central et la liste FPI. Tables `aliment`, `nutriment`, `teneur`, pour 100 g, avec l'état de l'aliment (cru, cuit, séché…). Ne comparer que des aliments du même état. Les glucides ne sont pas comparables entre les deux sources.
- FPI : y figurer ne veut pas dire comestible. La liste contient des plantes mortelles.
- `database/plantes.homonymes-a-relire.csv` : noms portés par plusieurs plantes, où le choix de la base est douteux. « Prunus dulcis » (amandier) est corrigé dans le code. La base principale, construite avant, mélange encore amandier et merisier.
- EPPO et TAXREF v18 : `python3 essai_protection.py ajouter`. Tables `hote_eppo`, `vecteur_eppo`, `lutte_eppo`, `reglement_eppo`, `nom_eppo`, `statut_france`. Dans `hote_eppo`, seul le niveau « espèce » porte sur la plante elle-même. Filtrer aussi `statut` : « non-hôte » y figure.
- Observations d'une commune : `python3 essai_local.py ajouter`. Table `observation_locale`, toutes les observations GBIF avec coordonnées au 2026-12-14 (18 122 dans la commune) : ni inventaire complet, ni mesure d'abondance.
- Sol et climat d'un lieu : `python3 essai_milieu.py ajouter`, puis `lieu` ou `croiser`. Sol : estimation de modèle à 250 m. Climat : normales 1991-2020 calculées sur les relevés Météo-France (table `climat_station`), pluie à la station de la commune, températures à Saignes. WorldClim reste dans `climat_maille`, mais ne doit pas décrire la commune : 792 mm de pluie contre 1 147 mesurés.

## Format des fiches (référence, validé le 13 décembre 2026)

La fiche de l'achillée, `database/apercu/fiche-achillea-millefolium.html`, fait référence. Toute fiche se fait avec `fiche_html.py` et respecte ces règles. On ne les change qu'avec l'accord du propriétaire du projet.

1. Les 13 catégories de `fiche_mots.py`, toutes présentes, dans cet ordre. Une catégorie vide le dit.
2. L'essentiel d'abord, puis le détail complet dans des volets à déplier : mesures, organismes, molécules, activités, textes d'origine.
3. Le terme scientifique d'abord, avec une courte explication si besoin. Noms latins en italique.
4. Le dessin montre la hauteur, la profondeur des racines et l'extension clonale en cm par an, quand la base les donne.
5. Les dangers passent avant les usages alimentaires. Les composés toxiques connus sont cités, même sans teneur.
6. Les associations sont rangées par solidité : essais, pistes calculées, tradition.
7. Seules les photos regardées une par une sont affichées. Les autres restent des liens « non vérifiées ».
8. Rien n'est omis en silence. Ce qui vient d'un document hors de la base est cité en bas de page.
