#!/usr/bin/env python3
"""Essai sur une COPIE de la base : caractères de Pladias (flore tchèque). La base principale n'est jamais ouverte en écriture.

  python3 essai_pladias.py ajouter           ajoute ou remplace Pladias dans database/plantes.essai.sqlite
  python3 essai_pladias.py fiche "ortie"     fiche de la copie, suivie des données Pladias

À relancer après « essai_effets.py construire », qui recrée la copie.
Tous les caractères portent le préfixe PLA_ : aucun calcul d'association ne les lit, pas même la hauteur.
Définitions : fiches détaillées de pladias.cz, consultées le 2026-12-13.
"""
import os
import re
import shutil
import sqlite3
import sys
from collections import defaultdict

import ecarts
import plantes as p
import sources
from essai_effets import COPIE

DOSSIER = p.RACINE / "data/raw/pladias"
CLO = "Source CLO-PLA 3.4, d'où vient aussi la distance d'extension de GRooT : ce n'est pas une seconde preuve."
ELL = "Chytrý et al. 2018. EIVE s'appuie sur ces indices : ce n'est pas une seconde preuve."
HERBEN = "Moyenne des milieux où vit la plante : décrit où elle pousse, pas ce qu'elle supporte."
VOISIN = "PLA-AGREGAT"

