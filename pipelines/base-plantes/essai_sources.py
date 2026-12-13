#!/usr/bin/env python3
"""Essai sur une COPIE de la base : LEDA, DoPI 2.0 et GRIN Nodulation. La base principale n'est jamais ouverte en écriture.

  python3 essai_sources.py ajouter           ajoute ou remplace ces trois sources dans database/plantes.essai.sqlite
  python3 essai_sources.py fiche "trèfle"    fiche de la copie, avec Pladias, LEDA, DoPI et GRIN

À relancer après « essai_effets.py construire », qui recrée la copie. Rien de ceci n'entre dans le calcul des associations :
les caractères portent les préfixes LED_ et GRI_, et les visites de DoPI ont leur propre table, visite_fleur.
"""
import csv
import re
import statistics
import sys
from collections import Counter, defaultdict

import ecarts
import essai_pladias as e
import plantes as p
import sources

BRUT = p.RACINE / "data/raw"

# --- LEDA, flore du nord-ouest de l'Europe ----------------------------------

LEDA = {
    "LED_VIE": ("Durée de vie", None, "Nombre de relevés entre parenthèses"),
    "LED_AGE_FLEUR": ("Âge à la première floraison", None, "Nombre de relevés entre parenthèses"),
    "LED_FORME_VIE": ("Type de plante", None, "Formes de vie, lianes et plantes parasites. Nombre de relevés entre parenthèses"),
    "LED_LIGNEUX": ("Bois", None, "Ligneuse, en partie ligneuse ou herbacée"),
    "LED_TIGE": ("Port des tiges", None, "Nombre de relevés entre parenthèses"),
    "LED_FEUILLES": ("Place des feuilles", None, "Nombre de relevés entre parenthèses"),
    "LED_HAUTEUR": ("Hauteur du feuillage", "m", "Médiane des relevés, puis étendue. Non utilisée pour classer les associations"),
    "LED_SURFACE_FEUILLE": ("Surface foliaire spécifique", "mm2/mg", "Élevée : feuilles fines, croissance souvent rapide. Médiane des relevés"),
    "LED_MATIERE_SECHE": ("Matière sèche des feuilles", "mg/g", "Élevée : feuilles coriaces, croissance souvent lente. Médiane des relevés"),
    "LED_PROPAGATION": ("Organes de propagation", None, "Organe principal de chaque relevé. Vient entièrement de CLO-PLA, comme dans Pladias et GRooT : pas une preuve indépendante"),
    "LED_GRAINES": ("Graines par plante ou par touffe", None, "Seulement les comptages par plante. Médiane, puis étendue : elle varie énormément selon le milieu"),
    "LED_MASSE_GRAINE": ("Masse d'une graine", "mg", "Graine ou fruit à une graine. Médiane, puis étendue"),
    "LED_STOCK": ("Survie des graines dans le sol", None, "Essais par catégorie : passagère, moins d'un an ; moyenne, 1 à 5 ans ; longue, plus de 5 ans"),
    "LED_DISPERSION": ("Dispersion des graines", None, "Modes signalés, du plus au moins fréquent. « Eau » vient souvent de tests de flottaison en laboratoire"),
    "LED_GRAINES_M2": ("Graines produites par m2", None, "Médiane, puis étendue : elle varie énormément selon la densité des plantes"),
    "LED_CHUTE": ("Vitesse de chute des graines", "m/s", "Lente : le vent les porte plus loin. Mesures sur le fruit ou la graine, avec ou sans ses ailes ou aigrettes"),
    "LED_LACHER": ("Hauteur de lâcher des graines", "m", "Médiane des relevés, puis étendue"),
    "LED_FLOTTE": ("Graines qui flottent encore après une semaine", "%", "Essais de flottaison. Médiane, puis étendue"),
    "LED_APPENDICES": ("Forme extérieure des graines ou des fruits", None, "Crochets, ailes, aigrettes, pulpe. Nombre de relevés entre parenthèses"),
    "LED_LONGUEUR_GRAINE": ("Longueur de la graine", "mm", "Graine seule. Médiane des relevés"),
    "LED_LARGEUR_GRAINE": ("Largeur de la graine", "mm", "Graine seule. Médiane des relevés"),
    "LED_EPAISSEUR_GRAINE": ("Épaisseur de la graine", "mm", "Graine seule. Médiane des relevés"),
    "LED_LONGEVITE": ("Plus longue survie des graines observée dans le sol", "ans", "Seuls les essais qui donnent une durée. Les longues durées viennent parfois de sols anciens datés indirectement"),
    "LED_MASSE_FEUILLE": ("Masse sèche d'une feuille", "mg", "Médiane des relevés, avec ou sans pétiole"),
    "LED_TAILLE_FEUILLE": ("Surface d'une feuille", "mm2", "Médiane des relevés, avec ou sans pétiole"),
    "LED_RAMIFIEE": ("Tiges ramifiées", None, "Nombre de relevés entre parenthèses"),
    "LED_DENSITE_TIGE": ("Densité du bois ou de la tige", "g/cm3", "Médiane des relevés. Les valeurs données en kg/m3 sont converties"),
    "LED_BOURGEONS_SAISON": ("Présence des bourgeons dans l'année", None, "Toute l'année, une saison, ou seulement après une blessure. Vient de CLO-PLA : pas une preuve indépendante"),
    "LED_BOURGEONS_NIVEAU": ("Bourgeons par niveau", None, "Par pousse, du dessus au dessous du sol. Vient de CLO-PLA : pas une preuve indépendante"),
}
MOTS = {
    "perennials": "vivace", "summer annuals": "annuelle d'été", "winter annuals": "annuelle d'hiver", "annuals": "annuelle",
    "strict monocarpic bi-annuals and poly-annuals": "fleurit une seule fois, après 2 ans ou plus",
    "poly-annuals 5-50 years (medium-lived perennials)": "vivace, 5 à 50 ans", "poly-annuals < 5 years (short-lived perennials)": "vivace, moins de 5 ans",
    "poly-annuals > 50 years (long-lived perennials)": "vivace, plus de 50 ans",
    "Within 1 year": "dans l'année", "Between 1 and 5 years": "entre 1 et 5 ans", "Over 5 years": "après 5 ans",
    "Hemicryptophyte": "bourgeons au ras du sol", "Therophyte": "annuelle", "Geophyte": "bourgeons sous terre", "Chamaephyte": "bourgeons près du sol",
    "Phanerophyte": "arbre ou arbuste", "Hydrophyte": "aquatique", "Liana": "liane ou grimpante",
    "Vascular semi-parasite": "PARASITE PARTIELLE D'AUTRES PLANTES", "Vascular parasite": "PARASITE D'AUTRES PLANTES",
    "non-woody": "herbacée", "woody": "ligneuse", "semi-woody": "en partie ligneuse",
    "Stem erect": "dressées", "Stem ascending to prostrate": "couchées puis redressées", "Lianas and climbers": "grimpantes", "Stem prostrate": "couchées au sol",
    "Submerged, attached to the substrate": "submergées", "Floating leaves, attached to the substrate": "à feuilles flottantes",
    "Emergent, attached to the substrate": "sortant de l'eau", "Free-floating plants": "flottantes",
    "leaves distributed regularly along the stem": "le long de la tige", "semi-rosette": "rosette et tige",
    "rosette / tufted plant above ground, above ground in water or on water surface": "rosette ou touffe",
    "shoot scarcely foliated": "tige presque nue", "Tufts and crowns, leaves concentrated as a rosette at the top of taller shoot or vegetative stem": "bouquet au sommet", "Other": "autre",
    "epigeogeneous stems": "rhizome formé en surface puis enterré", "hypogeogeneous stems": "rhizome formé sous terre", "root-splitters": "racine qui se divise",
    "adventitious buds on roots": "racines drageonnantes", "rooting horizontal stems at or above soil surface": "stolons ou tiges qui s'enracinent", "bulbs": "bulbes",
    "stem tubers": "tubercules de tige", "root tubers below ground": "tubercules de racine", "turions": "turions (bourgeons d'hivernage aquatiques)",
    "plant fragments of stem origin": "fragments de tige", "plantlets (pseudovivipary)": "plantules dans l'épi", "tuber-splitters": "tubercule qui se divise",
    "budding plants": "bourgeonnement", "CGO of root origin: root tubers at or above soil surface": "tubercules de racine en surface",
    "spacers above and renewal buds below soil surface: offspring tubers at distal end of above-ground stems": "tubercules au bout de tiges aériennes",
    "CGO of leaf-origin: buds on leaves (gemmipary)": "bourgeons sur les feuilles", "bulbils and tubers of stem origin at or above soil surface": "bulbilles",
    "transient": "passagère", "short-term persistent": "moyenne", "long-term persistent": "longue", "present": "présente, durée inconnue",
    "epizoochor": "sur le pelage des animaux", "nautochor": "eau", "endozoochor": "mangée par des animaux", "ethelochor": "semée ou vendue par l'homme", "meteorochor": "vent",
    "dysochor": "réserves oubliées par des animaux", "boleochor": "secouée par le vent", "agochor": "transportée sans le vouloir par l'homme", "autochor": "par elle-même",
    "speirochor": "mêlée à des semences", "ballochor": "projetée", "ombrochor": "pluie", "other": "autre", "hemerochor": "homme", "chamaechor": "roulée au sol par le vent",
    "yes": "oui", "no": "non", "perennial": "toute l'année", "seasonal": "une saison", "potential": "après une blessure",
    "No appendages": "sans appendice", "No appendages, coarse surface": "sans appendice, surface rugueuse", "No appendages, smooth surface": "sans appendice, surface lisse",
    "Open structures": "enveloppe ouverte", "Closed structures": "enveloppe fermée", "Balloon structures": "enveloppe gonflée", "Pulp": "pulpe", "Aril": "arille",
    "Elaiosome": "corps gras recherché par les fourmis", "Nutrient containing structures": "partie nourrissante", "Other specialisation": "autre",
    "Elongated appendages": "appendices allongés", "One long elongated appendage": "un long appendice", "One short elongated appendage": "un court appendice",
    "Two or more long elongated appendages": "plusieurs longs appendices", "Two or more short elongated appendages": "plusieurs courts appendices",
    "Flat appendages": "ailes", "Flat appendages (large)": "grandes ailes", "Flat appendages (small)": "petites ailes",
    "blastochor": "déposée par une tige rampante", "zoochor": "animaux", "bythisochor": "entraînée au fond de l'eau", "herpochor": "rampe seule au sol",
}
IMPOSSIBLES = []  # (raison, ligne) : écartées une fois la copie ouverte
GROUPE_LEDA = re.compile(r" (ag|agg|gr)\.?( [A-Z][\w. &]*)?$| s\.lat\.$")


