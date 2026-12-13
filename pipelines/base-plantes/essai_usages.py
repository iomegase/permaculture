#!/usr/bin/env python3
"""Essai sur une COPIE de la base : usages traditionnels, doses et rendements de Duke ; jardinage et variétés de Permapeople. La base principale n'est jamais ouverte en écriture.

  python3 essai_usages.py ajouter        ajoute ou remplace ces données dans database/plantes.essai.sqlite

Aucun calcul d'association ne lit ces tables :
  usage_traditionnel   ce que des gens ont fait d'une plante, où, et qui l'a écrit. Ne prouve ni l'efficacité ni l'innocuité
  danger_duke          mentions de poison, de mort, d'avortement, de cyanure ou de brûlure, tirées de la table précédente. Une plante absente n'est pas sans danger
  dose_activite        dose associée à l'effet d'une MOLÉCULE, souvent en éprouvette. Ce n'est jamais une dose de plante à prendre
  rendement_duke       rendements, unité non documentée par la source (kg/ha probable)
  jardinage            espacement, semis, récolte, en anglais, d'après des fiches collaboratives
  variete              variétés décrites par Permapeople, avec leurs propres valeurs
"""
import csv
import io
import json
import re
import sys
import zipfile
from collections import Counter

import ecarts
import essai_pladias as e
import plantes as p
import sources

DUKE = p.RACINE / "data/raw/duke/Duke-Source-CSV.zip"
PERMA = p.RACINE / "data/raw/permapeople/permapeople-complet.json"
TABLES = """
CREATE TABLE usage_traditionnel(taxon_id TEXT NOT NULL REFERENCES taxon(id), terme TEXT NOT NULL, libelle TEXT, famille TEXT, pays TEXT NOT NULL, reference TEXT NOT NULL, preparation TEXT, nom_source TEXT NOT NULL,
    source_id TEXT NOT NULL REFERENCES source(id), PRIMARY KEY(taxon_id,terme,pays,reference,nom_source)) WITHOUT ROWID;
CREATE INDEX usage_traditionnel_terme ON usage_traditionnel(terme);
CREATE VIEW danger_duke AS SELECT * FROM usage_traditionnel WHERE famille='danger';
CREATE TABLE dose_activite(compose_id TEXT NOT NULL REFERENCES compose(id), activite TEXT NOT NULL, dose TEXT NOT NULL, reference TEXT NOT NULL, source_id TEXT NOT NULL REFERENCES source(id),
    PRIMARY KEY(compose_id,activite,dose,reference)) WITHOUT ROWID;
CREATE TABLE rendement_duke(taxon_id TEXT NOT NULL REFERENCES taxon(id), valeur REAL NOT NULL, partie TEXT, pluie REAL, ph REAL, temperature_min REAL, temperature_max REAL, saison REAL, nom_source TEXT NOT NULL,
    source_id TEXT NOT NULL REFERENCES source(id));
CREATE INDEX rendement_duke_taxon ON rendement_duke(taxon_id);
CREATE TABLE jardinage(taxon_id TEXT NOT NULL REFERENCES taxon(id), conseil TEXT NOT NULL, valeur TEXT NOT NULL, fiche TEXT NOT NULL, source_id TEXT NOT NULL REFERENCES source(id), PRIMARY KEY(taxon_id,conseil,fiche)) WITHOUT ROWID;
CREATE TABLE variete(id INTEGER PRIMARY KEY, taxon_id TEXT NOT NULL REFERENCES taxon(id), nom TEXT NOT NULL, espece_source TEXT NOT NULL, fiche TEXT NOT NULL, source_id TEXT NOT NULL REFERENCES source(id));
CREATE TABLE variete_valeur(variete_id INTEGER NOT NULL REFERENCES variete(id), caractere TEXT NOT NULL, valeur TEXT NOT NULL, PRIMARY KEY(variete_id,caractere));
"""
NOMS_TABLES = ("variete_valeur", "variete", "jardinage", "rendement_duke", "dose_activite", "usage_traditionnel")