# trait: (libellé, unité, définition)
TRAITS = {
    "PLA_FLORAISON": ("Floraison", None, "Mois de début et de fin en République tchèque"),
    "PLA_HAUTEUR": ("Hauteur à maturité", "m", "Plantes adultes sauvages, de la limite basse à la limite haute courante. Longueur de tige pour les plantes aquatiques"),
    "PLA_FORME_VIE": ("Forme de vie", None, "Raunkiaer : position des bourgeons à la mauvaise saison. Forme principale en premier"),
    "PLA_REPRODUCTION": ("Reproduction par graines", None, "Origine des gamètes"),
    "PLA_POLLINISATEURS": ("Pollinisateurs", None, "Groupes observés, au moins 25 individus par plante. Entre parenthèses : moins de 10 % des visiteurs"),
    "PLA_DISPERSION": ("Dispersion", None, "Stratégie de Sádlo et al. 2018"),
    "PLA_DIASPORE": ("Ce qui se disperse", None, "Partie de la plante qui se détache et donne un nouvel individu"),
    "PLA_ORGANE": ("Organe de propagation", None, "Organe de croissance clonale le plus important, herbacées clonales seulement. " + CLO),
    "PLA_EXTENSION": ("Distance entre pousse mère et pousse fille", "cm", "Moyenne de classes : moins de 1 cm, 1 à 25 cm, plus de 25 cm. Une valeur de 50 veut dire « plus de 25 ». " + CLO),
    "PLA_REJETONS": ("Nouvelles pousses par pousse et par an", None, "Moyenne de classes, représentées par 0,5, 1, 6 et 15. " + CLO),
    "PLA_PERSISTANCE": ("Durée du lien entre pousses", "ans", "Moyenne de classes. Une valeur de 4 veut dire « plus de 2 ans ». " + CLO),
    "PLA_INDICE_CLONAL": ("Indice de propagation clonale", None, "De 2 à 8 : rejetons et distance combinés. " + CLO),
    "PLA_ORGANES_LIBRES": ("Fragments ou bulbilles qui se détachent", None, "Herbacées clonales seulement. " + CLO),
    "PLA_RACINE_PRINCIPALE": ("Racine principale", None, "Gardée toute la vie ou remplacée par d'autres racines. " + CLO),
    "PLA_BOURGEONS": ("Bourgeons sous terre, par pousse", None, "Somme de classes : 0, 5 ou 15 bourgeons par niveau. Bourgeons des racines non comptés. " + CLO),
    "PLA_BOURGEONS_PROFONDS": ("Bourgeons à plus de 10 cm, par pousse", None, "Classes 0, 5 ou 15. Bourgeons des racines non comptés. " + CLO),
    "PLA_BOURGEONS_RACINES": ("Bourgeons sur les racines", None, "Position et rôle. Pladias n'en donne pas le nombre réel. " + CLO),
    "PLA_EXPANSIVE": ("Expansive en République tchèque", None, "Plante indigène dont l'abondance augmente depuis 1990. Un effet négatif sur les autres plantes n'est PAS exigé"),
    "PLA_STATUT": ("Statut en République tchèque", None, "Origine et degré d'invasion. Ne vaut pas pour la France"),
    "PLA_ICS": ("Fréquence sur sol nu recolonisé (ICS)", None, "De 1, absente, à 9, très fréquente, dans 21 séries de succession"),
    "PLA_ICP": ("Aptitude à coloniser (ICP)", None, "De 1 à 9. Plus de 5 : plus fréquente sur les sols recolonisés que dans le paysage"),
    "PLA_SUCCESSION": ("Âge typique du milieu après perturbation", "ans", "Médiane du temps après perturbation. 75 veut dire « plus de 50 ans »"),
    "PLA_FORET": ("Lien avec la forêt", None, "Plaine chaude, puis collines et montagnes"),
    "PLA_MILIEUX": ("Milieux favorables", None, "Habitats où la plante a son optimum, parmi 88"),
    "PLA_DOMINE": ("Domine souvent", None, "Habitats où elle couvre fréquemment plus de 25 % du sol. Indice, pas une preuve de concurrence"),
    "PLA_LUMIERE": ("Besoin en lumière", None, "Indice d'Ellenberg pour la flore tchèque, de 1 à 9. " + ELL),
    "PLA_TEMPERATURE": ("Besoin en chaleur", None, "Indice d'Ellenberg pour la flore tchèque, de 1 à 9. " + ELL),
    "PLA_HUMIDITE": ("Humidité du sol", None, "Indice d'Ellenberg pour la flore tchèque, de 1 à 12. " + ELL),
    "PLA_REACTION": ("Réaction du sol", None, "Indice d'Ellenberg pour la flore tchèque, de 1, très acide, à 9, calcaire. Ce n'est pas un pH. " + ELL),
    "PLA_NUTRIMENTS": ("Richesse du sol", None, "Indice d'Ellenberg pour la flore tchèque, de 1 à 9. " + ELL),
    "PLA_SEL": ("Tolérance au sel", None, "Indice d'Ellenberg pour la flore tchèque, de 0 à 9. " + ELL),
    "PLA_PERTURB_FREQUENCE": ("Fréquence des perturbations du milieu", None, "Logarithme décimal du nombre de perturbations par an, toute la végétation. " + HERBEN),
    "PLA_PERTURB_SEVERITE": ("Sévérité des perturbations du milieu", None, "De 0 à 1, toute la végétation. " + HERBEN),
    "PLA_PERTURB_FREQUENCE_HERBES": ("Fréquence des perturbations, strate herbacée", None, "Logarithme décimal du nombre de perturbations par an. " + HERBEN),
    "PLA_PERTURB_SEVERITE_HERBES": ("Sévérité des perturbations, strate herbacée", None, "De 0 à 1. " + HERBEN),
    "PLA_PERTURB_STRUCTURE": ("Perturbation déduite de la structure de la végétation", None, "De 0 à 1, toute la végétation. " + HERBEN),
    "PLA_PERTURB_STRUCTURE_HERBES": ("Perturbation déduite de la structure, strate herbacée", None, "De 0 à 1. " + HERBEN),
    "PLA_SPECIALISTE": ("Spécialisation écologique", None, "Indice ESI, toutes végétations. Élevé : plante liée à peu de milieux. Entre parenthèses : poids de la plante dans le calcul"),
    "PLA_SPECIALISTE_FORET": ("Spécialisation écologique en forêt", None, "Indice ESI, végétation forestière seulement"),
    "PLA_SPECIALISTE_OUVERT": ("Spécialisation écologique en milieu ouvert", None, "Indice ESI, végétation non forestière seulement"),
    "PLA_POUSSES": ("Durée de vie des pousses", None, "Une pousse monocyclique fleurit et meurt dans l'année. " + CLO),
    "PLA_RAMIFICATION": ("Ramification des organes clonaux de tige", None, "Monopodiale : le bourgeon du bout continue. Sympodiale : un bourgeon de côté prend le relais. " + CLO),
    "PLA_BOURGEONS_SURFACE": ("Bourgeons au ras du sol, par pousse", None, "Classes 0, 5 ou 15. Bourgeons des racines non comptés. " + CLO),
    "PLA_BOURGEONS_0_10": ("Bourgeons de 0 à 10 cm de profondeur, par pousse", None, "Classes 0, 5 ou 15. Bourgeons des racines non comptés. " + CLO),
    "PLA_BOURGEONS_PROFONDEUR": ("Profondeur moyenne des bourgeons", "cm", "Bourgeons des racines non comptés. " + CLO),
    "PLA_BOURGEONS_AVEC_RACINES": ("Bourgeons sous terre, racines comprises, par pousse", None, "Somme de classes, pas un vrai comptage. " + CLO),
    "PLA_BOURGEONS_SURFACE_RACINES": ("Bourgeons au ras du sol, racines comprises, par pousse", None, "Classes, pas un vrai comptage. " + CLO),
    "PLA_BOURGEONS_0_10_RACINES": ("Bourgeons de 0 à 10 cm, racines comprises, par pousse", None, "Classes, pas un vrai comptage. " + CLO),
    "PLA_BOURGEONS_PROFONDS_RACINES": ("Bourgeons à plus de 10 cm, racines comprises, par pousse", None, "Classes, pas un vrai comptage. " + CLO),
    "PLA_BOURGEONS_PROFONDEUR_RACINES": ("Profondeur moyenne des bourgeons, racines comprises", "cm", CLO),
    "PLA_LISTE_ROUGE": ("Liste rouge tchèque 2017", None, "Catégorie tchèque, puis catégorie UICN. Vaut pour la République tchèque, pas pour la France"),
    "PLA_LISTE_ROUGE_2012": ("Liste rouge tchèque 2012", None, "Vaut pour la République tchèque, pas pour la France. Remplacée par celle de 2017"),
    "PLA_PROTECTION": ("Protection légale en République tchèque", None, "Ne dit rien de la protection en France"),
    "PLA_INTRODUCTION": ("Introduction en République tchèque", None, "Catalogue des plantes exotiques de Pyšek et al. 2022 : arrivée, degré d'invasion, première mention, origine, nombre de mailles occupées"),
}