def nom_leda(nom):
    """LEDA écrit « s. » pour sous-espèce, « v. » pour variété, « ag. » ou « gr. » pour un groupe d'espèces."""
    court, groupe = GROUPE_LEDA.subn("", nom)
    court = re.sub(r" s\. (?=[a-zë-]+$)", " subsp. ", court)
    court = re.sub(r" v\. (?=[a-zë-]+$)", " var. ", court)
    if court.startswith("delete "):
        return None, "ligne marquée « à supprimer » par LEDA"
    cherche, info = e.nom_utilisable(court)
    return (cherche, bool(groupe) or info) if cherche else (None, info)


def lire_leda(fichier, *colonnes):
    """Lignes d'un fichier LEDA. L'en-tête suit un préambule de longueur variable ; une colonne manquante arrête tout."""
    lignes = (BRUT / "leda" / fichier).read_text(encoding="cp1252").splitlines()
    debut = next(i for i, l in enumerate(lignes) if "SBS name" in l and "SELECT" not in l and l.count(";") > 2)
    tete = [c.strip() for c in lignes[debut].split(";")]
    if manque := {"SBS name", *colonnes} - set(tete):
        raise ValueError(f"{fichier} : colonnes absentes {manque}")
    for l in csv.reader(lignes[debut + 1:], delimiter=";", quoting=csv.QUOTE_NONE):
        r = dict(zip(tete, (c.strip() for c in l)))
        if r.get("SBS name"):
            yield r