# famille: {terme anglais: français}
TERMES = {
    "danger": {"Poison": "poison", "Arrow-poison": "poison de flèche", "Ordeal-Poison": "poison d'épreuve", "Toxic": "toxique", "Fatality": "mort signalée", "Homicide": "employée pour tuer", "Cyanogenetic": "peut libérer du cyanure",
               "Abortifacient": "provoque l'avortement", "Ecbolic": "provoque l'accouchement", "Miscarriage": "fausse couche", "Vesicant": "fait des cloques", "Caustic": "brûle la peau", "Phototoxic": "brûle la peau au soleil",
               "Intoxicant": "enivrante ou toxique", "Intoxication": "intoxication", "Narcotic": "narcotique", "Hallucinogen": "hallucinogène", "Psychedelic": "hallucinogène", "Piscicide": "poison pour poissons",
               "Raticide": "tue les rats", "Canicide": "tue les chiens", "Rubefacient": "irrite la peau", "Delirium": "délire"},
    "fièvre et infections": {"Fever": "fièvre", "Febrifuge": "fait baisser la fièvre", "Malaria": "paludisme", "Ague": "fièvre intermittente", "Antiseptic": "antiseptique", "Bactericide": "tue des bactéries", "Viricide": "agit sur des virus",
                             "Antibiotic": "antibiotique", "Fungicide": "agit sur des champignons", "Infection": "infection", "Tuberculosis": "tuberculose", "Phthisis": "tuberculose", "Leprosy": "lèpre", "Cholera": "choléra", "Smallpox": "variole",
                             "Measles": "rougeole", "Typhoid": "typhoïde", "Yellow Fever": "fièvre jaune", "Tetanus": "tétanos", "Rabies": "rage", "Anthrax": "charbon", "Syphilis": "syphilis", "Gonorrhea": "blennorragie", "Blennorrhagia": "blennorragie",
                             "Venereal": "maladies vénériennes", "Chancre": "chancre", "Yaws": "pian", "Diaphoretic": "fait transpirer", "Sudorific": "fait transpirer", "Refrigerant": "rafraîchit", "Chill": "frissons", "Thirst": "soif"},
    "parasites": {"Vermifuge": "vers intestinaux", "Anthelminthic": "vers intestinaux", "Taenifuge": "ténia", "Tapeworm": "ténia", "Amebiasis": "amibiase", "Parasiticide": "parasites", "Pediculicide": "poux", "Scabies": "gale", "Mange": "gale",
                  "Filariasis": "filariose", "Guineaworms": "ver de Guinée", "Elephantiasis": "éléphantiasis"},
    "digestion": {"Diarrhea": "diarrhée", "Antidiarrheic": "diarrhée", "Dysentery": "dysenterie", "Purgative": "purgative", "Laxative": "laxative", "Aperient": "laxative douce", "Cathartic": "purgative", "Hydragogue": "purgative forte", "Enema": "lavement",
                  "Stomachic": "facilite la digestion", "Digestive": "facilite la digestion", "Carminative": "ballonnements", "Flatulence": "ballonnements", "Emetic": "fait vomir", "Nausea": "nausée", "Dyspepsia": "digestion difficile",
                  "Indigestion": "digestion difficile", "Colic": "coliques", "Stomach": "estomac", "Gastritis": "gastrite", "Gastralgia": "mal d'estomac", "Heartburn": "brûlures d'estomac", "Constipation": "constipation", "Intestine": "intestin",
                  "Bowel": "intestin", "Enteritis": "inflammation de l'intestin", "Enterosis": "intestin", "Abdomen": "ventre", "Apertif": "ouvre l'appétit", "Piles": "hémorroïdes", "Rectum": "rectum", "Anus": "anus", "Prolapse": "descente d'organe",
                  "Liver": "foie", "Jaundice": "jaunisse", "Hepatitis": "hépatite", "Hepatosis": "foie", "Hepatomegaly": "gros foie", "Bilious": "troubles de la bile", "Cholagogue": "écoulement de la bile", "Gall": "bile", "Hernia": "hernie",
                  "Hiccup": "hoquet", "Sprue": "sprue", "Flux": "flux de ventre", "Antacid": "acidité de l'estomac"},
    "respiration": {"Cough": "toux", "Antitussive": "toux", "Expectorant": "aide à cracher", "Asthma": "asthme", "Bronchitis": "bronchite", "Cold": "rhume", "Chest-Cold": "rhume de poitrine", "Flu": "grippe", "Catarrh": "catarrhe", "Pectoral": "poitrine",
                    "Chest": "poitrine", "Lung": "poumon", "Pneumonia": "pneumonie", "Pleurisy": "pleurésie", "Pertussis": "coqueluche", "Throat": "gorge", "Tonsillitis": "angine", "Laryngitis": "laryngite", "Pharyngitis": "pharyngite",
                    "Hoarseness": "voix enrouée", "Gargle": "gargarisme", "Respiratory": "respiration", "Dyspnea": "essoufflement", "Shortwindedness": "essoufflement", "Rhinitis": "rhinite", "Rhinosis": "nez", "Nose": "nez", "Sternutatory": "fait éternuer"},
    "peau et plaies": {"Sore": "plaie", "Wound": "blessure", "Vulnerary": "soigne les blessures", "Cicatrizant": "cicatrisation", "Skin": "peau", "Dermatosis": "maladies de peau", "Dermatitis": "dermatite", "Eczema": "eczéma", "Psoriasis": "psoriasis",
                       "Boil": "furoncle", "Carbuncle": "anthrax (gros furoncle)", "Abscess": "abcès", "Abcess": "abcès", "Wart": "verrue", "Condyloma": "condylome", "Corn": "cor", "Callus": "callosité", "Burn": "brûlure", "Scald": "brûlure", "Itch": "démangeaison",
                       "Eruption": "éruption", "Rash": "éruption", "Erysipelas": "érysipèle", "Ringworm": "teigne", "Herpes": "herpès", "Urticaria": "urticaire", "Pimple": "bouton", "Whitlow": "panaris", "Ulcer": "ulcère", "Bruise": "contusion",
                       "Emollient": "adoucit la peau", "Demulcent": "adoucit les muqueuses", "Poultice": "cataplasme", "Cataplasm": "cataplasme", "Astringent": "astringente", "Suppurative": "fait mûrir les abcès", "Alopecia": "chute des cheveux", "Dandruff": "pellicules",
                       "Freckle": "taches de rousseur", "Leucoderma": "taches blanches", "Gangrene": "gangrène", "Fistula": "fistule", "Wen": "kyste", "Bite": "morsure ou piqûre", "Sting": "piqûre", "Scorpion": "piqûre de scorpion", "Poison-Ivy": "sumac vénéneux", "Detersive": "nettoie les plaies"},
    "douleurs, muscles et os": {"Ache": "douleur", "Pain": "douleur", "Anodyne": "calme la douleur", "Analgesic": "calme la douleur", "Rheumatism": "rhumatismes", "Arthritis": "arthrite", "Gout": "goutte", "Lumbago": "lumbago", "Sciatica": "sciatique", "Neuralgia": "névralgie",
                                "Migraine": "migraine", "Myalgia": "douleurs musculaires", "Sprain": "entorse", "Fracture": "fracture", "Trauma": "choc, coup", "Bones": "os", "Swelling": "enflure", "Inflammation": "inflammation", "Antiphlogistic": "inflammation",
                                "Anesthetic": "anesthésiante", "Earache": "mal d'oreille", "Liniment": "friction", "Counterirritant": "révulsive", "Numbness": "engourdissement", "Leg": "jambes", "Feet": "pieds"},
    "nerfs et sommeil": {"Sedative": "calmante", "Calmative": "calmante", "Tranquilizer": "calmante", "Nervine": "nerfs", "Nerves": "nerfs", "Insomnia": "insomnie", "Hypnotic": "fait dormir", "Soporific": "fait dormir", "Spasm": "spasmes", "Antispasmodic": "spasmes",
                         "Convulsion": "convulsions", "Epilepsy": "épilepsie", "Hysteria": "hystérie (terme ancien)", "Paralysis": "paralysie", "Hemiplegia": "paralysie d'un côté", "Vertigo": "vertige", "Neurasthenia": "fatigue nerveuse", "Insanity": "folie (terme ancien)",
                         "Madness": "folie (terme ancien)", "Depression": "dépression", "Stimulant": "stimulante", "Excitant": "stimulante", "CNS stimulant": "stimulante", "Apoplexy": "attaque cérébrale", "Chorea": "danse de Saint-Guy"},
    "cœur, sang et circulation": {"Heart": "cœur", "Cardiac": "cœur", "Cardiotonic": "tonique du cœur", "Palpitation": "palpitations", "Angina": "angine de poitrine", "Hypertension": "tension élevée", "Circulation": "circulation", "Blood": "sang", "Anemia": "anémie",
                                  "Depurative": "dépurative", "Hemostat": "arrête les saignements", "Hemostatic": "arrête les saignements", "Styptic": "arrête les saignements", "Hemorrhage": "hémorragie", "Epistaxis": "saignement de nez", "Hemoptysis": "crachement de sang",
                                  "Hematemesis": "vomissement de sang", "Hematuria": "sang dans l'urine", "Hematochezia": "sang dans les selles", "Decoagulant": "fluidifie le sang", "Diabetes": "diabète", "Hyperglycemia": "sucre dans le sang", "Scurvy": "scorbut",
                                  "Splenitis": "rate", "Splenomegaly": "grosse rate", "Spleen": "rate"},
    "reins et urine": {"Diuretic": "fait uriner", "Kidney": "reins", "Nephritis": "néphrite", "Renitis": "néphrite", "Bladder": "vessie", "Cystitis": "cystite", "Dysuria": "uriner fait mal", "Strangury": "uriner fait mal", "Oliguria": "urine rare", "Polyuria": "urine abondante",
                       "Enuresis": "énurésie", "Urethritis": "urétrite", "Gravel": "petits calculs", "Stone": "calculs", "Calculus": "calculs", "Lithontriptic": "calculs", "Litholytic": "calculs", "Dropsy": "œdème", "Edema": "œdème", "Anasarca": "œdème général", "Ascites": "eau dans le ventre",
                       "Urogenital": "voies urinaires et génitales"},
    "femmes, naissance et sexualité": {"Emmenagogue": "déclenche les règles", "Dysmenorrhea": "règles douloureuses", "Amenorrhea": "absence de règles", "Menorrhagia": "règles abondantes", "Metrorrhagia": "saignements entre les règles", "Leucorrhea": "pertes blanches",
                                       "Parturition": "accouchement", "Labor": "accouchement", "Puerperium": "suites de couches", "Pregnancy": "grossesse", "Placenta": "placenta", "Uterus": "utérus", "Womb": "utérus", "Uterotonic": "contracte l'utérus", "Vaginitis": "vaginite",
                                       "Lactogogue": "montée de lait", "Lactagogue": "montée de lait", "Mastitis": "mastite", "Breast": "sein", "Contraceptive": "contraception", "Antifertility": "contraception", "Fertility": "fertilité", "Sterility": "stérilité",
                                       "Aphrodisiac": "aphrodisiaque", "Impotency": "impuissance", "Virility": "virilité", "Spermatorrhea": "pertes séminales", "Orchitis": "orchite", "Female": "troubles féminins"},
    "bouche, yeux et oreilles": {"Dentifrice": "dents", "Caries": "caries", "Gingivitis": "gencives", "Gum": "gencives", "Stomatitis": "aphtes, bouche", "Thrush": "muguet", "Mouth": "bouche", "Mouthwash": "bain de bouche", "Halitosis": "mauvaise haleine", "Sialogogue": "fait saliver",
                                 "Masticatory": "à mâcher", "Chewstick": "bâton à mâcher", "Eye": "yeux", "Ophthalmia": "yeux enflammés", "Conjunctivitis": "conjonctivite", "Collyrium": "collyre", "Cataract": "cataracte", "Vision": "vue", "Mydriatic": "dilate la pupille",
                                 "Ear": "oreilles", "Otitis": "otite", "Deafness": "surdité", "Tongue": "langue"},
    "tumeurs": {"Cancer": "cancer", "Tumor": "tumeur", "Carcinoma": "cancer", "Leukemia": "leucémie", "Hepatoma": "cancer du foie", "Excrescence": "excroissance", "Scrofula": "écrouelles", "Adenopathy": "ganglions", "Sclerosis": "durcissement"},
    "forme générale": {"Tonic": "fortifiante", "Restorative": "fortifiante", "Alterative": "réputée rétablir la santé", "Debility": "faiblesse", "Cachexia": "grand amaigrissement", "Marasmus": "dénutrition", "Fatigue": "fatigue", "Energy": "énergie", "Panacea": "réputée tout soigner",
                       "Longevity": "longévité", "Medicine": "médicinale, sans précision", "Antidote": "contrepoison", "Alexiteric": "contrepoison", "Homeopathy": "homéopathie", "Obesity": "obésité", "Beri-Beri": "béribéri", "Alcoholism": "alcoolisme"},
    "autres usages": {"Soap": "savon", "Detergent": "lessive", "Shampoo": "shampoing", "Hair-Oil": "huile pour cheveux", "Hair-Tonic": "cheveux", "Hairblack": "noircit les cheveux", "Hair": "cheveux", "Cosmetic": "cosmétique", "Perfume": "parfum", "Deodorant": "désodorisant", "Depilatory": "épilation",
                      "Tea": "infusion", "Coffee": "remplace le café", "Liqueur": "liqueur", "Cordial": "cordial", "Spice": "épice", "Sweetener": "sucre", "Potherb": "légume à cuire", "Rennet": "fait cailler le lait", "Nutrient": "nourrissante", "Water": "eau",
                      "Insecticide": "insecticide", "Larvicide": "tue des larves", "Repellant": "repousse des animaux", "Fumigant": "fumigation", "Fumitory": "à fumer", "Snuff": "à priser", "Incense": "encens", "Charm": "porte-bonheur", "Evil eye": "mauvais œil",
                      "Witchcraft": "magie", "Divination": "divination", "Philter": "philtre", "Fuel": "combustible", "Rope": "corde", "Rinderpest": "peste bovine", "Aftosa": "fièvre aphteuse"},
}
SENS = {terme: (fr, famille) for famille, termes in TERMES.items() for terme, fr in termes.items()}
ENDROITS = {"Head": "tête", "Stomach": "estomac", "Snake": "serpent", "Tooth": "dent", "Veterinary": "animaux", "Throat": "gorge", "Abdomen": "ventre", "Insect": "insectes", "Breast": "sein", "Ear": "oreille", "Arrow": "flèches", "Bug": "insecte", "Uterus": "utérus", "Back": "dos", "Nose": "nez",
            "Dog": "chien", "Spleen": "rate", "Liver": "foie", "Scorpion": "scorpion", "Lung": "poumon", "Cervix": "col de l'utérus", "Glands": "glandes", "Skin": "peau", "Testicle": "testicule", "Esophagus": "œsophage", "Thyroid": "thyroïde", "Fish": "poissons", "Leg": "jambe", "Bones": "os",
            "Joint": "articulation", "Foot": "pied", "Feet": "pieds", "Spider": "araignée", "Eye": "œil", "Mouth": "bouche", "Prostate": "prostate", "Neck": "cou", "Intestine": "intestin", "Bee": "abeille"}