MOTS = {
    "macrophanerophyte": "arbre, bourgeons à plus de 2 m", "nanophanerophyte": "arbuste, bourgeons de 0,3 à 2 m",
    "chamaephyte": "bourgeons à moins de 30 cm du sol", "hemicryptophyte": "vivace ou bisannuelle, bourgeons au ras du sol",
    "geophyte": "bourgeons sous terre", "hydrophyte": "bourgeons dans l'eau", "therophyte": "annuelle, passe l'hiver ou l'été en graine",
    "facultative allogamy": "surtout croisée", "mixed mating": "croisée et autoféconde", "facultative autogamy": "surtout autoféconde",
    "allogamy self-incompatibility": "croisée obligatoire, auto-incompatible", "allogamy": "croisée", "autogamy": "autoféconde",
    "apomixis": "graines sans fécondation", "obligate apomixis": "graines toujours sans fécondation",
    "facultative apomixis": "graines parfois sans fécondation", "sterility": "stérile",
    "hoverflies": "syrphes", "other Diptera": "autres diptères", "flies s. l.": "mouches", "solitary bees": "abeilles solitaires",
    "bumblebees": "bourdons", "beetles": "coléoptères", "butterflies": "papillons", "other Hymenoptera": "autres hyménoptères",
    "honeybee": "abeille domestique", "nitidulids": "nitidules", "meat flies s. l.": "mouches à viande", "other pollinators": "autres",
    "bee flies": "bombyles", "wasps": "guêpes", "thrips": "thrips", "unknown": "non identifiés",
    "Allium (mainly autochory)": "surtout par elle-même, près du pied", "Epilobium (mainly anemochory and autochory)": "vent et par elle-même",
    "Cornus (mainly autochory and endozoochory)": "par elle-même et animaux qui mangent les fruits",
    "Sparganium (mainly autochory and hydrochory)": "par elle-même et eau", "Lycopodium (mainly anemochory)": "vent, spores ou graines très fines",
    "Zea (no dispersal)": "presque aucune", "Wolffia (mainly hydrochory)": "eau", "Bidens (mainly autochory and epizoochory)": "par elle-même et pelage des animaux",
    "Phragmites (mainly anemochory and hydrochory)": "vent et eau",
    "fruit, infrutescence or its part": "fruit", "seed": "graine", "shoot fragment": "fragment de tige", "spore": "spore", "turion": "turion (bourgeon d'hivernage aquatique)",
    "tumbleweed": "plante entière roulée par le vent", "bulbil or tuber": "bulbille ou tubercule", "stolon-born plantlet": "plantule de stolon",
    "leaf-born plantlet": "plantule de feuille", "budding": "bourgeonnement", "pseudovivipary": "plantules dans l'épi", "gametophyte-gemma": "propagule de gamétophyte",
    "hypogeogenous rhizome": "rhizome formé sous terre", "epigeogenous rhizome": "rhizome formé en surface puis enterré", "stolon": "stolon",
    "root with adventitious buds": "racines drageonnantes", "bulb": "bulbe", "root tuber": "tubercule de racine", "belowground stem tuber": "tubercule de tige",
    "budding plant": "plante qui bourgeonne", "stolon with tuber": "stolon à tubercule", "stem fragment": "fragment de tige",
    "lateral roots": "racines latérales", "primary root": "racine principale", "hypocotyl": "base de la tige (hypocotyle)",
    "additive": "s'ajoutent aux autres bourgeons", "regenerative": "servent après une blessure", "necessary": "indispensables à son cycle",
    "0": "absente des forêts", "1.1": "surtout forêt fermée", "1.2": "surtout lisières et clairières", "2.1": "autant forêt que milieu ouvert", "2.2": "surtout milieu ouvert",
    "native": "indigène", "archaeophyte": "introduite avant 1500", "neophyte": "introduite après 1500", "archaeophyte/neophyte": "introduite, date incertaine",
    "cultivated only": "cultivée seulement", "lack of evidence of occurrence in the wild": "présence sauvage non prouvée",
    "monocyclic shoots prevailing": "surtout d'un an", "dicyclic or polycyclic shoots prevailing": "surtout de deux ans ou plus",
    "sympodial": "sympodiale", "monopodial": "monopodiale", "dichotomous": "en fourche",
    "not protected by law": "non protégée", "critically threatened taxon": "protégée, en danger critique", "endangered taxon": "protégée, en danger", "vulnerable taxon": "protégée, vulnérable",
    "cas": "occasionnelle", "nat": "naturalisée", "inv": "envahissante",
    "casual": "occasionnelle", "naturalized": "naturalisée", "invasive": "envahissante",
}
MOIS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
OUI_NON = {"PRAVDA": True, "NEPRAVDA": False}  # « vrai » et « faux » en tchèque


