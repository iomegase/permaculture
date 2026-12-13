#!/usr/bin/env python3
"""Essai sur une COPIE de la base : Ciqual 2025, FoodData Central et FPI. La base principale n'est jamais ouverte en écriture.

  python3 essai_nutrition.py ajouter        ajoute ou remplace les trois sources dans database/plantes.essai.sqlite

La fiche s'affiche avec « essai_sources.py fiche ». Trois tables :
  nutriment  un nutriment d'une source. « commun » donne la même clé aux nutriments comparables des deux sources.
             Glucides et énergie « autres méthodes » n'en ont pas : Ciqual et l'USDA ne les calculent pas pareil.
  aliment    un aliment relié à une plante, avec son état : cru, cuit, séché, transformé ou non précisé.
             precision « espece » : le nom de la source est plus fin (groupe, variété) mais absent de WFO.
  teneur     valeur pour 100 g tel que vendu ou consommé. operateur « < » : sous la limite mesurable ; « traces ».
             Une donnée absente n'est pas écrite : elle ne vaut jamais zéro.
"""
import csv
import io
import re
import statistics
import sys
import zipfile
from collections import Counter, defaultdict

import ecarts
import essai_pladias as e
import plantes as p
import sources

BRUT = p.RACINE / "data/raw"
CIQUAL = BRUT / "ciqual/Ciqual-2025.zip"
FDC = BRUT / "fooddata/FoodData_Central_csv_2026-10-29.zip"
FPI = BRUT / "fpi/fpi-plants.csv"

TABLES = """
CREATE TABLE nutriment(id TEXT PRIMARY KEY, nom TEXT NOT NULL, unite TEXT NOT NULL, commun TEXT, source_id TEXT NOT NULL REFERENCES source(id));
CREATE TABLE aliment(id TEXT PRIMARY KEY, taxon_id TEXT NOT NULL REFERENCES taxon(id), nom TEXT NOT NULL, nom_scientifique TEXT NOT NULL,
    precision TEXT NOT NULL CHECK(precision IN ('exact','espece')), etat TEXT NOT NULL CHECK(etat IN ('cru','cuit','séché','transformé','non précisé')),
    categorie TEXT NOT NULL, source_id TEXT NOT NULL REFERENCES source(id));
CREATE INDEX aliment_taxon ON aliment(taxon_id);
CREATE TABLE teneur(aliment_id TEXT NOT NULL REFERENCES aliment(id), nutriment_id TEXT NOT NULL REFERENCES nutriment(id), valeur REAL,
    operateur TEXT NOT NULL CHECK(operateur IN ('=','<','traces')), brut TEXT NOT NULL, obtention TEXT, PRIMARY KEY(aliment_id,nutriment_id)) WITHOUT ROWID;
CREATE INDEX teneur_nutriment ON teneur(nutriment_id);
"""
# clé commune : (code Ciqual, identifiant FoodData, libellé de la fiche)
COMMUNS = {
    "EAU": (400, 1051, "Eau"), "ENERGIE": (328, 1008, "Énergie"), "PROTEINES": (25000, 1003, "Protéines"), "LIPIDES": (40000, 1004, "Lipides"),
    "FIBRES": (34100, 1079, "Fibres"), "SUCRES": (32000, 2000, "Sucres"), "AMIDON": (33110, 1009, "Amidon"),
    "AG_SATURES": (40302, 1258, "Acides gras saturés"), "AG_MONO": (40303, 1292, "Acides gras mono-insaturés"), "AG_POLY": (40304, 1293, "Acides gras poly-insaturés"),
    "CALCIUM": (10200, 1087, "Calcium"), "FER": (10260, 1089, "Fer"), "MAGNESIUM": (10120, 1090, "Magnésium"), "PHOSPHORE": (10150, 1091, "Phosphore"),
    "POTASSIUM": (10190, 1092, "Potassium"), "SODIUM": (10110, 1093, "Sodium"), "ZINC": (10300, 1095, "Zinc"), "CUIVRE": (10290, 1098, "Cuivre"),
    "MANGANESE": (10251, 1101, "Manganèse"), "SELENIUM": (10340, 1103, "Sélénium"), "IODE": (10530, 1100, "Iode"),
    "VITAMINE_A": (51104, 1106, "Vitamine A (équivalents rétinol)"), "BETA_CAROTENE": (51330, 1107, "Bêta-carotène"), "VITAMINE_E": (71010, 1109, "Vitamine E (alpha-tocophérol)"),
    "VITAMINE_K1": (54101, 1185, "Vitamine K1"), "VITAMINE_C": (55100, 1162, "Vitamine C"), "VITAMINE_B1": (56100, 1165, "Vitamine B1"), "VITAMINE_B2": (56200, 1166, "Vitamine B2"),
    "VITAMINE_B3": (56310, 1167, "Vitamine B3"), "VITAMINE_B5": (56400, 1170, "Vitamine B5"), "VITAMINE_B6": (56500, 1175, "Vitamine B6"), "VITAMINE_B9": (56700, 1177, "Vitamine B9 (folates)"),
    "VITAMINE_B12": (56600, 1178, "Vitamine B12"),
}
UNITES = {"G": "g", "MG": "mg", "UG": "µg", "KCAL": "kcal", "kJ": "kJ"}
ANIMAUX = {"Dairy and Egg Products", "Poultry Products", "Sausages and Luncheon Meats", "Pork Products", "Beef Products", "Finfish and Shellfish Products", "Lamb, Veal, and Game Products"}
# Fautes de frappe évidentes dans Ciqual. Le nom d'origine reste dans « nom_scientifique ».
FAUTES = {"Anarcadium": "Anacardium", "Annonna": "Annona", "Curcubita": "Cucurbita", "Memmea": "Mammea", "Nasturium": "Nasturtium",
          "Chichorium": "Cichorium", "marguarita": "margarita", "sachhamatum": "saccharatum", "hypogae ": "hypogaea ", "tetragonioides": "tetragonoides"}