JARDIN = {"Spacing": "espacement", "Propagation method": "multiplication", "Propagation - Direct sowing": "semis en place", "Propagation - Transplanting": "semis puis repiquage", "Propagation - Cuttings": "bouturage", "When to sow (outdoors)": "quand semer dehors",
          "When to sow (indoors)": "quand semer à l'abri", "When to start indoors (weeks)": "semer à l'abri, semaines", "When to start outdoors (weeks)": "semer dehors, semaines", "When to plant (transplant)": "quand repiquer", "When to plant (division)": "quand diviser",
          "When to plant (cuttings)": "quand bouturer", "Seed planting depth": "profondeur de semis", "Germination temperature": "température de germination", "Germination time": "durée de germination", "Seed viability": "durée de vie des semences",
          "Cold stratification time": "durée de froid pour germer", "Cold stratification temperature": "température de froid pour germer", "Days to harvest": "jours avant récolte", "Days to maturity": "jours avant maturité", "Years to bear": "années avant fruits", "Thining": "éclaircissage",
          "Soil pH": "pH du sol", "Root depth": "profondeur des racines", "Drought resistant": "résiste à la sécheresse", "Nitrogen Usage": "besoin en azote", "Chill hours": "heures de froid", "Flowering": "floraison", "Pollination": "pollinisation", "Pests": "ravageurs", "Diseases": "maladies",
          "Resistance": "résistance", "Habitat": "milieu", "Medicinal": "usage médicinal", "Medicinal parts": "parties médicinales", "Toxicity": "toxicité", "Color": "couleur", "1000 Seed Weight (g)": "poids de mille graines, g"}