ROUGE = {"A1": "éteinte", "A2": "disparue ou non revue", "A3": "disparition incertaine", "C1": "en danger critique", "C2": "en danger", "C3": "vulnérable", "C4a": "presque menacée", "C4b": "données insuffisantes"}
CAUSE = {"t": ", en déclin", "r": ", rare", "b": ", rare et en déclin", "": ""}
UICN = {"EX", "RE", "CR", "EN", "VU", "NT", "LC", "DD", "NA", "NE"}
ORIGINES = {"E": "Europe", "M": "région méditerranéenne", "As": "Asie", "Af": "Afrique", "Au": "Australie", "AmN": "Amérique du Nord", "AmC": "Amérique centrale", "AmS": "Amérique du Sud",
            "AmN & C & S": "Amériques", "anec": "connue seulement dans les milieux créés par l'homme", "hybrid": "hybride"}
COMMUNAUTE = """CREATE TABLE communaute_pladias(taxon_id TEXT NOT NULL REFERENCES taxon(id), rang TEXT NOT NULL CHECK(rang IN ('association','alliance','classe')), code TEXT NOT NULL,
    role TEXT NOT NULL CHECK(role IN ('diagnostique','constante','dominante')), groupe_especes INTEGER NOT NULL CHECK(groupe_especes IN (0,1)), nom_source TEXT NOT NULL,
    source_id TEXT NOT NULL REFERENCES source(id), PRIMARY KEY(taxon_id,code,role)) WITHOUT ROWID"""
COMMUNAUTES = {"24-": ("association", "diagnostique"), "25-": ("association", "constante"), "26-": ("association", "dominante"), "27-": ("alliance", "diagnostique"),
               "28-": ("alliance", "constante"), "29-": ("classe", "diagnostique"), "30-": ("classe", "constante")}


def traduire(mot):
    """Un mot inconnu arrête tout : mieux vaut une erreur qu'une donnée mal comprise."""
    return MOTS[mot.strip()]


def nom_utilisable(nom):
    """(nom à chercher, agrégat ?) ou (None, raison). Un nom n'est jamais réduit à l'espèce sans le dire."""
    nom = " ".join(nom.replace("\xa0", " ").split())
    court, agregat = re.subn(r" (agg\.|s\. l\.)$", "", nom)
    m = sources.BINOME.match(court)
    if not m:
        return None, "genre, famille, section ou cultivar"
    if m["i"].strip() and not re.fullmatch(r"(subsp|var|f)\. [a-zë-]+", m["i"].strip()):
        return None, "groupe, cultivar, hybride en formule ou nothosous-espèce"
    return court, bool(agregat)


def periode(debut, fin):
    a, b = int(float(debut)), int(float(fin))
    return MOIS[a - 1] if a == b else f"{MOIS[a - 1]} à {MOIS[b - 1]}"


def feuille(debut, nom="Sheet0"):
    """(en-tête, lignes) d'un tableau désigné par son numéro Pladias ou le début de son nom."""
    (f,) = [x for x in DOSSIER.glob("*.xlsx") if x.name.startswith(debut)]
    lignes = p.lire_feuilles(f, {nom})[nom]
    return lignes[0], [l for l in lignes[1:] if l.get("A")]


def simple(numero, convertir):
    """{nom: (brut, bas, haut)} pour un tableau à une valeur par plante."""
    r = {}
    for l in feuille(numero)[1]:
        if l.get("B", "") != "":
            if l["A"] in r:
                raise ValueError(f"{numero} : {l['A']} en double")
            r[l["A"]] = convertir(l["B"])
    return r


def chiffre(facteur=1):
    def f(x):
        v = round(float(x) * facteur, 3)
        return f"{v:g}", v, v
    return f