# FoodData : le nom scientifique contredit l'aliment, ou l'aliment est un mélange. Relu à la main, ligne par ligne.
CONTREDITS = {
    ("Viburnum trilobum", "Cranberries, raw"): "canneberge, Vaccinium macrocarpon", ("Viburnum trilobum", "Cranberry juice"): "canneberge, Vaccinium macrocarpon",
    ("Castanea mollissima", "cashew"): "noix de cajou, Anacardium occidentale", ("Ziziphus jujuba", "Jute"): "corète potagère, Corchorus olitorius",
    ("Malus domestica", "Rose-apple"): "pomme-rose, Syzygium jambos", ("Diospyros kaki", "native"): "plaqueminier de Virginie, Diospyros virginiana",
    ("Pinus pinea", "pinyon"): "pignon d'une autre espèce, Pinus edulis", ("Annona cherimola", "Custard-apple"): "cœur-de-bœuf, Annona reticulata",
    ("Petasites hybridus", "Butterbur"): "pétasite du Japon, Petasites japonicus", ("Vaccinium corymbosum", "wild"): "myrtille sauvage, Vaccinium angustifolium",
    ("Elaeis guineensis", "Hearts of palm"): "cœur de palmier, espèce incertaine", ("Murraya koenigii", "curry powder"): "mélange d'épices",
    ("Capsicum annuum var. annuum", "chili powder"): "mélange d'épices", ("Vanilla planifolia", "imitation"): "arôme artificiel", ("Sisymbrium officinale", "sisymbrium sp."): "espèce non précisée",
}
RANG = re.compile(r"\b(subsp|ssp|var|f)\. ?([A-Za-z-]{3,})")
FPI_TRAITS = {"FPI_CITEE": ("Citée par Food Plants International", None, "Simple présence dans une liste de noms. NE VEUT PAS DIRE COMESTIBLE : ni partie, ni préparation, ni danger n'y sont indiqués, et des plantes mortelles y figurent")}
CITEE = "citée, sans préciser la partie, la préparation ni le danger"