def traduire(terme):
    """(français, famille) ou (None, None). Les termes rares restent en anglais : mieux vaut cela qu'une traduction devinée."""
    m = re.fullmatch(r"([^(]+?)\s*(?:\(([^)]*)\))?\??", terme)
    if not m or m[1] not in SENS:
        return None, None
    fr, famille = SENS[m[1]]
    if not m[2]:
        return fr, famille
    if m[1] == "Bite":
        famille = "peau et plaies"
    return f"{fr} ({ENDROITS.get(m[2], m[2])})", famille


def nom_duke(l):
    """Duke colle le nom de la variété à celui de l'espèce : « japonicumvar.eizanense »."""
    return re.sub(r"(?<=[a-z])\s*(var|ssp|subsp|forma)\.\s*(?=[a-z])", lambda m: {"ssp": " subsp. ", "forma": " f. "}.get(m[1], f" {m[1]}. "), " ".join(l["TAXON"].split()))


def lire(fichier):
    with zipfile.ZipFile(DUKE) as z:
        (nom,) = [n for n in z.namelist() if n.split("/")[-1] == fichier]
        with z.open(nom) as f:
            yield from csv.DictReader(io.TextIOWrapper(f, "latin-1", newline=""))


def rattacher(t, source, nom, ligne):
    cherche, info = e.nom_utilisable(nom)
    if not cherche:
        ecarts.ecarter(source, info, {"nom": nom, **ligne})
        return None
    return t(source, cherche, {"nom": nom, **ligne})


