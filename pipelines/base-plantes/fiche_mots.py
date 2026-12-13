"""Les 13 catégories des fiches : quelle donnée va où, et traduction des mots anglais des sources.

Toute donnée de la base a sa place ici. « test_fiche_html.py » échoue si l'une d'elles est oubliée.
"""
import re

CATEGORIES = ("Identité", "Photos", "Aspect et vie", "Besoins et culture", "Sous terre", "Graines", "Insectes, ravageurs et maladies", "Associations", "Concurrence", "Usages et dangers", "Composition", "Où elle pousse", "Votre commune")
# numéro de catégorie : caractères de la base
RANGEMENT = {
    1: "CULTIVEE",
    3: "FORME_VIE CYCLE PORT STRATE LIGNEUX HAUTEUR LARGEUR VITESSE FEUILLAGE EPINES PHOTOSYNTHESE POLLINISATION PARASITE MASSE_SURFACIQUE_FEUILLE PLA_FORME_VIE PLA_HAUTEUR PLA_FLORAISON PLA_POUSSES PLA_REPRODUCTION LED_AGE_FLEUR LED_FORME_VIE LED_VIE LED_HAUTEUR LED_LIGNEUX "
       "LED_TIGE LED_RAMIFIEE LED_FEUILLES LED_DENSITE_TIGE LED_MASSE_FEUILLE LED_MATIERE_SECHE LED_SURFACE_FEUILLE LED_TAILLE_FEUILLE",
    4: "LUMIERE_CULTURE LUMIERE_ECOCROP EAU_CULTURE SOL_CULTURE TEXTURE_SOL DRAINAGE FERTILITE_SOL PROFONDEUR_SOL PH_CULTURE SALINITE TOLERANCE_SEL RUSTICITE GEL GEL_REPOS TEMPERATURE_CULTURE PLUIE_CULTURE DUREE_CULTURE LONGUEUR_JOUR CLIMAT_CULTURE ALTITUDE_MAX RESISTE CRAINT "
       "ELL-LIGHT ELL-TEMPERATURE ELL-MOISTURE ELL-REACTION ELL-NUTRIENTS ELL-SALINITY EIVE-LIGHT EIVE-TEMPERATURE EIVE-MOISTURE EIVE-REACTION EIVE-NUTRIENTS PLA_LUMIERE PLA_TEMPERATURE PLA_HUMIDITE PLA_REACTION PLA_NUTRIMENTS PLA_SEL",
    5: "AZOTE GRI_NODOSITES MYCORHIZE COLONISATION_MYCORHIZE REPONSE_MYCORHIZE PROFONDEUR_RACINES TYPE_RACINES RESERVES FRACTION_RACINES DIAMETRE_RACINES DENSITE_RACINES LONGUEUR_SPECIFIQUE_RACINES AZOTE_RACINES CN_RACINES PLA_RACINE_PRINCIPALE PLA_BOURGEONS PLA_BOURGEONS_0_10 "
       "PLA_BOURGEONS_0_10_RACINES PLA_BOURGEONS_AVEC_RACINES PLA_BOURGEONS_PROFONDEUR PLA_BOURGEONS_PROFONDEUR_RACINES PLA_BOURGEONS_PROFONDS PLA_BOURGEONS_PROFONDS_RACINES PLA_BOURGEONS_RACINES PLA_BOURGEONS_SURFACE PLA_BOURGEONS_SURFACE_RACINES LED_BOURGEONS_NIVEAU LED_BOURGEONS_SAISON",
    6: "SID_MASSE MASSE_GRAINE LED_MASSE_GRAINE LED_LONGUEUR_GRAINE LED_LARGEUR_GRAINE LED_EPAISSEUR_GRAINE LED_APPENDICES SID_GERMINATION SID_STOCKAGE SID_HUILE SID_PROTEINES SID_DISPERSION DISPERSION LED_DISPERSION PLA_DISPERSION PLA_DIASPORE LED_CHUTE LED_LACHER LED_FLOTTE LED_GRAINES "
       "LED_GRAINES_M2 LED_STOCK LED_LONGEVITE SID_SOL STOCK_GRAINES",
    7: "PLA_POLLINISATEURS",
    9: "REJETS MULTIPLICATION EXTENSION_CLONALE ALERTE FAUCHE PATURAGE TRAVAIL_SOL PERTURBATION_FREQUENCE PERTURBATION_SEVERITE LED_PROPAGATION PLA_DOMINE PLA_EXPANSIVE PLA_EXTENSION PLA_ICP PLA_ICS PLA_INDICE_CLONAL PLA_ORGANE PLA_ORGANES_LIBRES PLA_PERSISTANCE PLA_RAMIFICATION PLA_REJETONS "
       "PLA_PERTURB_FREQUENCE PLA_PERTURB_FREQUENCE_HERBES PLA_PERTURB_SEVERITE PLA_PERTURB_SEVERITE_HERBES PLA_PERTURB_STRUCTURE PLA_PERTURB_STRUCTURE_HERBES PLA_SUCCESSION",
    10: "TOXICITE_HUMAINE PARTIE_TOXIQUE TOXICITE_ANIMALE ALIMENT PARTIES_COMESTIBLES USAGES_ALIMENTAIRES USAGES MEDICINAL FPI_CITEE",
    12: "CLIMAT PLA_MILIEUX PLA_FORET PLA_STATUT PLA_INTRODUCTION PLA_LISTE_ROUGE PLA_LISTE_ROUGE_2012 PLA_PROTECTION PLA_SPECIALISTE PLA_SPECIALISTE_FORET PLA_SPECIALISTE_OUVERT",
}
PLACE = {t: n for n, ts in RANGEMENT.items() for t in ts.split()}
MOTS = {
    # forme et vie
    "perennial": "vivace", "annual": "annuelle", "biennial": "bisannuelle", "short_lived_perennial": "vivace de courte durée", "ephemeral": "éphémère", "tree": "arbre", "trees": "arbres", "tall trees": "grands arbres", "shrub": "arbuste", "shrubs": "arbustes", "subshrub": "sous-arbrisseau",
    "shrub or tree": "arbuste ou arbre", "subshrub or shrub": "sous-arbrisseau ou arbuste", "perennial or subshrub": "vivace ou sous-arbrisseau", "annual or perennial": "annuelle ou vivace", "annual or biennial": "annuelle ou bisannuelle", "biennial or perennial": "bisannuelle ou vivace",
    "epiphyte": "pousse sur d'autres plantes", "climber": "grimpante", "liana": "liane", "bamboo": "bambou", "helophyte": "plante des bords d'eau", "tuberous geophyte": "vivace à tubercule", "bulbous geophyte": "vivace à bulbe", "rhizomatous geophyte": "vivace à rhizome",
    "perennial or rhizomatous geophyte": "vivace, parfois à rhizome", "scrambling subshrub": "sous-arbrisseau qui s'appuie sur ses voisines", "scrambling shrub": "arbuste qui s'appuie sur ses voisines", "climbing shrub": "arbuste grimpant", "climbing perennial": "vivace grimpante", "climbing annual": "annuelle grimpante",
    "herb": "herbe", "herbs": "herbes", "graminoid": "genre graminée", "tussock": "en touffe", "fern": "fougère", "climber_herbaceous": "grimpante herbacée", "climber_woody": "grimpante ligneuse", "mallee": "buisson à plusieurs troncs", "palmoid": "genre palmier", "hummock": "en coussin", "geophyte": "à organe enterré",
    "vines": "lianes", "roots": "racines", "ground cover": "couvre-sol", "woody": "ligneuse", "herbaceous": "herbacée", "fast": "rapide", "slow": "lente", "medium": "moyen", "evergreen": "feuillage persistant", "deciduous": "perd ses feuilles", "semi_deciduous": "perd une partie de ses feuilles",
    "absent": "aucune", "sharp_pointed_defence": "pointes piquantes", "spine": "épines", "thorn": "épines", "prickle": "aiguillons", "c3": "C3, la plus courante", "c4": "C4, adaptée à la chaleur", "cam": "CAM, économise l'eau", "not_parasitic": "non", "parasitic": "oui", "stem_parasitic": "oui, sur les tiges", "root_parasitic": "oui, sur les racines", "hemiparasitic": "en partie",
    "insect": "insectes", "wind": "vent", "abiotic": "sans animal", "bird": "oiseaux", "bee": "abeilles", "vertebrate": "vertébrés", "mammal": "mammifères", "self": "par elle-même", "beetle": "coléoptères", "biotic": "animaux", "fly": "mouches", "butterfly": "papillons", "moth": "papillons de nuit", "wasp": "guêpes", "bat": "chauves-souris", "water": "eau",
    # besoins
    "full sun": "plein soleil", "partial sun/shade": "mi-ombre", "full shade": "ombre", "moist": "frais", "dry": "sec", "wet": "humide", "light (sandy)": "léger, sableux", "heavy (clay)": "lourd, argileux", "glycophyte": "ne supporte pas le sel", "halophyte": "aime le sel", "halophyte_moderate": "supporte un peu le sel", "salt_spray_tolerant": "supporte les embruns", "salinity_tolerance_undefined": "non précisée",
    # sous terre
    "am": "mycorhizes à arbuscules (AM)", "nm": "sans mycorhize (NM)", "ecm": "ectomycorhizes (EcM)", "nm-am": "avec ou sans mycorhizes (NM-AM)", "ecm-am": "deux types de mycorhizes (EcM et AM)", "om": "mycorhizes d'orchidées (OM)", "erm": "mycorhizes de bruyères (ErM)", "tap": "pivot", "fibrous": "fasciculées",
    "rhizome": "rhizome", "stem_tuber": "tubercule de tige", "root_tuber": "tubercule de racine", "tuber": "tubercule", "lignotuber": "souche ligneuse renflée", "lignotuber_absent": "pas de souche renflée", "no_storage_organ": "aucun", "corm": "corme", "bulb": "bulbe", "pseudobulb": "pseudobulbe",
    # graines
    "anemochory": "vent", "zoochory": "animaux", "barochory": "tombe au pied", "endozoochory": "mangée par des animaux", "epizoochory": "accrochée aux animaux", "myrmecochory": "fourmis", "hydrochory": "eau", "ballistic": "projetée", "persistent": "durable", "transient": "passagère", "long_persistent": "très durable", "short_persistent": "quelques années",
    # concurrence
    "resprouts": "repart après une coupe ou un feu", "fire_killed": "tuée par le feu", "partial_resprouting": "repart en partie", "vegetative": "oui", "not_vegetative": "non", "weed potential": "a tendance à se ressemer ou à s'étendre", "invasive": "envahissante", "peut devenir envahissante (can become a weed)": "peut devenir envahissante",
    # usages et dangers
    "toxic": "toxique", "weak toxic": "faiblement toxique", "strong toxic": "très toxique", "very strong toxic": "extrêmement toxique", "toxic (unknown strength)": "toxique, force inconnue", "allergenic": "peut provoquer des allergies", "skin-irritating": "irrite la peau", "phototoxic": "brûle la peau au soleil", "carcinogenic": "cancérogène",
    "liver toxic": "toxique pour le foie", "infested plants only": "toxique seulement si la plante est malade", "nontoxic": "non toxique d'après cette source", "unknown": "inconnu",
    "whole plant": "plante entière", "aerial part": "parties aériennes", "aerial part (or whole plant)": "parties aériennes ou plante entière", "leaf": "feuilles", "leaves": "feuilles", "seed": "graines", "fruit": "fruits", "root": "racines", "flower": "fleurs", "flowers": "fleurs", "bark": "écorce", "latex": "latex", "pollen": "pollen", "stem": "tiges", "shoots": "jeunes pousses",
    "inner bark": "écorce interne", "seedpod": "gousses", "sap": "sève", "nectar": "nectar", "seed (or whole plant)": "graines ou plante entière", "leaf (or whole plant)": "feuilles ou plante entière", "root (or whole plant)": "racines ou plante entière", "fruit (or whole plant)": "fruits ou plante entière",
    "highest concentrations in root": "surtout les racines", "highest concentrations in seed": "surtout les graines", "highest concentrations in fruit": "surtout les fruits", "highest concentrations in bulb": "surtout le bulbe",
    "tea": "infusion", "condiment": "condiment", "oil": "huile", "drink": "boisson", "coffee": "remplace le café", "gum": "gomme", "sweetener": "sucre", "colouring": "colorant", "curdling agent": "fait cailler le lait", "lumber": "bois d'œuvre", "dye": "teinture", "fragrance": "parfum", "nitrogen fixer": "apporte de l'azote", "fire starter": "allume-feu",
    "hedgerow": "haie", "weaving material": "vannerie", "fiber": "fibres", "tannin": "tanins", "pest control": "contre les ravageurs", "erosion control": "contre l'érosion", "essential oil": "huile essentielle", "dynamic accumulator": "réputée enrichir le sol", "animal feed": "fourrage", "wind breaker": "brise-vent", "hair": "cheveux", "crafting": "artisanat", "soap": "savon",
    "cosmetic": "cosmétique", "biomass": "biomasse", "resin": "résine", "pioneer": "plante pionnière", "containers": "récipients", "cover crop": "couvre le sol entre deux cultures", "fencing": "clôtures", "coppice": "taillis", "adhesive": "colle", "mulch": "paillage", "teeth": "dents", "herbicide": "contre les herbes", "soil conditioner": "améliore le sol", "soil reclamation": "restaure les sols",
    "companion": "plante compagne", "compost": "compost", "liquid feed": "engrais liquide", "insectary": "attire les insectes utiles", "green manure": "engrais vert", "ornamental": "ornement", "border": "bordure", "medicinal": "médicinale", "insect repellent": "éloigne les insectes", "paper": "papier", "basketry": "vannerie", "wood": "bois", "fuel": "combustible", "lawn": "pelouse",
    # climat
    "wet tropical": "tropical humide", "temperate": "tempéré", "subtropical": "subtropical", "seasonally dry tropical": "tropical à saison sèche", "desert or dry shrubland": "désert ou steppe sèche", "subalpine or subarctic": "subalpin ou subarctique", "montane tropical": "montagne tropicale",
}
PHRASES_LIBRES = {"MEDICINAL", "PLA_MILIEUX"}   # textes anglais gardés tels quels