def noms_possibles(nom):
    """[(nom à chercher, précision)], du plus précis au moins précis. Vide si le nom ne désigne pas une seule espèce."""
    nom = " ".join(nom.split()) + " "
    for faute, juste in FAUTES.items():
        nom = nom.replace(faute, juste)
    nom = nom.strip()
    m = sources.BINOME.match(nom[:1].upper() + nom[1:])
    if not m or m["e"] in ("spp", "sp") or re.search(r",| and ", nom):
        return []
    espece = f"{m['g']} {'× ' if m['x'] else ''}{m['e']}"
    suite = re.sub(r"\([^)]*\)", " ", m["i"])
    rangs = RANG.findall(suite)
    r = [(f"{espece} {'subsp' if x == 'ssp' else x}. {v.lower()}", "exact") for x, v in reversed(rangs) if x != "f" or v[0].islower() and not re.search(r"L\. f\.|Burm\. f\.", suite)]
    fin = bool(rangs) or bool(re.search(r"convar|Group|group", suite))
    return r + [(espece, "espece" if fin else "exact")]


def rattacher(t, source, nom, ligne):
    """(taxon, précision) ou None. « A ou B » n'est accepté que si A et B sont la même plante."""
    trouves = []
    for morceau in nom.split(" or "):
        for cherche, precision in noms_possibles(morceau):
            if taxon := t(source, cherche):
                trouves.append((taxon, precision))
                break
        else:
            trouves.append(None)
    if None in trouves or len({x[0] for x in trouves}) != 1:
        return ecarts.ecarter(source, "nom scientifique : genre seul, mélange, champignon, algue, animal ou nom absent de WFO", ligne, nom=nom)
    return trouves[0]


def etat(nom, transforme=False):
    """État d'après les mots du nom, français ou anglais. Le plus transformé l'emporte."""
    n = " " + nom.lower() + " "
    if transforme or re.search(r"appertis|conserve|sirop|jus |purée|confit|surgelée?s?, frit|canned|juice|syrup|sauce|\boil\b|flour|\bmeal\b|butter|milk|tofu|sugar|beverage|candied|sweetened|frozen, concentrate|"
                               r"pickle|puffed|enriched|fortified|bran\b|starch|paste|protein|infant|babyfood|snack|chips|bread|pasta|noodle|vitasoy|beer|wine|added vitamin|salt added|\bpuree|cereal|prepared,|shortening|sugars|restaurant|denny's|\bstew,|\bmush\b|gluten|powder|cornmeal|semolina|couscous|extract|tapioca, pearl", n) and "without salt added" not in n \
            and "no salt added" not in n and "unsweetened" not in n:
        return "transformé"
    if re.search(r"\bcuite?s?\b|bouilli|vapeur|rôti|poêl|\bfrite?s?\b|blanchi|cooked|boiled|roasted|toasted|baked|steamed|stewed|grilled|\bfried", n) and not re.search(r"uncooked|à cuire", n):
        return "cuit"
    if re.search(r"séché|\bsec\b|\bsèches?\b|\bsecs\b|déshydrat|lyophil|dried|\bdry\b|dehydrated", n):
        return "séché"
    if re.search(r"canned|juice|\boil\b|unsweetened", n):
        return "transformé"
    return "cru" if re.search(r"\bcrue?s?\b|\braw\b|\bfresh\b|uncooked", n) else "non précisé"


def teneur(brut):
    """(valeur, opérateur) d'une cellule de Ciqual, ou None si la donnée manque."""
    brut = brut.strip()
    if brut in ("", "-"):
        return None
    if brut == "traces":
        return None, "traces"
    v = sources.nombre(brut.removeprefix("<"))
    if v is None or v < 0:
        raise ValueError(f"teneur inconnue : {brut!r}")
    return v, "<" if brut.startswith("<") else "="


def serre(texte):
    return re.sub(r"[\s/]+", "", texte)