def usages(db, t):
    sans = Counter()
    for l in lire("ETHNOBOT.csv"):
        terme, nom = " ".join(l["ACTIVITY"].split()), nom_duke(l)
        taxon = rattacher(t, "DUKE-USAGES", nom, {"usage": terme, "pays": l["COUNTRY"], "reference": l["REFERENCE"]})
        if taxon and terme:
            fr, famille = traduire(terme)
            sans[terme] += fr is None
            db.execute("INSERT OR IGNORE INTO usage_traditionnel VALUES(?,?,?,?,?,?,?,?,'DUKE-USAGES')", (taxon, terme, fr, famille, l["COUNTRY"].strip(), l["REFERENCE"].strip(), l["EFFECTIVE"].strip() or None, nom))
    n, plantes_, traduits = db.execute("SELECT count(*), count(DISTINCT taxon_id), count(libelle) FROM usage_traditionnel").fetchone()
    print(f"Usages traditionnels : {n} pour {plantes_} plantes ; {traduits / n:.0%} traduits ; {db.execute('SELECT count(DISTINCT taxon_id) FROM danger_duke').fetchone()[0]} plantes avec une mention de danger")
    print("  Non traduits les plus fréquents :", sans.most_common(8))


def doses(db):
    connus = {l[0] for l in db.execute("SELECT id FROM compose")}
    noms = {}
    for i, nom in db.execute("SELECT id, nom FROM compose"):
        noms.setdefault(nom.lower(), i)
    n = 0
    for l in lire("AGGREGAC.csv"):
        dose = " ".join(l["DOSAGE"].split())
        if not dose:
            continue
        nom = " ".join(l["CHEM"].split())
        i = noms.get(nom.lower()) or (f"NOM:{nom.upper()}" if f"NOM:{nom.upper()}" in connus else None)
        if i:
            n += db.execute("INSERT OR IGNORE INTO dose_activite VALUES(?,?,?,?,'DUKE-USAGES')", (i, l["ACTIVITY"].strip(), dose, l["REFERENCE"].strip())).rowcount
        else:
            ecarts.ecarter("DUKE-USAGES", "dose d'une molécule absente de la base", {k: l[k] for k in ("CHEM", "ACTIVITY", "DOSAGE", "REFERENCE")})
    print(f"Doses de molécules : {n}")