def categories(fichier, colonne, compter=True):
    v = defaultdict(Counter)
    for l in lire_leda(fichier, colonne):
        if l.get(colonne):
            v[l["SBS name"]][MOTS[l[colonne]]] += 1
    return {n: (", ".join(f"{m} ({k})" if compter else m for m, k in c.most_common()), None, None) for n, c in v.items()}


def nombre_lisible(x):
    return f"{x:.0f}" if abs(x) >= 10000 else f"{x:.5g}"


def resumer(valeurs, unite, bornes=()):
    m = statistics.median(valeurs)
    tout = [*valeurs, *bornes]
    bas, haut = min(tout), max(tout)
    u = f" {unite}" if unite else ""
    etendue = f" (de {nombre_lisible(bas)} à {nombre_lisible(haut)})" if bas != haut else ""
    return f"{nombre_lisible(m)}{u}{etendue}, {len(valeurs)} relevé{'s' if len(valeurs) > 1 else ''}", bas, haut


def mesures(fichier, unite, moyenne, simple, mini, maxi, garder=lambda l: True):
    """Une valeur par relevé : la moyenne, sinon la valeur simple, sinon le milieu des bornes."""
    valeurs, bornes = defaultdict(list), defaultdict(list)
    for l in lire_leda(fichier, moyenne, simple, mini, maxi):
        if not garder(l):
            continue
        v = {c: sources.nombre(l.get(c)) for c in (moyenne, simple, mini, maxi)}
        b = [x for x in (v[mini], v[maxi]) if x is not None and x > 0]
        centre = v[moyenne] or v[simple] or (sum(b) / 2 if len(b) == 2 else b[0] if b else None)
        if centre and centre > 0:
            valeurs[l["SBS name"]].append(centre)
            bornes[l["SBS name"]] += b
    return {n: resumer(v, unite, bornes[n]) for n, v in valeurs.items()}