def lire_ciqual():
    """(nutriments, aliments) ; aliment : (id, nom, nom scientifique, état, catégorie, [(nutriment, valeur, opérateur, brut, obtention)], ligne)"""
    commun = {str(v[0]): k for k, v in COMMUNS.items()}
    with zipfile.ZipFile(CIQUAL) as z:
        codes, nutriments = {}, []
        for l in csv.DictReader(io.StringIO(z.read("INFOODS.csv").decode("utf-8-sig"))):
            nom, unite = re.fullmatch(r"(.*) \((\S+)/100 g\)", l["const_nom_fr"]).groups()
            codes[serre(l["const_nom_fr"])] = "CIQUAL-" + l["ORIGCPCD"]
            nutriments.append(("CIQUAL-" + l["ORIGCPCD"], nom, unite, commun.get(l["ORIGCPCD"])))
        lignes = list(csv.DictReader(io.StringIO(z.read("Ciqual-2025.csv").decode("utf-8-sig"))))
    colonnes = {c: codes[serre(c)] for c in list(lignes[0])[9:] if not serre(c).startswith("Facteur")}
    aliments = []
    for l in lignes:
        groupe = " > ".join(x for x in (l["alim_grp_nom_fr"], l["alim_ssgrp_nom_fr"], l["alim_ssssgrp_nom_fr"]) if x != "-")
        if not l["alim_nom_sci"].strip() or "viandes" in groupe:
            if re.match("fruits, légumes|produits céréaliers|aides culinaires", groupe) and not l["alim_nom_sci"].strip():
                ecarts.ecarter("CIQUAL", "aliment végétal possible, sans nom scientifique", {"code": l["alim_code"], "nom": l["alim_nom_fr"], "groupe": groupe})
            continue
        valeurs = [(code, *v, l[c].strip(), None) for c, code in colonnes.items() if (v := teneur(l[c]))]
        aliments.append(("CIQUAL-" + l["alim_code"], l["alim_nom_fr"].strip(), l["alim_nom_sci"].strip(), etat(l["alim_nom_fr"]), groupe, valeurs, {"code": l["alim_code"], "nom": l["alim_nom_fr"], "groupe": groupe}))
    return nutriments, aliments


def lire_fdc():
    commun = {str(v[1]): k for k, v in COMMUNS.items()}
    with zipfile.ZipFile(FDC) as z:
        def table(nom):
            chemin = next(n for n in z.namelist() if n.endswith("/" + nom + ".csv"))
            return csv.DictReader(io.TextIOWrapper(z.open(chemin), encoding="utf-8-sig", newline=""))
        categories = {l["id"]: l["description"] for l in table("food_category")}
        obtentions = {l["id"]: l["description"] for l in table("food_nutrient_derivation")}
        definitions = {l["id"]: (l["name"], UNITES.get(l["unit_name"], l["unit_name"])) for l in table("nutrient")}
        sciences = {l["fdc_id"]: l["value"].strip() for l in table("food_attribute") if l["name"] == "Scientific Name"}
        sr = {l["NDB_number"]: l["fdc_id"] for l in table("sr_legacy_food")}
        fondation = {l["fdc_id"]: l["NDB_number"] for l in table("foundation_food")}
        foods = {l["fdc_id"]: l for l in table("food") if l["data_type"] in ("sr_legacy_food", "foundation_food")}
        recents = {}     # une fiche « Foundation » est republiée : seule la plus récente compte
        for i, ndb in fondation.items():
            if i in foods:
                sciences.pop(i, None)
                if sr.get(ndb) in sciences:   # même numéro NDB : même aliment, donc même nom scientifique
                    sciences[i] = sciences[sr[ndb]]
                if ndb not in recents or foods[i]["publication_date"] > foods[recents[ndb]]["publication_date"]:
                    recents[ndb] = i
        retenus = {}
        for i, l in foods.items():
            categorie = categories.get(l["food_category_id"], "sans catégorie")
            ligne = {"fdc_id": i, "nom": l["description"], "categorie": categorie}
            if categorie in ANIMAUX:
                continue
            if i in fondation and recents[fondation[i]] != i:
                ecarts.ecarter("FOODDATA", "version plus ancienne du même aliment", ligne)
            elif sciences.get(i, "NA") == "NA":
                ecarts.ecarter("FOODDATA", "sans nom scientifique", ligne)
            elif raison := next((r for (s, m), r in CONTREDITS.items() if sciences[i] == s and m in l["description"]), None):
                ecarts.ecarter("FOODDATA", "nom scientifique en contradiction avec l'aliment, ou mélange", ligne, nom=sciences[i], relecture=raison)
            else:
                retenus[i] = ("FDC-" + i, l["description"], sciences[i], etat(l["description"]), ("Foundation" if i in fondation else "SR Legacy") + " > " + categorie, [], ligne)
        for l in table("food_nutrient"):
            if l["fdc_id"] in retenus and l["amount"] != "":
                v = float(l["amount"])
                retenus[l["fdc_id"]][5].append(("FDC-" + l["nutrient_id"], v, "=", l["amount"], obtentions.get(l["derivation_id"])))
    utilises = {v[0].removeprefix("FDC-") for a in retenus.values() for v in a[5]}
    return [("FDC-" + i, *definitions[i], commun.get(i)) for i in sorted(utilises, key=int)], list(retenus.values())