def rendements(db, t):
    noms = {l["PLCO"]: " ".join(l["PLNA"].split()) for l in lire("CODES.csv")}
    for l in lire("YIELDS.csv"):
        brut = {k: v for k, v in l.items() if v and v != "XXX"}
        nom = noms.get(l["PLCO"].zfill(9))
        valeur = sources.nombre(l["REPTRYLD"])
        if not nom or not valeur:
            ecarts.ecarter("DUKE-USAGES", "rendement sans plante ou sans valeur", brut)
            continue
        propre = re.sub(r" (subsp|var) ", r" \1. ", re.sub(r" [a-z]+ group$", "", nom.lower()))
        propre = propre[:1].upper() + propre[1:]
        if taxon := rattacher(t, "DUKE-USAGES", propre, brut):
            db.execute("INSERT INTO rendement_duke VALUES(?,?,?,?,?,?,?,?,?,'DUKE-USAGES')", (taxon, valeur, l["PARTHARV"] or None, *(sources.nombre(l[k]) for k in ("ANAVPRCP", "PH", "MINTEMP", "MAXTEMP", "GROWSEAS")), nom))
    print("Rendements : {} pour {} plantes".format(*db.execute("SELECT count(*), count(DISTINCT taxon_id) FROM rendement_duke").fetchone()))