def stock():
    v = defaultdict(Counter)
    for l in lire_leda("seed_bank.txt", "seed bank type"):
        v[l["SBS name"]][MOTS[l["seed bank type"]]] += 1
    r = {}
    for n, c in v.items():
        juges = sum(c[k] for k in ("passagère", "moyenne", "longue"))
        detail = ", ".join(f"{k} {c[k]}" for k in ("passagère", "moyenne", "longue", "présente, durée inconnue") if c[k])
        part = (c["moyenne"] + c["longue"]) / juges if juges else None
        r[n] = (f"plus d'un an dans {part * 100:.0f} % de {juges} essais ({detail})" if juges else detail, part, part)
    return r


def appendices():
    v = defaultdict(Counter)
    for l in lire_leda("morphology_dispersal_unit.txt", "seed structure", "seed structure hooked"):
        if l["seed structure"]:
            v[l["SBS name"]][MOTS[l["seed structure"]] + " avec crochets" * (l["seed structure hooked"] == "hooked")] += 1
    return {n: (", ".join(f"{m} ({k})" for m, k in c.most_common()), None, None) for n, c in v.items()}


def lacher(herbacees):
    """Une herbacée ne lâche pas ses graines à 160 m : LEDA a pris des cm pour des m. On ne corrige pas, on écarte."""
    colonnes = ("mean RH [m]", "single value [m]", "minimum RH [m]", "maximum RH [m]")

    def possible(l):
        if l["SBS name"] not in herbacees or max((sources.nombre(l[c]) or 0 for c in colonnes)) <= 10:
            return True
        IMPOSSIBLES.append(("hauteur impossible pour une plante herbacée", l))
        return False
    return mesures("releasing_height.txt", "m", *colonnes, possible)


def flottaison():
    """Chaque couple essai-plante est répété pour chaque mode de dispersion : on ne compte qu'une fois la même valeur du même auteur."""
    v = defaultdict(set)
    for l in lire_leda("buoyancy_2016.txt", "single value [%]", "fixed time step"):
        x = sources.nombre(l["single value [%]"])
        if x is not None and x > 100:
            IMPOSSIBLES.append(("pourcentage supérieur à 100", l))
        elif l["fixed time step"] == "T6 - 1 week" and x is not None and l["diaspore type"] != "vegetative dispersule":
            v[l["SBS name"]].add((x, l["diaspore type"], l["sample size"], l["reference"], l.get("original reference")))
    return {n: resumer([x[0] for x in s], "%") for n, s in v.items()}


def longevite():
    v = defaultdict(list)
    for l in lire_leda("seed_longevity.txt", "max longevity"):
        if l["max longevity"]:
            v[l["SBS name"]].append(float(l["max longevity"]))
    return {n: (f"{max(x):g} ans ou plus, {len(x)} essai{'s' if len(x) > 1 else ''} daté{'s' if len(x) > 1 else ''}" if max(x) else "moins d'un an", max(x), max(x)) for n, x in v.items()}


def densite():
    """Le bois va de 0,1 à 1,4 g/cm3. Au-dessus de 10, la valeur est en kg/m3, sous un en-tête qui annonce des g/cm3."""
    v = defaultdict(list)
    for l in lire_leda("ssd.txt", "mean SSD [g/cm^3]", "median SSD [g/cm^3]", "minimum SSD [g/cm^3]", "maximum SSD [g/cm^3]"):
        x = {c: sources.nombre(l.get(f"{c} SSD [g/cm^3]")) for c in ("mean", "median", "minimum", "maximum")}
        bornes = [x[c] for c in ("minimum", "maximum") if x[c]]
        if centre := x["mean"] or x["median"] or (sum(bornes) / len(bornes) if bornes else None):
            v[l["SBS name"]].append(centre / 1000 if centre > 10 else centre)
    return {n: resumer(x, "g/cm3") for n, x in v.items()}