def nom_fpi(nom):
    nom = re.sub(r"\bssp?\.(?= )|\bsubsp(?= )", "subsp.", nom)
    nom = re.sub(r"\bfo\.(?= )", "f.", re.sub(r"\bvar(?= )", "var.", nom))
    return e.nom_utilisable(nom)


def ajouter():
    db, temporaire, t = e.ouvrir_copie()
    for table in ("teneur", "aliment", "nutriment"):
        db.execute(f"DROP TABLE IF EXISTS {table}")
    e.retirer(db, "FPI", "FPI_")
    db.execute("DELETE FROM nom_non_rattache WHERE source_id IN ('CIQUAL','FOODDATA')")
    db.execute("DELETE FROM source WHERE id IN ('CIQUAL','FOODDATA')")
    db.executescript(TABLES)
    db.execute("PRAGMA foreign_keys=ON")
    db.executemany("INSERT INTO source VALUES(?,?,?,?,?,'2026-12-13')", (
        ("CIQUAL", "Anses. 2025. Table de composition nutritionnelle des aliments Ciqual", "https://doi.org/10.57745/RDMHWY", "Licence Ouverte Etalab 2.0, d'après des sources secondaires ; citer l'Anses", "2025-11-03"),
        ("FOODDATA", "U.S. Department of Agriculture, Agricultural Research Service. FoodData Central", "https://fdc.nal.usda.gov", "CC0 1.0, guide de l'API ; citer l'USDA", "2026-10-29"),
        ("FPI", "Food Plants International, liste de noms scientifiques", "https://foodplantsinternational.com/plants/scientific-names/", "CC BY 3.0 selon le site", "page du 2017-02-14")))
    for source, lire in (("CIQUAL", lire_ciqual), ("FOODDATA", lire_fdc)):
        nutriments, aliments = lire()
        db.executemany("INSERT INTO nutriment VALUES(?,?,?,?,?)", ((*n, source) for n in nutriments))
        etats, plantes, n = Counter(), set(), 0
        for identifiant, nom, scientifique, forme, categorie, valeurs, ligne in aliments:
            if not (r := rattacher(t, source, scientifique, ligne)):
                continue
            db.execute("INSERT INTO aliment VALUES(?,?,?,?,?,?,?,?)", (identifiant, r[0], nom, scientifique, r[1], forme, categorie, source))
            db.executemany("INSERT INTO teneur VALUES(?,?,?,?,?,?)", ((identifiant, *v) for v in valeurs))
            etats[forme] += 1
            plantes.add(r[0])
            n += len(valeurs)
        print(f"{source} : {sum(etats.values())} aliments, {len(plantes)} plantes, {n} teneurs ; {dict(etats)}")
    unites = defaultdict(set)
    for cle, unite in db.execute("SELECT commun, unite FROM nutriment WHERE commun IS NOT NULL"):
        unites[cle].add(unite)
    if faux := {k: v for k, v in unites.items() if len(v) > 1}:
        sys.exit(f"Unités différentes pour un même nutriment : {faux}")
    noms = [l["scientific_name"] for l in csv.DictReader(FPI.open(encoding="utf-8-sig"))]
    e.ecrire(db, t, "FPI", {"FPI_CITEE": {n: (CITEE, None, None) for n in noms}}, FPI_TRAITS, nom_fpi)
    e.fermer_copie(db, temporaire)