def jardin(db, t):
    for fiche in json.loads(PERMA.read_text(encoding="utf-8")):
        nom = fiche["scientific_name"] or ""
        if not (taxon := t("PERMA-JARDIN", nom, {"fiche": fiche["id"], "nom commun": fiche["name"], "nom": nom, "type": fiche["type"]})):
            continue
        valeurs = [(d["key"], " ".join(str(d["value"] or "").split())) for d in fiche["data"]]
        if fiche["type"] == "Plant":
            db.executemany("INSERT OR IGNORE INTO jardinage VALUES(?,?,?,?,'PERMA-JARDIN')", [(taxon, JARDIN[k], {"true": "oui", "false": "non"}.get(v.lower(), v), fiche["link"]) for k, v in valeurs if k in JARDIN and v])
        else:
            i = db.execute("INSERT INTO variete(taxon_id,nom,espece_source,fiche,source_id) VALUES(?,?,?,?,'PERMA-JARDIN')", (taxon, fiche["name"], nom, fiche["link"])).lastrowid
            db.executemany("INSERT OR IGNORE INTO variete_valeur VALUES(?,?,?)", [(i, JARDIN.get(k, k), v) for k, v in valeurs if v])
    print("Jardinage : {} conseils pour {} plantes".format(*db.execute("SELECT count(*), count(DISTINCT taxon_id) FROM jardinage").fetchone()))
    print("Variétés : {} pour {} plantes".format(*db.execute("SELECT count(*), count(DISTINCT taxon_id) FROM variete").fetchone()))


def ajouter():
    db, temporaire, t = e.ouvrir_copie()
    db.execute("DROP VIEW IF EXISTS danger_duke")
    for nom in NOMS_TABLES:
        db.execute(f"DROP TABLE IF EXISTS {nom}")
    e.retirer(db, "DUKE-USAGES", "DUU_")
    e.retirer(db, "PERMA-JARDIN", "PEJ_")
    db.executemany("INSERT INTO source VALUES(?,?,?,?,?,'2026-12-12')", [
        ("DUKE-USAGES", "Dr. Duke's Phytochemical and Ethnobotanical Databases (USDA), usages, doses et rendements", "https://doi.org/10.15482/USDA.ADC/1239279", "CC0", "2015"),
        ("PERMA-JARDIN", "Permapeople.org, conseils de jardinage et variétés", "https://permapeople.org", "CC BY-SA 4.0, citer la source", "2026-12-12")])
    db.executescript(TABLES)
    usages(db, t)
    doses(db)
    rendements(db, t)
    jardin(db, t)
    e.fermer_copie(db, temporaire)


def afficher(db, t):
    dangers = db.execute("SELECT libelle, count(*) n, group_concat(DISTINCT pays) FROM danger_duke WHERE taxon_id=? GROUP BY libelle ORDER BY n DESC", (t,)).fetchall()
    if dangers:
        print("  ATTENTION, mentions de danger : " + ", ".join(f"{l[0]} ({l[1]})" for l in dangers))
    lignes = db.execute("SELECT famille, coalesce(libelle, terme) l, count(*) n FROM usage_traditionnel WHERE taxon_id=? AND famille IS NOT 'danger' GROUP BY 1,2 ORDER BY 1 IS NULL, 1, n DESC, l", (t,)).fetchall()
    for famille in dict.fromkeys(l[0] for l in lignes):
        g = [l for l in lignes if l[0] == famille]
        print(f"  {(famille or 'non traduit').capitalize()} : " + ", ".join(f"{l[1]} ({l[2]})" for l in g[:8]) + ("…" if len(g) > 8 else ""))
    if not lignes and not dangers:
        print("  Aucune donnée.")
    for l in db.execute("SELECT conseil, group_concat(DISTINCT valeur) FROM jardinage WHERE taxon_id=? GROUP BY conseil", (t,)):
        print(f"  Jardinage, {l[0]} : {l[1]}")
    if v := [l[0] for l in db.execute("SELECT DISTINCT nom FROM variete WHERE taxon_id=? ORDER BY nom", (t,))]:
        print(f"  Variétés décrites : {len(v)} ({', '.join(v[:12])}{'…' if len(v) > 12 else ''})")


if __name__ == "__main__":
    ajouter() if sys.argv[1:] == ["ajouter"] else sys.exit(__doc__)