def bourgeons(fichier, niveaux, dire):
    v = defaultdict(lambda: defaultdict(Counter))
    for l in lire_leda(fichier, *niveaux):
        for colonne, libelle in niveaux.items():
            if l.get(colonne):
                v[l["SBS name"]][libelle][dire(l[colonne])] += 1
    return {n: (" ; ".join(f"{k} : {' ou '.join(m for m, _ in c.most_common())}" for k, c in x.items()), None, None) for n, x in v.items()}


def leda():
    IMPOSSIBLES.clear()
    germe = lambda l: l["diaspore type"] == "germinule"
    graine = ("germinule", "one-seeded generative dispersule")
    return {
        "LED_VIE": categories("plant_life_span.txt", "plant lifespan"),
        "LED_AGE_FLEUR": categories("age_of_first_flowering.txt", "age of first flowering"),
        "LED_FORME_VIE": categories("plant_growth_form.txt", "plant growth form"),
        "LED_LIGNEUX": categories("ssd.txt", "woodiness", False),
        "LED_TIGE": categories("shoot_growth_form.txt", "shoot growth form"),
        "LED_FEUILLES": categories("leaf_distribution.txt", "leaf distribution"),
        "LED_HAUTEUR": mesures("canopy_height.txt", "m", "mean CH [m]", "single value [m]", "minimum CH [m]", "maximum CH [m]"),
        "LED_SURFACE_FEUILLE": mesures("SLA_und_geo_neu2.txt", "mm2/mg", "mean SLA [mm^2/mg]", "single value [mm^2/mg]", "minimum SLA [mm^2/mg]", "maximum SLA [mm^2/mg]"),
        "LED_MATIERE_SECHE": mesures("LDMC_und_Geo.txt", "mg/g", "mean LMDC [mg/g]", "single value [mg/g]", "minimum LDMC [mg/g]", "maximum LDMC [mg/g]"),
        "LED_PROPAGATION": categories("CGO.txt", "clonal growth organ 1"),
        "LED_GRAINES": mesures("seed_number.txt", None, "average SNP", "single value", "minimum SNP", "maximum SNP",
                               lambda l: l["reproduction unit measured"] == "per ramet/tussock or individual plant"),
        "LED_MASSE_GRAINE": mesures("seed_mass.txt", "mg", "mean SM [mg]", "single value [mg]", "minimum SM [mg]", "maximum SM [mg]", lambda l: l["diaspore type"] in graine),
        "LED_STOCK": stock(),
        "LED_DISPERSION": categories("dispersal_type.txt", "dispersal type", False),
        "LED_GRAINES_M2": mesures("SNP.txt", None, "single value", "single value", "minimum SNP", "maximum SNP", lambda l: l["reproduction unit measured"] == "per square meter"),
        "LED_CHUTE": mesures("TV_2016.txt", "m/s", "mean TV [m/s]", "single value [m/s]", "minimum TV [m/s]", "maximum TV [m/s]", lambda l: l["diaspore type"] != "vegetative dispersule"),
        "LED_LACHER": lacher({n for n, v in categories("ssd.txt", "woodiness", False).items() if v[0] == "herbacée"} - {"Gleditsia triacanthos"}),  # arbre noté herbacé par erreur dans LEDA
        "LED_FLOTTE": flottaison(),
        "LED_APPENDICES": appendices(),
        **{trait: mesures("seed_shape.txt", "mm", c, c, c, c, germe) for trait, c in (("LED_LONGUEUR_GRAINE", "length (single value) [mm]"), ("LED_LARGEUR_GRAINE", "width (single value) [mm]"),
                                                                                  ("LED_EPAISSEUR_GRAINE", "height (single value) [mm]"))},
        "LED_LONGEVITE": longevite(),
        "LED_MASSE_FEUILLE": mesures("leaf_mass.txt", "mg", "mean LM [mg]", "single value [mg]", "minimum LM [mg]", "maximum LM [mg]"),
        "LED_TAILLE_FEUILLE": mesures("leaf_size.txt", "mm2", "mean LS [mm^2]", "single value [mm^2]", "minimum LS [mm^2]", "maximum LS [mm^2]"),
        "LED_RAMIFIEE": categories("branching.txt", "branching"),
        "LED_DENSITE_TIGE": densite(),
        "LED_BOURGEONS_SAISON": bourgeons("buds_seasonality.txt", {"BBS above ground": "au-dessus du sol", "budb seas. at soil surface": "au ras du sol", "BBS below ground": "sous terre"},
                                          lambda x: " et ".join(MOTS[m] for m in x.split(" & "))),
        "LED_BOURGEONS_NIVEAU": bourgeons("buds_vertical_dist.txt", {"buds in layer >10 cm": "plus haut que 10 cm", "buds in layer 1-10cm": "de 1 à 10 cm", "buds at soil surface": "au ras du sol",
                                          "buds in layer -10-0cm": "jusqu'à 10 cm sous terre", "buds in layer < -10cm": "plus profond"}, {"none": "aucun", "1-10": "1 à 10", ">10": "plus de 10"}.__getitem__),
    }