def dire(trait, valeur, source):
    """(valeur en français, entièrement traduite ?)"""
    corps, suite = re.fullmatch(r"(.*?)((?: \((?:\d+ observations? sur \d+|sous le nom [^)]*)\))*)", valeur, re.S).groups()
    if source not in ("AUSTRAITS", "PERMAPEOPLE", "GROOT", "FUNGALROOT", "TPPT", "WCVP", "MYCODB") or trait in PHRASES_LIBRES or not re.search("[A-Za-z]", corps):
        return valeur, trait not in PHRASES_LIBRES
    mots = corps.split(" ") if source == "AUSTRAITS" else re.split(r", |; ", corps)
    # valeurs déjà écrites en français par l'import : « oui », « non »
    fr = [MOTS.get(m.lower().strip()) or (m if m in ("oui", "non", "probable", "oui (genre)", "non (genre)") else None) for m in mots]
    return ", ".join(dict.fromkeys(f or m for f, m in zip(fr, mots))) + suite, all(fr)


# --- termes scientifiques ----------------------------------------------------
# L'import avait remplacé ces termes par une explication. La fiche redonne le terme, suivi de l'explication.
SAVANTS = {
    "PLA_FORME_VIE LED_FORME_VIE": {"vivace ou bisannuelle, bourgeons au ras du sol": "hémicryptophyte (bourgeons au ras du sol)", "annuelle, passe l'hiver ou l'été en graine": "thérophyte (annuelle, passe la mauvaise saison en graine)", "bourgeons sous terre": "géophyte (bourgeons sous terre)",
        "arbuste, bourgeons de 0,3 à 2 m": "nanophanérophyte (arbuste, bourgeons de 0,3 à 2 m)", "arbre, bourgeons à plus de 2 m": "macrophanérophyte (bourgeons à plus de 2 m)", "bourgeons à moins de 30 cm du sol": "chaméphyte (bourgeons à moins de 30 cm du sol)", "bourgeons dans l'eau": "hydrophyte (bourgeons dans l'eau)",
        "bourgeons au ras du sol": "hémicryptophyte (bourgeons au ras du sol)", "annuelle": "thérophyte (annuelle)", "bourgeons près du sol": "chaméphyte (bourgeons près du sol)", "arbre ou arbuste": "phanérophyte (arbre ou arbuste)", "aquatique": "hydrophyte (aquatique)"},
    "PLA_REPRODUCTION": {"croisée obligatoire, auto-incompatible": "allogamie stricte, auto-incompatible (fécondation croisée obligatoire)", "surtout croisée": "allogamie facultative (fécondation surtout croisée)", "croisée et autoféconde": "régime mixte (allogamie et autogamie)", "surtout autoféconde": "autogamie facultative (surtout autoféconde)",
        "croisée": "allogamie (fécondation croisée)", "autoféconde": "autogamie (autofécondation)", "graines toujours sans fécondation": "apomixie obligatoire (graines sans fécondation)", "graines parfois sans fécondation": "apomixie facultative", "graines sans fécondation": "apomixie (graines sans fécondation)"},
    "PLA_DISPERSION": {"surtout par elle-même, près du pied": "surtout autochorie (par elle-même, près du pied)", "vent et par elle-même": "anémochorie et autochorie (vent, et par elle-même)", "par elle-même et animaux qui mangent les fruits": "autochorie et endozoochorie (animaux qui mangent les fruits)", "par elle-même et eau": "autochorie et hydrochorie (eau)",
        "vent, spores ou graines très fines": "anémochorie (spores ou graines très fines)", "par elle-même et pelage des animaux": "autochorie et épizoochorie (pelage des animaux)", "vent et eau": "anémochorie et hydrochorie (vent et eau)", "eau": "hydrochorie (eau)"},
    "LED_DISPERSION SID_DISPERSION": {"mangée par des animaux": "endozoochorie (mangée par des animaux)", "sur le pelage des animaux": "épizoochorie (pelage des animaux)", "secouée par le vent": "boléochorie (secouée par le vent)", "réserves oubliées par des animaux": "dyszoochorie (réserves oubliées par des animaux)", "semée ou vendue par l'homme": "éthélochorie (semée ou vendue par l'homme)",
        "transportée sans le vouloir par l'homme": "agochorie (transportée sans le vouloir par l'homme)", "par elle-même": "autochorie (par elle-même)", "mêlée à des semences": "speirochorie (mêlée à des semences)", "projetée": "ballochorie (projetée)", "entraînée au fond de l'eau": "bythisochorie (entraînée au fond de l'eau)", "pluie": "ombrochorie (pluie)", "roulée au sol par le vent": "chaméchorie (roulée au sol par le vent)", "homme": "hémérochorie (homme)", "vent": "anémochorie (vent)", "eau": "hydrochorie (eau)"},
    "PLA_ORGANE LED_PROPAGATION": {"rhizome formé sous terre": "rhizome hypogé (formé sous terre)", "rhizome formé en surface puis enterré": "rhizome épigé (formé en surface puis enterré)", "racines drageonnantes": "bourgeons adventifs sur les racines (drageons)"},
    "SID_STOCKAGE": {"supporte le séchage et le froid": "orthodoxe (supporte le séchage et le froid)", "supporte probablement le séchage et le froid": "probablement orthodoxe (séchage et froid)", "supporte peut-être le séchage et le froid": "peut-être orthodoxe (séchage et froid)", "supporte mal le séchage ou le froid": "intermédiaire (supporte mal le séchage ou le froid)",
        "MEURT EN SÉCHANT : à semer fraîche": "récalcitrante (MEURT EN SÉCHANT : à semer fraîche)", "meurt peut-être en séchant : plutôt à semer fraîche": "peut-être récalcitrante (plutôt à semer fraîche)"},
    "PLA_POUSSES": {"surtout de deux ans ou plus": "surtout di- ou polycycliques (deux ans ou plus)", "surtout d'un an": "surtout monocycliques (un an)"},
    "PLA_RACINE_PRINCIPALE": {"remplacée par d'autres racines": "non persistante, relayée par des racines adventives", "gardée": "persistante (pivot gardé)"},
    "LED_STOCK": {"passagère": "transitoire (passagère)"},
    "PLA_STATUT PLA_INTRODUCTION": {"introduite avant 1500": "archéophyte (introduite avant 1500)", "introduite après 1500": "néophyte (introduite après 1500)"},
    "LED_FEUILLES": {"rosette et tige": "semi-rosette (feuilles en rosette et sur la tige)", "le long de la tige": "caulinaires (le long de la tige)"},
}
SAVANTS = {t: mots for traits, mots in SAVANTS.items() for t in traits.split()}
LIBELLES = {"PLA_FORME_VIE": "Forme biologique de Raunkiaer", "LED_FORME_VIE": "Forme biologique", "PLA_REPRODUCTION": "Système de reproduction", "PLA_DISPERSION": "Dissémination", "DISPERSION": "Dissémination", "SID_DISPERSION": "Dissémination", "LED_DISPERSION": "Dissémination", "PLA_DIASPORE": "Diaspore",
            "SID_MASSE": "Masse d'une semence", "SID_STOCKAGE": "Comportement des semences à la conservation", "STOCK_GRAINES": "Banque de graines du sol", "LED_STOCK": "Banque de graines du sol", "SID_SOL": "Banque de graines du sol", "EPINES": "Défenses physiques", "LED_FEUILLES": "Phyllotaxie et port des feuilles",
            "PLA_LUMIERE": "Indice d'Ellenberg L, lumière", "PLA_TEMPERATURE": "Indice d'Ellenberg T, température", "PLA_HUMIDITE": "Indice d'Ellenberg F, humidité", "PLA_REACTION": "Indice d'Ellenberg R, réaction", "PLA_NUTRIMENTS": "Indice d'Ellenberg N, nutriments", "PLA_SEL": "Indice d'Ellenberg S, salinité",
            "ELL-LIGHT": "Indice d'Ellenberg L, lumière", "ELL-TEMPERATURE": "Indice d'Ellenberg T, température", "ELL-MOISTURE": "Indice d'Ellenberg F, humidité", "ELL-REACTION": "Indice d'Ellenberg R, réaction", "ELL-NUTRIENTS": "Indice d'Ellenberg N, nutriments", "ELL-SALINITY": "Indice d'Ellenberg S, salinité",
            "LED_SURFACE_FEUILLE": "Surface foliaire spécifique (SLA)", "LED_MATIERE_SECHE": "Teneur en matière sèche des feuilles (LDMC)", "LONGUEUR_SPECIFIQUE_RACINES": "Longueur spécifique des racines (SRL)", "LED_LACHER": "Hauteur de libération des diaspores", "LED_CHUTE": "Vitesse terminale de chute", "PLA_EXTENSION": "Extension clonale, distance entre ramets"}