def texte(x):
    return traduire(x), None, None


def perturbations(x):
    """Pladias donne le logarithme décimal du nombre de perturbations par an. On ajoute la durée entre deux, plus parlante."""
    v = round(float(x), 3)
    n = 10 ** v
    return f"{v:g}, soit environ " + (f"{n:.2g} fois par an" if n >= 0.95 else f"une fois tous les {1 / n:.2g} ans" if n > 0.1 else f"une fois tous les {round(1 / n)} ans"), v, v


def rouge(x):
    if x == "taxon is not on the Red List":
        return "hors liste"
    m = re.fullmatch(r"(A[123]|C[123]|C4[ab])([trb]?)", x)
    return f"{x} : {ROUGE[m[1]]}{CAUSE[m[2]]}"


def uicn(x):
    if x == "LC(NA)":  # plante qui n'est pas sur la liste
        return None
    if x not in UICN:
        raise KeyError(x)
    return x


def specialisation(indice, poids):
    """« x » : indice non calculé pour cette plante."""
    n = {l["A"]: l["B"] for l in feuille(poids)[1]}
    return {l["A"]: (f"{float(l['B']):.2f} ({n[l['A']]})", round(float(l["B"]), 3), round(float(l["B"]), 3)) for l in feuille(indice)[1] if l["B"] != "x"}


def introductions():
    r = {}
    for l in feuille("P22401", "Table S3")[1]:
        duree, statut = l.get("D", ""), l.get("E", "")
        if not duree or not statut:
            continue
        epoque = "date incertaine" if duree == "ar/neo" else {"ar": "avant 1500", "neo": "après 1500"}[duree.split()[0]]
        mots = re.findall(r"AmN & C & S|\S+", l.get("H", ""))
        bouts = [epoque, traduire(statut), l.get("F") and f"première mention {l['F']}", mots and "origine : " + ", ".join(ORIGINES[m] for m in mots),
                 l.get("I") and f"{l['I']} maille{'s' if l['I'] != '1' else ''}"]
        r[l["A"]] = (" ; ".join(b for b in bouts if b), None, None)
    return r


def ellenberg():
    d = defaultdict(dict)
    for l in feuille("ecological", "Data")[1]:
        for trait, c, large in (("PLA_LUMIERE", "F", "L"), ("PLA_TEMPERATURE", "G", "M"), ("PLA_HUMIDITE", "H", "N"), ("PLA_REACTION", "I", "O"), ("PLA_NUTRIMENTS", "J", "P"), ("PLA_SEL", "K", None)):
            if l.get(c, "") != "":
                v = float(l[c])
                d[trait][l["A"]] = (f"{v:g}" + (", pousse dans des milieux très variés pour ce facteur" if large and l.get(large) == "x" else ""), v, v)
    return d


def communautes(db, t):
    """Plantes typiques, fréquentes ou dominantes de chaque groupement végétal tchèque. Pousser ensemble ne veut pas dire s'aider."""
    db.execute(COMMUNAUTE)
    for numero, (rang, role) in COMMUNAUTES.items():
        for l in feuille(numero)[1]:
            ligne = {"nom": l["A"], "rang": rang, "code": l["B"], "role": role}
            cherche, info = nom_utilisable(l["A"])
            if not cherche:
                ecarts.ecarter("PLADIAS", info, ligne)
            elif taxon := t("PLADIAS", cherche, ligne):
                db.execute("INSERT OR IGNORE INTO communaute_pladias VALUES(?,?,?,?,?,?,'PLADIAS')", (taxon, rang, l["B"], role, int(info), l["A"]))
    print("PLADIAS : {} liens entre {} plantes et {} groupements végétaux".format(*db.execute("SELECT count(*), count(DISTINCT taxon_id), count(DISTINCT code) FROM communaute_pladias").fetchone()))


def liste(numero):
    """Plusieurs valeurs par plante. Les valeurs secondaires, marquées 5, passent en dernier et entre parenthèses."""
    v = defaultdict(list)
    for l in feuille(numero)[1]:
        v[l["A"]].append((l.get("D") == "5", traduire(l["B"])))
    return {n: (", ".join(f"({m})" if second else m for second, m in sorted(x, key=lambda y: y[0])), None, None) for n, x in v.items()}