# --- GRIN, nodosités observées ----------------------------------------------

GRIN = {"GRI_NODOSITES": ("Nodosités observées", None, "Publications citées par GRIN. Des nodosités suggèrent la fixation d'azote mais ne la mesurent pas. "
                          "Aucune nodosité vue dans un essai ne prouve pas que la plante n'en forme jamais")}


def nom_grin(nom):
    """Nom sans auteur, avec son rang le plus précis. « Hook. f. » est un auteur, pas une forme."""
    nom = " ".join(nom.split())
    m = sources.BINOME.match(nom)
    if not m or re.search(r" (unranked|hybr|spp|nothosubsp|nothovar|convar|group|Group|cv)\b", nom):
        return None, "nom au-dessus de l'espèce, hybride, groupe ou rang non reconnu"
    espece = sources.formes(f"{m['h'] or ''}{m['g']} {m['x'] or ''}{m['e']}")[0]
    rangs = re.findall(r" (subsp|var|f)\. (?!subsp\b|var\b)([a-zë-]{3,})", m["i"])
    return espece + (f" {rangs[-1][0]}. {rangs[-1][1]}" if rangs else ""), False


def grin():
    vus = defaultdict(lambda: defaultdict(set))
    for fichier, resultat in (("racines-positif", "oui, sur les racines"), ("tiges-positif", "oui, sur les tiges"), ("racines-negatif", "aucune vue sur les racines")):
        for l in p.lire_feuilles(BRUT / f"grin-nodulation/{fichier}.xlsx", {"Nodulation"})["Nodulation"][1:]:
            if l.get("E", "").strip():  # les fichiers listent aussi des plantes sans résultat
                for citation in re.split(r"<br ?/?>", l.get("F", "")):
                    if texte := re.sub(r"<[^>]+>", "", citation).split("Note:")[0].strip():
                        vus[" ".join(l["B"].split())][resultat].add(texte)
                vus[" ".join(l["B"].split())].setdefault(resultat, set())
    r = {}
    for nom, v in vus.items():
        contradiction = "aucune vue sur les racines" in v and len(v) > 1
        r[nom] = ("RÉSULTATS CONTRADICTOIRES : " * contradiction + " ; ".join(f"{k} ({len(c)} publication{'s' if len(c) > 1 else ''})" for k, c in v.items()), None, None)
    return {"GRI_NODOSITES": r}


# --- DoPI, visiteurs des fleurs ---------------------------------------------

PREUVES = {1: "pollinisation confirmée", 2: "porte du pollen", 3: "vu sur la fleur", 4: "visite sans pollinisation"}
VISITE = """CREATE TABLE visite_fleur(taxon_id TEXT NOT NULL REFERENCES taxon(id), organisme TEXT NOT NULL, ordre TEXT, famille TEXT, groupe_especes INTEGER NOT NULL CHECK(groupe_especes IN (0,1)),
    releves INTEGER NOT NULL, etudes INTEGER NOT NULL, releves_france INTEGER NOT NULL, preuve INTEGER CHECK(preuve IN (1,2,3,4)), nectar INTEGER NOT NULL, pollen INTEGER NOT NULL,
    mois TEXT, deja_connue INTEGER NOT NULL CHECK(deja_connue IN (0,1)), source_id TEXT NOT NULL REFERENCES source(id), PRIMARY KEY(taxon_id,organisme)) WITHOUT ROWID"""


def niveau(valeurs):
    """Meilleur niveau observé. 4, sans pollinisation, seulement si rien d'autre n'a été vu."""
    bons = {int(v) for v in valeurs if v in ("1", "2", "3", "4")}
    return min(bons) if bons else None