MOTS |= {"anemochory": "anémochorie (vent)", "zoochory": "zoochorie (animaux)", "barochory": "barochorie (tombe au pied)", "endozoochory": "endozoochorie (mangée par des animaux)", "epizoochory": "épizoochorie (accrochée aux animaux)", "myrmecochory": "myrmécochorie (fourmis)", "hydrochory": "hydrochorie (eau)", "ballistic": "ballochorie (projetée)",
         "insect": "entomogamie (insectes)", "wind": "anémogamie (vent)", "bird": "ornithogamie (oiseaux)", "self": "autogamie (par elle-même)", "bat": "chiroptérogamie (chauves-souris)", "water": "eau", "epiphyte": "épiphyte (pousse sur d'autres plantes)", "helophyte": "hélophyte (bords d'eau)", "geophyte": "géophyte (organe enterré)",
         "tuberous geophyte": "géophyte à tubercule", "bulbous geophyte": "géophyte à bulbe", "rhizomatous geophyte": "géophyte à rhizome", "perennial or rhizomatous geophyte": "vivace ou géophyte à rhizome", "evergreen": "sempervirente (feuillage persistant)", "deciduous": "caducifoliée (perd ses feuilles)",
         "glycophyte": "glycophyte (ne supporte pas le sel)", "halophyte": "halophyte (aime le sel)", "hemiparasitic": "hémiparasite", "persistent": "persistante", "transient": "transitoire", "long_persistent": "persistante à long terme", "short_persistent": "persistante à court terme", "phototoxic": "phototoxique (brûle la peau au soleil)",
         "skin-irritating": "irritante pour la peau", "allergenic": "allergisante", "liver toxic": "hépatotoxique", "lithophyte": "lithophyte (pousse sur la roche)", "holoparasite": "holoparasite", "succulent subshrub": "sous-arbrisseau succulent", "succulent shrub": "arbuste succulent", "succulent perennial": "vivace succulente",
         "pseudobulbous epiphyte": "épiphyte à pseudobulbe", "pseudobulbous geophyte": "géophyte à pseudobulbe", "climbing tuberous geophyte": "géophyte à tubercule, grimpante", "hemiparasitic epiphyte": "épiphyte hémiparasite", "hemiparasitic annual": "annuelle hémiparasite", "hemiparasitic perennial": "vivace hémiparasite"}