def lire():
    """{trait: {nom Pladias: (brut, bas, haut)}}"""
    d = {}
    d["PLA_FLORAISON"] = {l["A"]: (periode(l["B"], l["C"]), float(l["B"]), float(l["C"])) for l in feuille("152-")[1]}
    d["PLA_HAUTEUR"] = {l["A"]: (f"{float(l['D']):g} à {float(l['F']):g}", float(l["D"]), float(l["F"])) for l in feuille("225-")[1] if l.get("D") and l.get("F")}
    for trait, numero in (("PLA_FORME_VIE", "136-"), ("PLA_REPRODUCTION", "145-"), ("PLA_POLLINISATEURS", "320-"), ("PLA_DIASPORE", "139-")):
        d[trait] = liste(numero)
    d["PLA_DISPERSION"] = simple("141-", texte)
    d["PLA_ORGANE"] = simple("212-", texte)
    for trait, numero, facteur in (("PLA_EXTENSION", "209-", 100), ("PLA_REJETONS", "208-", 1), ("PLA_PERSISTANCE", "207-", 1), ("PLA_INDICE_CLONAL", "210-", 1),
                                   ("PLA_BOURGEONS", "203-", 1), ("PLA_BOURGEONS_PROFONDS", "199-", 1), ("PLA_ICS", "347-", 1), ("PLA_ICP", "348-", 1), ("PLA_SUCCESSION", "357-", 1)):
        d[trait] = simple(numero, chiffre(facteur))
    d["PLA_ORGANES_LIBRES"] = simple("211-", lambda x: ("oui" if OUI_NON[x] else "non", None, None))
    d["PLA_RACINE_PRINCIPALE"] = simple("194-", lambda x: ("gardée" if OUI_NON[x] else "remplacée par d'autres racines", None, None))
    role, position = simple("214-", texte), simple("213-", texte)
    d["PLA_BOURGEONS_RACINES"] = {n: (" ; ".join(x[n][0] for x in (position, role) if n in x), None, None) for n in position | role}
    plaine, monts = simple("153-", texte), simple("154-", texte)
    d["PLA_FORET"] = {n: (a if a == b else " ; ".join(f"{k} : {v}" for k, v in (("plaine", a), ("collines et montagnes", b)) if v), None, None)
                      for n in plaine | monts for a, b in [(plaine.get(n, (None,))[0], monts.get(n, (None,))[0])]}
    d["PLA_STATUT"] = {}
    for l in feuille("Pladias-taxa", "list_of_taxa")[1]:
        mots = list(dict.fromkeys(traduire(l[c]) for c in "EF" if l.get(c)))
        if mots:
            d["PLA_STATUT"][l["A"]] = (", ".join(mots), None, None)
    tete, lignes = feuille("habitats_en", "Data Pladias")
    d["PLA_MILIEUX"], d["PLA_DOMINE"] = {}, {}
    for l in lignes:
        for trait, codes in (("PLA_MILIEUX", "234"), ("PLA_DOMINE", "34")):
            if h := [tete[c].split(" ", 1)[1] for c, v in l.items() if c != "A" and v and v in codes]:
                d[trait][l["A"]] = (" ; ".join(h), None, None)
    tete, lignes = feuille("Expansive", "Habitats")
    ou = {l["A"]: [" ".join(tete[c].split()) for c, v in l.items() if c != "A" and v == "1"] for l in lignes}
    regions = [c for c, v in feuille("Expansive", "Regions")[0].items() if v.startswith("Region ")]
    d["PLA_EXPANSIVE"] = {}
    for l in feuille("Expansive", "Regions")[1]:
        n = sum(l.get(c) == "1" for c in regions)
        d["PLA_EXPANSIVE"][l["A"]] = (f"dans {n} régions sur {len(regions)}" + (" ; milieux : " + ", ".join(ou[l["A"]]) if ou.get(l["A"]) else ""), n, n)
    d |= ellenberg()
    for trait, numero in (("PLA_PERTURB_FREQUENCE", "34-"), ("PLA_PERTURB_FREQUENCE_HERBES", "36-")):
        d[trait] = simple(numero, perturbations)
    for trait, numero in (("PLA_PERTURB_SEVERITE", "35-"), ("PLA_PERTURB_SEVERITE_HERBES", "37-"), ("PLA_PERTURB_STRUCTURE", "38-"), ("PLA_PERTURB_STRUCTURE_HERBES", "39-"),
                          ("PLA_BOURGEONS_SURFACE", "197-"), ("PLA_BOURGEONS_0_10", "198-"), ("PLA_BOURGEONS_PROFONDEUR", "204-"), ("PLA_BOURGEONS_AVEC_RACINES", "205-"),
                          ("PLA_BOURGEONS_SURFACE_RACINES", "200-"), ("PLA_BOURGEONS_0_10_RACINES", "201-"), ("PLA_BOURGEONS_PROFONDS_RACINES", "202-"), ("PLA_BOURGEONS_PROFONDEUR_RACINES", "206-")):
        d[trait] = simple(numero, chiffre())
    for trait, indice, poids in (("PLA_SPECIALISTE", "158-", "160-"), ("PLA_SPECIALISTE_FORET", "161-", "163-"), ("PLA_SPECIALISTE_OUVERT", "164-", "166-")):
        d[trait] = specialisation(indice, poids)
    d["PLA_POUSSES"] = liste("195-")
    d["PLA_RAMIFICATION"] = liste("196-")
    d["PLA_PROTECTION"] = simple("218-", texte)
    d["PLA_LISTE_ROUGE_2012"] = simple("217-", lambda x: (rouge(x), None, None))
    nationale, monde = simple("275-", rouge), simple("276-", uicn)
    d["PLA_LISTE_ROUGE"] = {n: (v + (f" ; UICN {monde[n]}" if monde.get(n) else ""), None, None) for n, v in nationale.items()}
    d["PLA_INTRODUCTION"] = introductions()
    return d