def dopi(db, t):
    with open(BRUT / "dopi/DoPI_dataset_2.0.csv", encoding="utf-8-sig", newline="") as f:
        lignes = list(csv.DictReader(f))
    # Dans quelques publications, la colonne « pollination » est une suite de nombres et non un niveau de 1 à 4 : on n'y croit nulle part.
    fausses = {l["publication"] for l in lignes if l["pollination"] not in ("1", "2", "3", "4", "NA")}
    visites, refus, connus = {}, Counter(), set()
    for l in lignes:
        cle = tuple(v for c, v in l.items() if c != "record")
        if cle in connus:  # même étude, même lieu, même date, mêmes espèces : compté une seule fois
            continue
        connus.add(cle)
        plante, insecte = l["plant_species"], l["pollinator_species"]
        if plante.endswith(" sp.") or insecte.endswith(" sp.") or " " not in plante or " " not in insecte:
            refus[(plante, insecte)] += 1
            continue
        v = visites.setdefault((plante, insecte), {"ordre": l["pollinator_order"], "famille": l["pollinator_family"], "n": 0, "fr": 0, "etudes": set(), "niveaux": set(), "recolte": set(), "mois": set()})
        v["n"] += 1
        v["fr"] += l["country"] == "France"
        v["etudes"].add(l["publication"])
        if l["publication"] not in fausses:
            v["niveaux"].add(l["pollination"])
        v["recolte"] |= set(l["resource_collected"].split(", "))
        if l["month"].isdigit():
            v["mois"].add(int(l["month"]))
    for (plante, insecte), n in refus.items():
        ecarts.ecarter("DOPI", "identification moins précise que l'espèce", {"plante": plante, "visiteur": insecte, "releves": n})
    cumul = {}
    for (plante, insecte), v in visites.items():
        donnee = {"plante": plante, "visiteur": insecte, "releves": v["n"]}
        cherche, info = e.nom_utilisable(plante)
        if not cherche:
            ecarts.ecarter("DOPI", info, donnee)
        elif taxon := t("DOPI", cherche, donnee):
            c = cumul.setdefault((taxon, insecte), v | {"groupe": info})
            if c is not v and c["etudes"] is not v["etudes"]:  # deux noms pour la même plante
                c["n"] += v["n"]
                c["fr"] += v["fr"]
                c["groupe"] = c["groupe"] and info
                for k in ("etudes", "niveaux", "recolte", "mois"):
                    c[k] = c[k] | v[k]
    deja = set(db.execute("SELECT taxon_id, organisme FROM relation_vivante WHERE categorie IN ('fleur','pollinisation','visite')"))
    absent = lambda x: None if x == "NA" else x
    db.executemany("INSERT INTO visite_fleur VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,'DOPI')", (
        (taxon, insecte, absent(v["ordre"]), absent(v["famille"]), int(v["groupe"]), v["n"], len(v["etudes"]), v["fr"], niveau(v["niveaux"]), int("nectar" in v["recolte"]),
         int("pollen" in v["recolte"]), ",".join(map(str, sorted(v["mois"]))) or None, int((taxon, insecte) in deja)) for (taxon, insecte), v in cumul.items()))
    n, plantes_, nouvelles = db.execute("SELECT count(*), count(DISTINCT taxon_id), sum(1-deja_connue) FROM visite_fleur").fetchone()
    print(f"DOPI : {len(lignes)} lignes, {len(lignes) - len(connus)} doublons exacts, {len(fausses)} publications au niveau de preuve illisible")
    print(f"DOPI : {n} couples plante-visiteur pour {plantes_} plantes, dont {nouvelles} absents de GloBI et d'EuPPollNet ; {sum(ecarts._comptes['DOPI'].values())} écartés")
    print("  Preuve : " + ", ".join(f"{PREUVES.get(k, 'inconnue')} {x}" for k, x in db.execute("SELECT preuve, count(*) FROM visite_fleur GROUP BY 1 ORDER BY 1 IS NULL, 1")))


# --- commandes ---------------------------------------------------------------