# usages traditionnels de Duke : terme médical français
MEDICAUX = {"Diuretic": "diurétique", "Emmenagogue": "emménagogue", "Carminative": "carminative", "Febrifuge": "fébrifuge", "Diaphoretic": "diaphorétique", "Sudorific": "sudorifique", "Vermifuge": "vermifuge", "Anthelminthic": "anthelminthique", "Taenifuge": "ténifuge", "Expectorant": "expectorante", "Antitussive": "antitussive", "Vulnerary": "vulnéraire",
            "Cicatrizant": "cicatrisante", "Hemostat": "hémostatique", "Hemostatic": "hémostatique", "Styptic": "styptique", "Anodyne": "anodine", "Analgesic": "antalgique", "Antispasmodic": "antispasmodique", "Sedative": "sédative", "Hypnotic": "hypnotique", "Soporific": "soporifique", "Nervine": "nervine", "Stomachic": "stomachique", "Digestive": "eupeptique",
            "Emetic": "émétique", "Cholagogue": "cholagogue", "Emollient": "émolliente", "Demulcent": "démulcente", "Lithontriptic": "lithontriptique", "Cardiotonic": "cardiotonique", "Lactogogue": "galactogène", "Lactagogue": "galactogène", "Sialogogue": "sialagogue", "Sternutatory": "sternutatoire", "Mydriatic": "mydriatique", "Tonic": "tonique",
            "Alterative": "altérante", "Apertif": "apéritive", "Antiphlogistic": "antiphlogistique", "Counterirritant": "révulsive", "Abortifacient": "abortive", "Ecbolic": "ocytocique", "Vesicant": "vésicante", "Rubefacient": "rubéfiante", "Cyanogenetic": "cyanogénétique", "Piscicide": "ichtyotoxique", "Hydragogue": "hydragogue", "Refrigerant": "réfrigérante", "Uterotonic": "utérotonique"}


def savant(trait, texte):
    """Remplace chaque explication par « terme (explication) », la plus longue d'abord, sans toucher deux fois au même passage."""
    mots = SAVANTS.get(trait)
    if not mots:
        return texte
    return re.sub("|".join(rf"(?<![\w-]){re.escape(m)}(?![\w-])" for m in sorted(mots, key=len, reverse=True)), lambda m: mots[m[0]], texte)


def medical(terme, libelle):
    """« Febrifuge », « fait baisser la fièvre » : « fébrifuge (fait baisser la fièvre) »."""
    s = MEDICAUX.get(terme)
    return libelle or terme if not s else s if not libelle or libelle.startswith(s[:5]) else f"{s} ({libelle})"