def ouvrir_copie():
    """(base temporaire, chemin, rattacheur). La copie n'est remplacée qu'à la fin, par « fermer_copie »."""
    if not COPIE.exists():
        sys.exit("Copie absente : lancez d'abord « python3 essai_effets.py construire ».")
    ecarts.DOSSIER = COPIE.with_name("plantes.essai.ecartees")  # les données écartées de la base principale ne bougent pas
    memoire = sqlite3.connect(":memory:")
    memoire.executescript((p.RACINE / "database/schema.sql").read_text(encoding="utf-8"))
    memoire.executescript((p.ICI / "complements.sql").read_text(encoding="utf-8"))
    memoire.execute("PRAGMA foreign_keys=OFF")
    index = p.charger_wfo(memoire)
    p.charger_kew(index)
    ecarts._fichiers.clear()      # les écarts de WFO sont déjà gardés par la base principale
    ecarts._comptes.clear()
    memoire.close()
    temporaire = COPIE.with_suffix(".tmp")
    shutil.copyfile(COPIE, temporaire)
    db = sqlite3.connect(temporaire)
    db.execute("PRAGMA foreign_keys=ON")
    return db, temporaire, sources.Rattacheur(db, index)


def fermer_copie(db, temporaire):
    ecarts.terminer()
    db.commit()
    if db.execute("PRAGMA foreign_key_check").fetchone() or db.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
        sys.exit("Copie incohérente : rien n'a été remplacé.")
    db.close()
    os.replace(temporaire, COPIE)


def retirer(db, source, prefixe):
    db.execute("DELETE FROM measurement WHERE source_id=?", (source,))
    db.execute("DELETE FROM nom_non_rattache WHERE source_id=?", (source,))
    db.execute("DELETE FROM trait_definition WHERE substr(id,1,4)=?", (prefixe,))
    db.execute("DELETE FROM source WHERE id=?", (source,))


def ecrire(db, t, source, donnees, traits, utilisable):
    """Écrit {trait: {nom: (brut, bas, haut)}}. La valeur d'un groupe d'espèces ne sert que si l'espèce n'en a pas."""
    db.execute("INSERT OR IGNORE INTO context VALUES(?,?,NULL,NULL)", (VOISIN, "Donnée d'un groupe d'espèces proches, rattachée à l'espèce du même nom : approximation"))
    db.executemany("INSERT INTO trait_definition VALUES(?,?,?,?)", [(x, *v) for x, v in traits.items()])
    n = 0
    for trait, valeurs in donnees.items():
        propres, groupes = defaultdict(dict), defaultdict(dict)
        for nom, v in valeurs.items():
            ligne = {"caractere": trait, "nom": nom, "valeur": v[0]}
            cherche, info = utilisable(nom)
            if not cherche:
                ecarts.ecarter(source, info, ligne)
            elif taxon := t(source, cherche, ligne):
                (groupes if info else propres)[taxon].setdefault(v, nom)
        for taxon, vs in groupes.items():
            if taxon in propres:
                for v, nom in vs.items():
                    ecarts.ecarter(source, "groupe d'espèces : l'espèce a déjà sa propre valeur", {"caractere": trait, "nom": nom, "valeur": v[0]})
        for table, contexte in ((propres, None), ({k: v for k, v in groupes.items() if k not in propres}, VOISIN)):
            for taxon, vs in table.items():
                for (brut, bas, haut), nom in vs.items():
                    n += 1
                    if len(vs) > 1:  # plusieurs noms de la source pour un même taxon : on garde tout, en disant lequel
                        brut += f" (sous le nom {nom})"
                    db.execute("INSERT INTO measurement VALUES(?,?,?,?,?,?,?,?,?,'derived')", (f"{source}-{n}", taxon, trait, source, contexte, brut, bas, haut, traits[trait][1]))
    for l in db.execute("""SELECT d.label, count(DISTINCT m.taxon_id), count(DISTINCT CASE WHEN r.taxon_id IS NOT NULL THEN m.taxon_id END) FROM measurement m JOIN trait_definition d ON d.id=m.trait_id
            LEFT JOIN (SELECT DISTINCT taxon_id FROM repartition WHERE zone_code IN ('FRA','COR') AND eteinte=0 AND douteuse=0) r ON r.taxon_id=m.taxon_id
            WHERE m.source_id=? GROUP BY m.trait_id ORDER BY 3 DESC""", (source,)):
        print(f"  {l[0]:<52}{l[1]:>6} plantes, {l[2]:>5} en France")
    print(f"{source} : {n} données, {sum(ecarts._comptes[source].values())} écartées")