def ajouter():
    caracteres, nodosites = leda(), grin()
    db, temporaire, t = e.ouvrir_copie()
    db.execute("DROP TABLE IF EXISTS visite_fleur")
    e.retirer(db, "LEDA", "LED_")
    e.retirer(db, "GRIN", "GRI_")
    e.retirer(db, "DOPI", "DOP_")
    db.executemany("INSERT INTO source VALUES(?,?,?,?,?,'2026-12-13')", [
        ("LEDA", "LEDA Traitbase (Kleyer et al. 2008), caractères de la flore du nord-ouest de l'Europe", "https://doi.org/10.1111/j.1365-2745.2008.01430.x", "À vérifier avant toute redistribution ; citer Kleyer et al. 2008", "fichiers 2008-2016"),
        ("DOPI", "DoPI 2.0, Database of Pollinator Interactions (Balfour et al. 2022)", "https://doi.org/10.5281/zenodo.22876365", "CC BY 4.0", "2.0"),
        ("GRIN", "USDA GRIN, données de nodulation", "https://npgsweb.ars-grin.gov", "À vérifier avant toute redistribution ; citer USDA-ARS GRIN", "2026-12-13")])
    db.execute(VISITE)
    for raison, l in IMPOSSIBLES:
        ecarts.ecarter("LEDA", raison, l)
    e.ecrire(db, t, "LEDA", caracteres, LEDA, nom_leda)
    e.ecrire(db, t, "GRIN", nodosites, GRIN, nom_grin)
    dopi(db, t)
    e.fermer_copie(db, temporaire)


def afficher_visites(db, t):
    ls = db.execute("SELECT * FROM visite_fleur WHERE taxon_id=? ORDER BY preuve IS NULL, preuve, etudes DESC, releves DESC, organisme", (t,)).fetchall()
    if not ls:
        print("  Aucune donnée.")
        return
    print(f"  {len(ls)} espèces de visiteurs, dont {sum(not l['deja_connue'] for l in ls)} absentes de GloBI et d'EuPPollNet, et {sum(l['releves_france'] > 0 for l in ls)} vues en France")
    for k, libelle in (*PREUVES.items(), (None, "niveau de preuve inconnu")):
        g = [l for l in ls if l["preuve"] == k]
        if g:
            print(f"  {libelle[0].upper() + libelle[1:]} : {len(g)} ({', '.join(l['organisme'] for l in g[:5])}{'…' if len(g) > 5 else ''})")
    mois = {int(m) for l in ls if l["mois"] for m in l["mois"].split(",")}
    if mois:
        print("  Mois des visites relevées : " + ", ".join(e.MOIS[m - 1] for m in sorted(mois)))
    if any(l["groupe_especes"] for l in ls):
        print("  Une partie des relevés porte sur un groupe d'espèces proches.")


def fiche(nom):
    e.fiche(nom)
    db = p.ouvrir()
    t = p.trouver(db, nom)
    print("\nLEDA, flore du nord-ouest de l'Europe. Pour information, hors calcul des associations")
    e.afficher(db, t, "LEDA", LEDA)
    print("\nDoPI, visiteurs des fleurs en Europe. Être vu sur une fleur ne prouve pas la pollinisation")
    afficher_visites(db, t)
    print("\nGRIN, nodosités des légumineuses")
    e.afficher(db, t, "GRIN", GRIN)
    import essai_sid  # ici : essai_sid utilise ce module
    print("\nSID, graines. Pour information, hors calcul des associations")
    e.afficher(db, t, "SID", essai_sid.TRAITS)
    import essai_nutrition
    print("\nComposition des aliments, Ciqual et FoodData Central")
    essai_nutrition.afficher(db, t)
    print("\nFPI, liste de plantes alimentaires. Y figurer ne veut pas dire comestible")
    essai_nutrition.afficher_fpi(db, t)
    import essai_protection
    print("\nTAXREF v18, présence en France")
    essai_protection.afficher_statut(db, t)
    print("\nEPPO, ravageurs et maladies connus dans le monde. Ne dit pas qu'ils sont présents chez vous")
    essai_protection.afficher_eppo(db, t)
    import essai_local
    print("\nGBIF, observations dans la commune")
    essai_local.afficher(db, t)
    import essai_usages
    print("\nUsages traditionnels, jardinage et variétés. Un usage ancien ne prouve ni l'efficacité ni l'innocuité")
    essai_usages.afficher(db, t)
    import essai_epdb
    print("\nEdible Plant Database, textes en anglais. « Mangée » ne veut pas dire sans danger")
    essai_epdb.afficher(db, t)
    import essai_photos
    print("\nPhotos. Noms donnés par les sources ; citer l'auteur et la licence")
    essai_photos.afficher(db, t)


if __name__ == "__main__":
    if sys.argv[1:] == ["ajouter"]:
        ajouter()
    elif len(sys.argv) == 3 and sys.argv[1] == "fiche":
        fiche(sys.argv[2])
    else:
        sys.exit(__doc__)