def afficher(db, taxon):
    """Aliments crus d'abord ; sinon séchés, non précisés, cuits, puis transformés. Médiane et étendue des aliments du même état."""
    nom = db.execute("SELECT name FROM taxon_info WHERE taxon_id=?", (taxon,)).fetchone()[0]
    famille = [l[0] for l in db.execute("SELECT taxon_id FROM taxon_info WHERE taxon_id=? OR status='accepted' AND (name LIKE ? OR name LIKE ?)", (taxon, nom + " subsp. %", nom + " var. %"))]
    trous = ",".join("?" * len(famille))
    etats = defaultdict(list)
    for l in db.execute(f"SELECT id, nom, etat, source_id, taxon_id FROM aliment WHERE taxon_id IN ({trous}) ORDER BY source_id, nom", famille):
        etats[l["etat"]].append(l)
    if not etats:
        print("  Aucune donnée.")
        return
    print("  Aliments : " + ", ".join(f"{len(v)} {k}" for k, v in etats.items()))
    forme = next(x for x in ("cru", "séché", "non précisé", "cuit", "transformé") if x in etats)
    choisis = etats[forme]
    print(f"  Teneurs pour 100 g, état « {forme} » :")
    for a in choisis[:8]:
        print(f"    - {a['nom']} [{a['source_id']}]")
    if len(choisis) > 8:
        print(f"    - et {len(choisis) - 8} autres")
    trous = ",".join("?" * len(choisis))
    valeurs, limites, unite = defaultdict(list), Counter(), {}
    for l in db.execute(f"SELECT n.commun, n.unite, t.valeur, t.operateur FROM teneur t JOIN nutriment n ON n.id=t.nutriment_id WHERE n.commun IS NOT NULL AND t.aliment_id IN ({trous})", [a["id"] for a in choisis]):
        unite[l["commun"]] = l["unite"]
        if l["operateur"] == "=":
            valeurs[l["commun"]].append(l["valeur"])
        else:
            limites[l["commun"]] += 1
    for cle, (_, _, libelle) in COMMUNS.items():
        v, note = valeurs[cle], f" ; {limites[cle]} sous la limite mesurable ou en traces" if limites[cle] else ""
        if v:
            etendue = f" (de {min(v):g} à {max(v):g}, {len(v)} aliments)" if len(v) > 1 else ""
            print(f"  {libelle} : {statistics.median(v):.4g} {unite[cle]}{etendue}{note}")
        elif note:
            print(f"  {libelle} : non mesurable ou traces")


def afficher_fpi(db, taxon):
    e.afficher(db, taxon, "FPI", FPI_TRAITS)
    alertes = db.execute("SELECT d.label, m.raw_value, m.source_id FROM measurement m JOIN trait_definition d ON d.id=m.trait_id WHERE m.taxon_id=? AND (m.trait_id IN ('TOXICITE_HUMAINE','PARTIE_TOXIQUE') "
                         "OR m.trait_id='ALERTE' AND (m.raw_value LIKE '%toxi%' OR m.raw_value LIKE '%poison%'))", (taxon,)).fetchall()
    for a in alertes:
        print(f"  ATTENTION, {a['label'].lower()} : {a['raw_value']} [{a['source_id']}]")


if __name__ == "__main__":
    ajouter() if sys.argv[1:] == ["ajouter"] else sys.exit(__doc__)