def ajouter():
    donnees = lire()
    db, temporaire, t = ouvrir_copie()
    db.execute("DROP TABLE IF EXISTS communaute_pladias")
    retirer(db, "PLADIAS", "PLA_")
    db.execute("INSERT INTO source VALUES('PLADIAS','Pladias, base de la flore et de la végétation tchèques (Chytrý et al. 2021)','https://pladias.cz',"
               "'Recherche, enseignement, conservation ; usage commercial soumis à accord ; citer Pladias et les sources d''origine','2026-12-13','2026-12-13')")
    ecrire(db, t, "PLADIAS", donnees, TRAITS, nom_utilisable)
    communautes(db, t)
    fermer_copie(db, temporaire)


def afficher(db, t, source, traits):
    """Caractères d'une source. La sous-espèce ne sert que si l'espèce n'a rien, et elle est nommée."""
    espece = db.execute("SELECT name FROM taxon_info WHERE taxon_id=?", (t,)).fetchone()[0]
    proches = [(t, None)] + [(l[0], l[1]) for l in db.execute(
        "SELECT DISTINCT i.taxon_id, i.name FROM taxon_info i JOIN measurement m USING(taxon_id) WHERE m.source_id=? AND i.status='accepted' AND (i.name LIKE ? OR i.name LIKE ?) ORDER BY i.name",
        (source, espece + " subsp. %", espece + " var. %"))]
    vide = True
    for trait, (libelle, unite, _) in traits.items():
        for taxon, infra in proches:
            ls = db.execute("SELECT raw_value, context_id FROM measurement WHERE taxon_id=? AND trait_id=? ORDER BY rowid", (taxon, trait)).fetchall()
            for l in ls:
                note = (" [groupe d'espèces proches]" if l["context_id"] else "") + (f" [{infra}]" if infra else "")
                brut, sep, nom_source = l["raw_value"].partition(" (sous le nom ")
                print(f"  {libelle} : {brut}{' ' + unite if unite and unite not in brut else ''}{sep}{nom_source}{note}")
                vide = False
            if ls and not infra:
                break
    if vide:
        print("  Aucune donnée.")


def compagnes(db, t, limite=15):
    """[(nom, groupements communs)] : plantes fréquentes ou dominantes dans les mêmes associations végétales."""
    return db.execute("""SELECT i.name, count(DISTINCT b.code) n FROM (SELECT DISTINCT code FROM communaute_pladias WHERE taxon_id=? AND rang='association' AND role IN ('constante','dominante')) a
        JOIN communaute_pladias b ON b.code=a.code AND b.role IN ('constante','dominante') AND b.taxon_id<>? JOIN taxon_info i ON i.taxon_id=b.taxon_id GROUP BY b.taxon_id ORDER BY n DESC, i.name LIMIT ?""", (t, t, limite)).fetchall()


def afficher_communautes(db, t):
    roles = dict(db.execute("SELECT role, count(*) FROM communaute_pladias WHERE taxon_id=? AND rang='association' GROUP BY role", (t,)).fetchall())
    if not roles:
        print("  Groupements végétaux : aucune donnée.")
        return
    print("  Groupements végétaux tchèques : " + ", ".join(f"{k} dans {roles[k]}" for k in ("diagnostique", "constante", "dominante") if k in roles))
    if c := compagnes(db, t):
        print("  Plantes souvent trouvées avec elle : " + ", ".join(f"{l[0]} ({l[1]})" for l in c) + ". Pousser ensemble ne prouve pas qu'elles s'aident")


def fiche(nom):
    p.BASE = COPIE
    p.fiche(nom)
    db = p.ouvrir()
    print("\nPladias, flore tchèque : dates et milieux à adapter à votre région. Pour information, hors calcul des associations")
    afficher(db, p.trouver(db, nom), "PLADIAS", TRAITS)
    afficher_communautes(db, p.trouver(db, nom))


if __name__ == "__main__":
    if sys.argv[1:] == ["ajouter"]:
        ajouter()
    elif len(sys.argv) == 3 and sys.argv[1] == "fiche":
        fiche(sys.argv[2])
    else:
        sys.exit(__doc__)
