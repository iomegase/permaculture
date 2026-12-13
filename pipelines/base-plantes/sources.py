"""Chargement des sources téléchargées. Chaque fonction lit une source et la rattache aux taxons acceptés.

Règles : une valeur absente reste absente ; un nom douteux va dans nom_non_rattache ; la source est toujours gardée.
"""
import csv
import gzip
import io
import json
import math
import re
import statistics
import zipfile
from collections import Counter, defaultdict

import plantes as p
from ecarts import ecarter

BRUT = p.RACINE / "data/raw"
GLOBI = p.RACINE / "database/plantes.globi.csv.gz"
AUXILIAIRES = p.RACINE / "database/plantes.auxiliaires.csv.gz"
COMPAGNES = BRUT / "permapeople/compagnes.jsonl"

# identifiant : (titre, adresse, licence annoncée, version, dossier)
DESCRIPTION = {
    "GROOT": ("Global Root Traits (GRooT), Guerrero-Ramírez et al. 2021", "https://doi.org/10.1111/geb.13179", "Citer l'article", "GitHub, 2026-12"),
    "TAXREF": ("TAXREF, référentiel taxonomique national (MNHN)", "https://inpn.mnhn.fr", "CC BY 4.0 (GBIF)", "GBIF, 2026-12"),
    "GRIIS": ("Registre des espèces introduites et envahissantes, France", "https://griis.org", "CC BY 4.0", "GBIF, 2026-12"),
    "FUNGALROOT": ("FungalRoot, Soudzilovskaia et al. 2020", "https://doi.org/10.1111/nph.16569", "CC BY-NC 4.0 : pas d'usage commercial", "1.0"),
    "NODULATION": ("Nodulation des genres de légumineuses, Afkhami et al. 2018", "https://doi.org/10.5061/dryad.625tn", "CC0", "2018"),
    "DUKE": ("Dr. Duke's Phytochemical and Ethnobotanical Databases (USDA)", "https://doi.org/10.15482/USDA.ADC/1239279", "CC0", "2015"),
    "LOTUS": ("LOTUS, substances naturelles par organisme", "https://doi.org/10.7554/eLife.70780", "CC BY 4.0", "2026-04-13"),
    "TPPT": ("Toxic Plants–PhytoToxins, Günthardt et al. 2018", "https://doi.org/10.1021/acs.jafc.8b01639", "CC BY 4.0 (Zenodo)", "2018"),
    "VOLATILS": ("Composés volatils émis par les plantes (GC-IMS), 2023", "https://doi.org/10.5281/zenodo.8413202", "CC BY 4.0", "1.0.0"),
    "ALLELO": ("Effet de l'allélopathie, méta-analyse, Zhang et al. 2021", "https://doi.org/10.6084/m9.figshare.13014404", "Non précisée", "v2"),
    "PSF": ("Rétroactions plante-sol, méta-analyse, 2019", "https://doi.org/10.6084/m9.figshare.7985195", "Non précisée", "v1"),
    "ASSOC": ("Cultures associées en horticulture, Paut et al. 2024", "https://doi.org/10.57745/HV33V1", "Licence Ouverte Etalab 2.0", "2024"),
    "CONC39": ("Concurrence et coexistence, synthèse de 39 études, Adler et al. 2018", "https://doi.org/10.5061/dryad.q5mg97b", "CC0", "2018"),
    "ASTER": ("Concurrence entre Asteraceae, Sheppard et Brendel 2021", "https://doi.org/10.5061/dryad.qrfj6q5ff", "CC0", "2021"),
    "RESEAUX": ("Réseaux d'interactions entre plantes, méta-analyse", "https://doi.org/10.5061/dryad.1sm06sp", "CC0", "2020"),
    "DUARTE": ("Facilitation en altitude au Chili, Duarte et al. 2020", "https://doi.org/10.5061/dryad.ns1rn8pr7", "CC0", "2020"),
    "MYCODB": ("MycoDB, réponse des plantes aux mycorhizes", "https://doi.org/10.5061/dryad.723m1", "CC0", "4"),
    "EIVE": ("Ecological Indicator Values for Europe 1.0, Dengler et al. 2023", "https://doi.org/10.3897/VCS.98324", "CC BY 4.0", "1.0"),
    "PERTURB": ("Disturbance indicator values, Midolo et al. 2023", "https://doi.org/10.5281/zenodo.7116957", "CC BY 4.0", "2022-12-13"),
    "ECOCROP": ("EcoCrop (FAO)", "https://github.com/OpenCLIM/ecocrop", "Non précisée", "GitHub, 2026-12"),
    "WCVP": ("World Checklist of Vascular Plants (Kew)", "https://powo.science.kew.org", "CC BY", "2026-06"),
    "GLONAF": ("Global Naturalized Alien Flora", "https://doi.org/10.5281/zenodo.17105725", "CC BY 4.0", "2.0"),
    "EUPOLL": ("EuPPollNet, réseaux plantes-pollinisateurs d'Europe", "https://doi.org/10.5281/zenodo.15183272", "CC BY 4.0", "1.3.0"),
    "AUSTRAITS": ("AusTraits, caractères de la flore australienne", "https://doi.org/10.5281/zenodo.24543275", "CC BY 4.0", "8.0.0"),
    "BIEN": ("BIEN, hauteurs maximales, 16 jeux de données retenus", "https://bien.nceas.ucsb.edu", "Données publiques ; citer BIEN et les études d'origine", "2026-12-13"),
    "WCFP": ("World Checklist of Food Plants", "https://doi.org/10.6084/m9.figshare.31441615", "Non précisée", "2026"),
    "PERMAPEOPLE": ("Permapeople.org", "https://permapeople.org", "CC BY-SA 4.0, citer la source", "2026-12-12"),
    "GLOBI": ("Global Biotic Interactions", "https://doi.org/10.5281/zenodo.22691479", "CC0, citer les études d'origine", "2026-09-10"),
}


# --- outils ----------------------------------------------------------------

BINOME = re.compile(r"^(?P<h>[×xX] ?)?(?P<g>[A-Z][a-zë-]+) (?P<x>(?:[×xX] )|×|x(?=[a-z]{6}))?(?P<e>[a-zëï-]{3,})(?P<i>.*)$")
RANG = re.compile(r"\b(subsp|ssp|var|f)\.? ([a-zë-]{3,})")


def formes(nom):
    """Écritures possibles d'un nom, sans auteur, de la plus précise à la moins précise."""
    nom = nom.replace("subsp. subsp.", "subsp.")
    nom = " ".join(nom.replace("_", " ").replace("\xa0", " ").split())
    m = BINOME.match(nom)
    if not m:
        return []
    genre, espece = ("× " if m["h"] else "") + m["g"], m["e"]
    bases = [f"{genre} × {espece}", f"{genre} {espece}"] if m["x"] else [f"{genre} {espece}", f"{genre} × {espece}"]
    if not m["x"] and espece.startswith("x") and len(espece) > 6:
        bases.append(f"{genre} × {espece[1:]}")       # « Fragaria xananassa »
    if r := RANG.search(m["i"]):
        rang = {"ssp": "subsp"}.get(r[1], r[1])
        return [f"{b} {rang}. {r[2]}" for b in bases]  # jamais réduit à l'espèce sans le dire
    return bases


class Rattacheur:
    def __init__(self, db, index):
        self.db, self.index, self.cache, self.refus = db, index, {}, set()

    def __call__(self, source, nom, ligne=None):
        """Taxon du nom, ou None. « ligne » est la donnée d'origine, gardée en JSON si le nom est refusé."""
        if nom not in self.cache:
            resultat = (None, "nom illisible ou au-dessus de l'espèce", None)
            for k, forme in enumerate(formes(nom)):
                r = self.index.chercher(forme)
                # Un taxon accepté (« Malus × domestica ») l'emporte sur un homographe non vérifié (« Malus domestica »).
                if k == 0 or r[0] and (not resultat[0] or r[0] in self.index.noms):
                    resultat = r
                if resultat[0] in self.index.noms:
                    break
            self.cache[nom] = resultat
        taxon, raison, propose = self.cache[nom]
        if not taxon and ligne is not None:
            ecarter(source, "nom non rattaché : " + raison, ligne, nom=nom, propose=propose)
        if not taxon and (source, nom) not in self.refus:
            self.refus.add((source, nom))
            self.db.execute("INSERT OR IGNORE INTO nom_non_rattache VALUES(?,?,?,?)", (source, nom, raison, propose))
        return taxon


class Mesures:
    """Écrit des caractères dans measurement."""

    def __init__(self, db, source):
        self.db, self.source, self.n = db, source, 0

    def definir(self, trait, libelle, unite, definition):
        self.db.execute("INSERT OR IGNORE INTO trait_definition VALUES(?,?,?,?)", (trait, libelle, unite, definition))

    def ajouter(self, taxon, trait, brut, bas=None, haut=None, unite=None, statut="measured"):
        self.n += 1
        if bas is not None and haut is not None and bas > haut:
            bas, haut = haut, bas
        self.db.execute("INSERT INTO measurement VALUES(?,?,?,?,NULL,?,?,?,?,?)",
                        (f"{self.source}-{self.n}", taxon, trait, self.source, str(brut), bas, haut, unite, statut))


def lire_csv(chemin, encodage="utf-8-sig", sep=","):
    with open(chemin, encoding=encodage, errors="replace", newline="") as f:
        yield from csv.DictReader(f, delimiter=sep)


def lire_zip(chemin, fichier, encodage="utf-8-sig", sep=",", guillemets=csv.QUOTE_MINIMAL):
    with zipfile.ZipFile(chemin) as z:
        nom = next(n for n in z.namelist() if n.endswith(fichier))
        with z.open(nom) as brut:
            f = gzip.open(brut) if nom.endswith(".gz") else brut
            yield from csv.DictReader(io.TextIOWrapper(f, encoding=encodage, errors="replace", newline=""),
                                      delimiter=sep, quoting=guillemets)


def avec_titres(entete, ligne):
    """Ligne de tableur avec le titre de chaque colonne au lieu de sa lettre."""
    return {f"{entete.get(c) or ''} [{c}]".strip(): v for c, v in ligne.items()}


def nombre(texte):
    v = p.nombre(str(texte).replace(",", ".").strip()) if texte is not None else None
    return v if v is not None and math.isfinite(v) else None


# --- noms, répartition, statut --------------------------------------------

def taxref(db, t):
    francais = defaultdict(list)
    for l in lire_zip(BRUT / "taxref/taxref-dwca.zip", "vernacularname.txt", sep="\t", guillemets=csv.QUOTE_NONE):
        if l["language"] == "Français":
            francais[l["id"]].append(l["vernacularName"])
    n = 0
    for l in lire_zip(BRUT / "taxref/taxref-dwca.zip", "taxon.txt", sep="\t", guillemets=csv.QUOTE_NONE):
        if l["kingdom"] != "Plantae" or l["taxonRank"] not in ("species", "subspecies", "variety"):
            continue
        # L'ordre compte : le nom principal de TAXREF est inséré en premier et sert à l'affichage.
        noms = list(francais.get(l["id"], ()))
        if l["vernacularName"] and l["taxonID"] == l["acceptedNameUsageID"]:
            noms.insert(0, l["vernacularName"])
        if not noms or not (taxon := t("TAXREF", l["scientificName"], l | {"noms français": noms})):
            continue
        for bloc in noms:
            for nom in re.split(r",\s+(?![^()]*\))|\s*;\s*", bloc):
                nom = re.sub(r"\s*\((le|la|l'|l’|les)\)\s*$", "", nom.strip(), flags=re.I)
                if len(nom) > 2:
                    n += db.execute("INSERT OR IGNORE INTO vernacular_name VALUES(?,?,'fr','TAXREF')", (taxon, nom)).rowcount
    return f"{n} noms français"


def wcvp(db, t):
    refuses, correspondance, formes_vie = set(), {}, Mesures(db, "WCVP")
    formes_vie.definir("FORME_VIE", "Forme de vie", None, "Description de Kew, en anglais")
    formes_vie.definir("CLIMAT", "Climat", None, "Description de Kew, en anglais")
    for l in lire_zip(BRUT / "wcvp/wcvp.zip", "wcvp_names.csv", sep="|", guillemets=csv.QUOTE_NONE):
        if l["taxon_status"] != "Accepted" or l["taxon_rank"] not in ("Species", "Subspecies", "Variety"):
            continue
        if not (taxon := t("WCVP", l["taxon_name"], l)):
            refuses.add(l["plant_name_id"])
        else:
            correspondance[l["plant_name_id"]] = taxon
            if l["taxon_rank"] == "Species":
                for trait, champ in (("FORME_VIE", "lifeform_description"), ("CLIMAT", "climate_description")):
                    if l[champ]:
                        formes_vie.ajouter(taxon, trait, l[champ])
    zones, lignes = {}, {}
    for l in lire_zip(BRUT / "wcvp/wcvp.zip", "wcvp_distribution.csv", sep="|", guillemets=csv.QUOTE_NONE):
        if l["plant_name_id"] in refuses:
            ecarter("WCVP", "répartition d'un nom non rattaché", l)
        taxon = correspondance.get(l["plant_name_id"])
        if not taxon or not l["area_code_l3"]:
            continue
        code = l["area_code_l3"].upper()
        zones[code] = (l["area"], l["continent"])
        nouveau = tuple(int(l[c] or 0) for c in ("introduced", "extinct", "location_doubtful"))
        # Deux noms de Kew pour un même taxon : indigène et présent l'emportent.
        ancien = lignes.get((taxon, code))
        lignes[(taxon, code)] = nouveau if ancien is None else tuple(map(min, ancien, nouveau))
    db.executemany("INSERT INTO zone VALUES(?,?,?)", ((c, *v) for c, v in zones.items()))
    db.executemany("INSERT INTO repartition VALUES(?,?,?,?,?)", ((*c, *v) for c, v in lignes.items()))
    return f"{len(lignes)} présences dans {len(zones)} zones"


PROCHES = {"FRA", "BEL", "DEU", "CHE", "ITA", "ESP", "GBR", "LUX", "NLD"}


def envahissantes(db, t):
    griis = BRUT / "griis-france/griis-france-dwca.zip"
    invasif = {l["id"] for l in lire_zip(griis, "speciesprofile.txt", sep="\t", guillemets=csv.QUOTE_NONE) if l["isInvasive"] == "Invasive"}
    statuts = {}
    for l in lire_zip(griis, "taxon.txt", sep="\t", guillemets=csv.QUOTE_NONE):
        if l["kingdom"] != "Plantae":
            continue
        nom = l["acceptedNameUsage"] or l["scientificName"]
        if taxon := t("GRIIS", nom, l | {"envahissante": l["id"] in invasif}):
            if l["id"] in invasif:
                statuts[taxon] = "envahissante en France"
            else:
                statuts.setdefault(taxon, "introduite en France")
    db.executemany("INSERT INTO envahissante VALUES(?,'GRIIS',?,1)", statuts.items())
    noms = {l["id"]: l["taxa_accepted"] for l in lire_csv(BRUT / "glonaf/glonaf_taxon_wcvp.csv")}
    regions, voisins = defaultdict(set), set()
    proches = {l["id"] for l in lire_csv(BRUT / "glonaf/glonaf_region.csv") if l["code"].split(".")[0] in PROCHES}
    for l in lire_csv(BRUT / "glonaf/glonaf_flora2.csv"):
        nom = noms.get(l["taxon_wcvp_id"])
        if nom and nom != "NA" and (taxon := t("GLONAF", nom, l)):
            regions[(taxon, "envahissante" if l["status"] == "Invasive" else "naturalisée")].add(l["region_id"])
            if l["status"] == "Invasive" and l["region_id"] in proches:
                voisins.add((taxon, l["region_id"]))
    # Seulement les plantes qui ne sont pas indigènes en France métropolitaine.
    indigenes = {l[0] for l in db.execute("SELECT taxon_id FROM repartition WHERE zone_code='FRA' AND introduite=0")}
    compte = Counter(t_ for t_, _ in voisins if t_ not in indigenes)
    db.executemany("INSERT INTO envahissante VALUES(?,'GLONAF','envahissante en France ou pays voisin',?)", compte.items())
    db.executemany("INSERT INTO envahissante VALUES(?,'GLONAF',?,?)", ((*c, len(r)) for c, r in regions.items()))
    return f"{sum(s.startswith('env') for s in statuts.values())} envahissantes en France, {len({c[0] for c in regions})} naturalisées dans le monde"


# --- caractères des plantes ------------------------------------------------

RACINES = {  # trait GRooT : (identifiant, libellé, unité)
    "Rooting_depth": ("PROFONDEUR_RACINES", "Profondeur des racines", "m"),
    "Lateral_spread": ("EXTENSION_CLONALE", "Extension par rhizomes ou stolons", "cm/an"),
    "Root_mass_fraction": ("FRACTION_RACINES", "Part des racines dans la masse de la plante", "g/g"),
    "Specific_root_length": ("LONGUEUR_SPECIFIQUE_RACINES", "Longueur spécifique des racines", "m/g"),
    "Mean_Root_diameter": ("DIAMETRE_RACINES", "Diamètre moyen des racines", "mm"),
    "Root_tissue_density": ("DENSITE_RACINES", "Densité des tissus racinaires", "g/cm3"),
    "Root_N_concentration": ("AZOTE_RACINES", "Azote des racines", "mg/g"),
    "Root_C_N_ratio": ("CN_RACINES", "Rapport C/N des racines", None),
    "Root_mycorrhizal colonization": ("COLONISATION_MYCORHIZE", "Racines colonisées par des mycorhizes", "%"),
}


def noter_azote(m):
    m.definir("AZOTE", "Fixe l'azote de l'air", None, "oui, non, probable. « (genre) » : déduit du genre, pas mesuré sur l'espèce")


def noter_mycorhize(m):
    m.definir("MYCORHIZE", "Type de mycorhize", None, "AM arbusculaire, EcM ectomycorhize, ErM éricoïde, OM orchidoïde, NM aucune")


def groot(db, t):
    m = Mesures(db, "GROOT")
    for trait, libelle, unite in RACINES.values():
        m.definir(trait, libelle, unite, "Médiane par espèce ; bornes = premier et troisième quartiles")
    # Dans GRooT, « Lateral_spread » vient entièrement de CLO-PLA. L'unité (cm/an) est déduite des valeurs, de 0,5 à 50.
    m.db.execute("UPDATE trait_definition SET definition=? WHERE id='EXTENSION_CLONALE'",
                 ("Base CLO-PLA, via GRooT. Unité cm/an déduite de l'étendue des valeurs, à confirmer. Ce n'est pas l'étalement des racines",))
    noter_azote(m)
    noter_mycorhize(m)
    m.definir("PHOTOSYNTHESE", "Photosynthèse", None, "C3, C4 ou CAM")
    for l in lire_zip(BRUT / "groot/GRooTAggregateSpeciesVersion.zip", "GRooTAggregateSpeciesVersion.csv", "latin-1"):
        if l["traitName"] not in RACINES:
            ecarter("GROOT", "caractère que la base n'utilise pas", l)
        if l["traitName"] in RACINES and (taxon := t("GROOT", f"{l['genusTNRS']} {l['speciesTNRS']}", l)):
            trait, _, unite = RACINES[l["traitName"]]
            if (v := nombre(l["medianSpecies"])) is not None:
                m.ajouter(taxon, trait, round(v, 4), nombre(l["firstQuantile"]), nombre(l["thirdQuantile"]), unite)
    azote = {"Rhizobia": "oui", "Frankia": "oui", "Nostocaceae": "oui", "Present": "oui", "None": "non",
             "likely_Rhizobia": "probable", "likely_present": "probable"}
    vus, incertains = defaultdict(Counter), Counter()
    for l in lire_zip(BRUT / "groot/GRooTFullVersion.zip", "GRooTFullVersion.csv", "latin-1"):
        nom = f"{l['genusTNRS']} {l['speciesTNRS']}"
        for trait, v in (("AZOTE", azote.get(l["nitrogenFixationNodDB"])), ("MYCORHIZE", l["mycorrhizalAssociationTypeFungalRoot"]),
                         ("PHOTOSYNTHESE", l["photosyntheticPathway"])):
            if v and v != "uncertain":
                vus[(nom, trait)][v] += 1
            elif v:
                incertains[(nom, trait)] += 1
    for (nom, trait), n in incertains.items():
        ecarter("GROOT", "valeur incertaine selon la source", {"plante": nom, "caractere": trait, "valeur": "uncertain", "lignes": n})
    for (nom, trait), v in vus.items():
        if taxon := t("GROOT", nom, {"plante": nom, "caractere": trait, "valeurs": dict(v)}):
            m.ajouter(taxon, trait, v.most_common(1)[0][0])
    return f"{m.n} mesures"


def nodulation(db, t):
    m = Mesures(db, "NODULATION")
    noter_azote(m)
    genres = defaultdict(list)
    for taxon, genre in db.execute("SELECT taxon_id, genus FROM taxon_info JOIN taxon ON id=taxon_id "
                                   "WHERE family='Fabaceae' AND status='accepted' AND rank='species'"):
        genres[genre].append(taxon)
    for l in lire_zip(BRUT / "nodulation/DataS1.zip", "Nodulation_clade.csv", "latin-1"):
        statut = {"yes": "oui (genre)", "no": "non (genre)"}.get(l["Genus Nodulation Status"].strip())
        if not statut or l["Genus"].strip() not in genres:
            ecarter("NODULATION", "statut du genre incertain" if not statut else "genre sans espèce acceptée dans la base", l)
        for taxon in genres.get(l["Genus"].strip(), ()) if statut else ():
            m.ajouter(taxon, "AZOTE", statut, statut="derived")
    return f"{m.n} espèces de légumineuses, d'après leur genre"


def fungalroot(db, t):
    m = Mesures(db, "FUNGALROOT")
    noter_mycorhize(m)
    zip_ = BRUT / "fungalroot/fungalroot-dwca.zip"
    noms = {l["ID"]: l["scientificName"] for l in lire_zip(zip_, "occurrences.csv")}
    court = {"non-mycorrhizal": "NM", "EcM, AM undetermined": "EcM", "EcM, no AM colonization": "EcM", "EcM,AM": "EcM-AM"}
    types = defaultdict(Counter)
    for l in lire_zip(zip_, "measurements.csv"):
        v = court.get(l["measurementValue"], l["measurementValue"])
        if l["measurementType"] != "Mycorrhiza type":
            continue
        nom = noms.get(l["Core ID"], "")
        if v not in ("AM", "NM", "EcM", "EcM-AM", "ErM", "OM"):
            ecarter("FUNGALROOT", "type de mycorhize incertain ou composite", l | {"plante": nom})
        else:
            if taxon := t("FUNGALROOT", nom, l | {"plante": nom}):
                types[taxon][v] += 1
    for taxon, v in types.items():
        (principal, n), total = v.most_common(1)[0], sum(v.values())
        m.ajouter(taxon, "MYCORHIZE", principal if n == total else f"{principal} ({n} observations sur {total})")
    return f"{m.n} plantes"


def mycodb(db, t):
    m = Mesures(db, "MYCODB")
    m.definir("REPONSE_MYCORHIZE", "Gain de croissance dû aux mycorhizes", "ln(avec/sans)",
              "Moyenne des essais. 0 = aucun effet ; 0,69 = masse doublée")
    essais = defaultdict(list)
    for l in lire_csv(BRUT / "mycodb/MycoDB_version4.csv", "latin-1"):
        v = nombre(l["EFFECTSIZE1"])
        if v is not None and (taxon := t("MYCODB", l["PlantSpecies2018"].replace("_", " ").capitalize(), l)):
            essais[taxon].append(v)
    for taxon, v in essais.items():
        m.ajouter(taxon, "REPONSE_MYCORHIZE", round(sum(v) / len(v), 3), min(v), max(v), f"ln(avec/sans), {len(v)} essais")
    return f"{m.n} plantes"


def eive(db, t):
    m = Mesures(db, "EIVE")
    axes = {"LIGHT": ("N", "O"), "TEMPERATURE": ("Q", "R"), "MOISTURE": ("E", "F"), "REACTION": ("K", "L"), "NUTRIENTS": ("H", "I")}
    libelles = {f[0]: f[2] for f in p.FACTEURS}
    for axe in axes:
        m.definir("EIVE-" + axe, f"{libelles[axe]} (EIVE)", "indice 0-10", "Position de la niche en Europe, échelle continue de 0 à 10. Échelle différente des indices Ellenberg")
    entete, *lignes = p.lire_feuilles(BRUT / "eive/EIVE_Paper_1.0_SM_08.xlsx", {"mainTable"})["mainTable"]
    for l in lignes:
        if taxon := t("EIVE", l["A"], avec_titres(entete, l)):
            for axe, (c, _) in axes.items():
                if (v := nombre(l.get(c))) is not None:
                    m.ajouter(taxon, "EIVE-" + axe, round(v, 2), v, v, "indice 0-10", "derived")
    return f"{m.n} mesures"


def perturbations(db, t):
    m = Mesures(db, "PERTURB")
    axes = {"Disturbance.Severity": ("PERTURBATION_SEVERITE", "Sévérité des perturbations"), "Disturbance.Frequency": ("PERTURBATION_FREQUENCE", "Fréquence des perturbations"),
            "Mowing.Frequency": ("FAUCHE", "Fréquence de fauche"), "Grazing.Pressure": ("PATURAGE", "Pression de pâturage"), "Soil.Disturbance": ("TRAVAIL_SOL", "Perturbation du sol")}
    for trait, libelle in axes.values():
        m.definir(trait, libelle, "indice", "Optimum de l'espèce dans les relevés européens, pas une tolérance mesurée")
    for l in lire_csv(BRUT / "perturbations/disturbance_indicator_values.csv"):
        if taxon := t("PERTURB", l["species"], l):
            for c, (trait, _) in axes.items():
                if (v := nombre(l[c])) is not None:
                    e = nombre(l["SD_" + c]) or 0
                    m.ajouter(taxon, trait, v, v - e, v + e, "indice", "derived")
    return f"{m.n} mesures"


AUS = {  # caractères utiles et transposables ; les dates de floraison australiennes sont exclues
    "plant_height": ("HAUTEUR", "Hauteur", "m"), "plant_width": ("LARGEUR", "Largeur", "m"),
    "plant_growth_form": ("PORT", "Port", None), "life_history": ("CYCLE", "Cycle de vie", None),
    "woodiness": ("LIGNEUX", "Bois", None), "seed_dry_mass": ("MASSE_GRAINE", "Masse d'une graine", "mg"),
    "nitrogen_fixing": ("AZOTE", "Fixe l'azote de l'air", None), "parasitic": ("PARASITE", "Plante parasite", None),
    "resprouting_capacity": ("REJETS", "Capacité à rejeter", None), "vegetative_reproduction_ability": ("MULTIPLICATION", "Multiplication végétative", None),
    "storage_organ": ("RESERVES", "Organe de réserve", None), "seedbank_longevity_class": ("STOCK_GRAINES", "Durée des graines dans le sol", None),
    "pollination_syndrome": ("POLLINISATION", "Mode de pollinisation", None), "dispersal_syndrome": ("DISPERSION", "Mode de dispersion", None),
    "leaf_phenology": ("FEUILLAGE", "Feuillage", None), "leaf_mass_per_area": ("MASSE_SURFACIQUE_FEUILLE", "Masse foliaire surfacique", "g/m2"),
    "photosynthetic_pathway": ("PHOTOSYNTHESE", "Photosynthèse", None), "plant_tolerance_salt": ("TOLERANCE_SEL", "Tolérance au sel", None),
    "plant_physical_defence_structures": ("EPINES", "Défenses physiques", None),
}


def austraits(db, t):
    m = Mesures(db, "AUSTRAITS")
    noter_azote(m)
    for trait, libelle, unite in AUS.values():
        m.definir(trait, libelle, unite, "Voir la source de chaque mesure")
    with gzip.open(BRUT / "austraits/austraits-8.0.0-observed-means.csv.gz", "rt", encoding="utf-8", newline="") as f:
        for l in csv.DictReader(f):
            if l["trait_name"] not in AUS:
                continue
            if l["taxon_rank"] != "species":
                ecarter("AUSTRAITS", "mesure sur un autre rang que l'espèce", l)
                continue
            if not (taxon := t("AUSTRAITS", l["taxon_name"], l)):
                continue
            trait, _, unite = AUS[l["trait_name"]]
            if l["type"] == "numerical":
                if (v := nombre(l["value"])) is not None:
                    m.ajouter(taxon, trait, round(v, 4), nombre(l["value_min"]), nombre(l["value_max"]), unite)
            elif v := l["value_mode"]:
                if trait == "AZOTE":
                    v = {"nitrogen_fixer": "oui", "non_nitrogen_fixer": "non"}.get(v)
                if v:
                    m.ajouter(taxon, trait, v)
                else:
                    ecarter("AUSTRAITS", "fixation d'azote : valeur ambiguë", l)
    return f"{m.n} mesures"


ECO = {"TEMPERATURE_CULTURE": ("Température de culture", "°C", "TOPMN", "TOPMX", "TMIN", "TMAX"),
       "PLUIE_CULTURE": ("Pluie annuelle", "mm", "ROPMN", "ROPMX", "RMIN", "RMAX"),
       "PH_CULTURE": ("pH du sol en culture", "pH", "PHOPMN", "PHOPMX", "PHMIN", "PHMAX")}
# Colonnes à choix : caractère, libellé, colonne optimale, colonne supportée (None s'il n'y en a pas).
ECO_CHOIX = (("TEXTURE_SOL", "Texture du sol", "TEXT", "TEXTR"), ("DRAINAGE", "Drainage du sol", "DRA", "DRAR"),
             ("PROFONDEUR_SOL", "Profondeur de sol", "DEP", "DEPR"), ("FERTILITE_SOL", "Fertilité du sol", "FER", "FERR"),
             ("SALINITE", "Salinité du sol", "SAL", "SALR"), ("CLIMAT_CULTURE", "Climats de culture (Köppen)", "CLIZ", None),
             ("LONGUEUR_JOUR", "Longueur du jour", "PHOTO", None), ("USAGES", "Usages", "CAT", None), ("CYCLE", "Cycle de vie", "LISPA", None),
             ("RESISTE", "Résiste à", "ABITOL", None), ("CRAINT", "Craint", "ABISUS", None), ("ALERTE", "Alerte", "INTRI", None))
ECO_LUMIERE = {"heavy shade": (1, "ombre dense"), "light shade": (2, "mi-ombre"), "cloudy skies": (3, "lumière voilée"),
               "clear skies": (4, "soleil"), "very bright": (5, "plein soleil")}
ECO_FR = {
    "heavy": "lourd", "medium": "moyen", "light": "léger", "wide": "toutes textures", "organic": "organique",
    "well": "bien drainé", "poorly": "gorgé d'eau", "excessive": "très drainant", "low": "faible", "moderate": "moyenne", "high": "forte", "none": "nulle",
    "medium (50-150 cm)": "moyen, 50 à 150 cm", "deep": "profond, plus de 150 cm", "shallow": "peu profond, 20 à 50 cm", "very shallow": "très peu profond, moins de 20 cm",
    "medium (4-10 dS/m)": "moyenne",
    "tropical wet & dry": "tropical à saison sèche (Aw)", "tropical wet": "tropical humide (Ar)", "desert or arid": "aride (Bw)", "steppe or semiarid": "semi-aride (Bs)",
    "subtropical humid": "subtropical humide (Cf)", "subtropical dry summer": "méditerranéen (Cs)", "subtropical dry winter": "subtropical à hiver sec (Cw)",
    "temperate oceanic": "océanique tempéré (Do)", "temperate continental": "continental tempéré (Dc)", "temperate with humid winters": "tempéré à hiver humide (Df)",
    "temperate with dry winters": "tempéré à hiver sec (Dw)", "boreal": "boréal (E)", "polar": "polaire (F)",
    "short day": "jours courts", "neutral day": "jours moyens", "long day": "jours longs", "not sensitive": "indifférente",
    "medicinals & aromatic": "médicinale ou aromatique", "forest/wood": "bois", "forage/pasture": "fourrage", "environmental": "protection du milieu", "materials": "matières premières",
    "ornamentals/turf": "ornement ou gazon", "fruits & nuts": "fruits", "vegetables": "légume", "weed": "mauvaise herbe", "cover crop": "couverture du sol",
    "roots/tubers": "racines ou tubercules", "pulses": "légumineuse à graines", "cereals & pseudocereals": "céréale", "other": "autre",
    "annual": "annuelle", "biennial": "bisannuelle", "perennial": "vivace",
    "drought": "sécheresse", "flooding": "inondation", "fire": "feu", "grazing/browsing": "pâturage", "wind": "vent", "coastal salt spray": "embruns", "trampling": "piétinement",
    "erosion": "érosion", "hail": "grêle", "salt winds": "vents salés", "humidity": "humidité", "burial": "ensevelissement", "pollution": "pollution",
    "compete with companion crops": "concurrence des cultures associées",
    "can become a weed": "peut devenir envahissante (can become a weed)", "poisonous to man or animals": "toxique pour l'homme ou les animaux",
    "susceptible to nematodes": "sensible aux nématodes", "mono culture may cause erosion problems": "érosion possible en monoculture",
    "host plant for important pest & diseases": "héberge des ravageurs ou maladies importants"}


def eco_choix(texte):
    """Choix d'une cellule EcoCrop, en français. Une valeur inconnue est gardée telle quelle."""
    choix = []
    for c in re.split(r", (?![^(]*\))", "" if texte in (None, "NA") else texte):
        if c := c.strip():
            choix.append(ECO_FR.get(c) or ECO_FR.get(re.sub(r"\s*\(.*", "", c)) or c)
    return list(dict.fromkeys(choix))


def ecocrop(db, t):
    m = Mesures(db, "ECOCROP")
    for trait, (libelle, unite, *_) in ECO.items():
        m.definir(trait, libelle, unite, "Texte = plage optimale ; bornes = plage supportée")
    m.definir("GEL", "Température mortelle en croissance", "°C", "EcoCrop, KTMP")
    m.definir("DUREE_CULTURE", "Durée du cycle de culture", "jours", "EcoCrop, GMIN à GMAX")
    m.definir("GEL_REPOS", "Température mortelle au repos", "°C", "EcoCrop, KTMPR")
    m.definir("ALTITUDE_MAX", "Altitude maximale", "m", "EcoCrop, ALTMX")
    m.definir("LUMIERE_ECOCROP", "Lumière (EcoCrop)", None, "1 ombre dense à 5 plein soleil. Texte = optimum ; bornes = supporté")
    for trait, libelle, *_ in ECO_CHOIX:
        m.definir(trait, libelle, None, "EcoCrop (FAO)")
    for l in lire_csv(BRUT / "ecocrop/EcoCrop_DB.csv", "latin-1"):
        if not (taxon := t("ECOCROP", l["ScientificName"], l)):
            continue
        for trait, (_, unite, a, b, c, d) in ECO.items():
            a, b, c, d = (nombre(l[x]) for x in (a, b, c, d))
            if a is not None and b is not None:
                m.ajouter(taxon, trait, f"{a:g} à {b:g}", c, d, unite)
        if (v := nombre(l["KTMP"])) is not None:
            m.ajouter(taxon, "GEL", f"{v:g}", v, v, "°C")
        if (a := nombre(l["GMIN"])) and (b := nombre(l["GMAX"])):
            m.ajouter(taxon, "DUREE_CULTURE", f"{a:g} à {b:g}", a, b, "jours")
        if (v := nombre(l["KTMPR"])) is not None:
            m.ajouter(taxon, "GEL_REPOS", f"{v:g}", v, v, "°C")
        if v := nombre(l["ALTMX"]):
            m.ajouter(taxon, "ALTITUDE_MAX", f"{v:g}", v, v, "m")
        for trait, _, mieux, supporte in ECO_CHOIX:
            x, y = eco_choix(l[mieux]), eco_choix(l[supporte]) if supporte else []
            if x or y:
                autres = [c for c in y if c not in x]
                m.ajouter(taxon, trait, ", ".join(x) + (" ; " if x and autres else "") + ("supporté : " + ", ".join(autres) if autres else ""))
        if all(l[c] in ECO_LUMIERE for c in ("LIOPMN", "LIOPMX", "LIMN", "LIMX")):
            # EcoCrop inverse parfois les deux bornes : on les remet dans l'ordre, de l'ombre au soleil.
            o1, o2 = sorted(ECO_LUMIERE[l[c]] for c in ("LIOPMN", "LIOPMX"))
            s1, s2 = sorted(ECO_LUMIERE[l[c]] for c in ("LIMN", "LIMX"))
            m.ajouter(taxon, "LUMIERE_ECOCROP", (o1[1] if o1 == o2 else f"{o1[1]} à {o2[1]}") + f" ; supporté : {s1[1]} à {s2[1]}",
                      min(s1[0], o1[0]), max(s2[0], o2[0]))
    return f"{m.n} mesures"


PERMA = {"Light requirement": ("LUMIERE_CULTURE", "Lumière en culture"), "Water requirement": ("EAU_CULTURE", "Eau en culture"),
         "Soil type": ("SOL_CULTURE", "Type de sol"), "Layer": ("STRATE", "Strate"), "Life cycle": ("CYCLE", "Cycle de vie"),
         "Growth": ("VITESSE", "Vitesse de croissance"), "USDA Hardiness zone": ("RUSTICITE", "Zone de rusticité USDA"),
         "Edible parts": ("PARTIES_COMESTIBLES", "Parties comestibles"), "Edible uses": ("USAGES_ALIMENTAIRES", "Usages alimentaires"),
         "Utility": ("USAGES", "Usages"), "Warning": ("ALERTE", "Alerte"), "Root type": ("TYPE_RACINES", "Type de racines"),
         "Medicinal": ("MEDICINAL", "Usages médicinaux signalés")}


def longueur(texte):
    """Longueur en mètres, ou None si l'unité n'est pas sûre. Permapeople compte en mètres par défaut."""
    s = texte.lower().strip()
    f = re.fullmatch(r"(?:up to )?([\d.]+)(?:\s*(?:-|–|to)\s*([\d.]+))?\s*(m|cm|feet|ft|foot|meters?|metres?)?\.?", s)
    if not f:
        return None
    facteur = {"cm": 0.01, "feet": 0.3048, "ft": 0.3048, "foot": 0.3048}.get(f[3], 1)
    bas, haut = nombre(f[1]), nombre(f[2]) if f[2] else nombre(f[1])
    if bas is None or haut is None or not 0 < haut * facteur <= 120:
        return None
    return round(bas * facteur, 3), round(haut * facteur, 3)


def permapeople(db, t):
    m = Mesures(db, "PERMAPEOPLE")
    noter_azote(m)
    for trait, libelle in PERMA.values():
        m.definir(trait, libelle, None, "Fiche collaborative Permapeople, en anglais")
    for trait, libelle in (("HAUTEUR", "Hauteur"), ("LARGEUR", "Largeur")):
        m.definir(trait, libelle, "m", "Voir la source de chaque mesure")
    ids = {}
    for fiche in json.loads((BRUT / "permapeople/permapeople-complet.json").read_text(encoding="utf-8")):
        if not (taxon := t("PERMAPEOPLE", fiche["scientific_name"] or "", fiche)):
            continue
        ids[fiche["id"]] = taxon
        if fiche["type"] != "Plant":
            ecarter("PERMAPEOPLE", "variété : ne décrit pas l'espèce", fiche)
            continue  # les variétés ne décrivent pas l'espèce
        for d in fiche["data"]:
            cle, v = d["key"], str(d["value"] or "").strip()
            if not v or v.lower() == "true":
                continue
            if cle in PERMA:
                m.ajouter(taxon, PERMA[cle][0], v)
                if cle == "Utility" and "nitrogen fixer" in v.lower():
                    m.ajouter(taxon, "AZOTE", "oui")
            elif cle in ("Height", "Width"):
                if bornes := longueur(v):
                    m.ajouter(taxon, "HAUTEUR" if cle == "Height" else "LARGEUR", v, *bornes, "m")
                else:
                    ecarter("PERMAPEOPLE", "longueur illisible ou hors limites", {"id": fiche["id"], "plante": fiche["scientific_name"], cle: v})
    paires = 0
    if COMPAGNES.exists():
        for l in COMPAGNES.read_text().splitlines():
            l = json.loads(l)
            for c in l["compagnes"]:
                a, b = ids.get(l["id"]), ids.get(c)
                if not a or not b or a == b:
                    ecarter("PERMAPEOPLE", "compagnonnage : même espèce" if a and b else "compagnonnage : fiche absente ou nom non rattaché",
                            {"id": l["id"], "compagne": c})
                else:
                    paires += db.execute("INSERT OR IGNORE INTO compagnonnage VALUES(?,?,'PERMAPEOPLE')", (a, b)).rowcount
    return f"{m.n} caractères, {paires} compagnonnages" + ("" if COMPAGNES.exists() else " (téléchargement des compagnes en cours)")


# Jeux de BIEN qui donnent bien une hauteur adulte : au moins 74 % de leurs valeurs tombent à un facteur 2 près des hauteurs
# déjà connues. Les autres mesurent des semis, des pots ou de jeunes arbres, ou ne recensent que des arbres records.
# (caractère, auteur, début de la méthode, partie de l'adresse)
BIEN_RETENUS = (
    ("whole plant height", "Michael Kleyer", "actual measurement (following LEDA", "leda-traitbase"),
    ("maximum whole plant height", "Angela Moles", "", ""),
    ("maximum whole plant height", "", "", None),
    ("whole plant height", "Greg Reams", "", ""),
    ("whole plant height", "", "Maximum height", None),
    ("whole plant height", "Letcher SG", "max height", "dryad.d87v7"),
    ("whole plant height", "Price CA", "", "dryad.r3n45"),
    ("whole plant height", "Marx HE", "", "dryad.m88g7"),
    ("whole plant height", "J. P. Grime", "Maximum height", ""),
    ("whole plant height", "Ploton P", "", "dryad.f2b52"),
    ("whole plant height", "L. Poorter", "maximum height calculated", ""),
    ("whole plant height", "D.D. Ackerly", "Maximum height", ""),
    ("whole plant height", "T.L. Meers", "mean potential height", ""),
    ("whole plant height", "Molinari MA", "We used the Jepson Manual", "dryad.50hd2"),
    ("whole plant height", "S.E. Russo", "data from the literature", ""),
)


def bien_retenu(l):
    """Vrai si la ligne vient d'un jeu retenu. Une adresse None exige une adresse vide."""
    return any(l["caractere"] == c and (l["auteur"].startswith(a) if a else not l["auteur"]) and l["methode"].startswith(m)
               and (not l["adresse"] if u is None else u in l["adresse"]) for c, a, m, u in BIEN_RETENUS)


def hauteur_douteuse(valeurs, genre):
    """Raison du doute, ou None : études contradictoires (facteur 5) ou plante très éloignée des hauteurs connues de son genre."""
    if max(valeurs) > 5 * min(valeurs):
        return "études contradictoires : écart de plus de 5 fois"
    h = statistics.median(valeurs)
    if len(genre) >= 3 and (h > 3 * max(genre) or h < min(genre) / 5):
        return "hauteur très éloignée de celles du genre"
    return None


def bien(db, t):
    """Complète les hauteurs : seulement pour les plantes qui n'en ont aucune. À charger après AusTraits et Permapeople."""
    m = Mesures(db, "BIEN")
    m.definir("HAUTEUR", "Hauteur", "m", "Voir la source de chaque mesure")
    connues, genres = defaultdict(list), defaultdict(list)
    for taxon, h in db.execute("SELECT taxon_id, (value_low + value_high) / 2 FROM measurement WHERE trait_id='HAUTEUR' AND value_low IS NOT NULL"):
        connues[taxon].append(h)
    for taxon, v in connues.items():
        genres[t.index.noms.get(taxon, taxon).split()[0]].append(statistics.median(v))
    hauteurs = defaultdict(list)
    for l in lire_csv(BRUT / "bien/hauteurs.csv"):
        # 95e centile : proche du maximum, sans dépendre d'une seule mesure aberrante.
        if not bien_retenu(l):
            ecarter("BIEN", "étude non retenue : semis, pots, jeunes arbres, arbres records ou fiabilité non vérifiée", l)
        elif not (h := nombre(l["p95"])) or not 0 < h <= 120:
            ecarter("BIEN", "hauteur nulle ou supérieure à 120 m", l)
        elif taxon := t("BIEN", l["espece"], l):
            if taxon in connues:
                ecarter("BIEN", "non utilisée : la plante a déjà une hauteur d'une autre source", l)
            else:
                hauteurs[taxon].append((h, l["auteur"] or "auteur non précisé", l))
    douteuses = 0
    for taxon, v in hauteurs.items():
        genre = genres[t.index.noms.get(taxon, taxon).split()[0]]
        if raison := hauteur_douteuse([x for x, *_ in v], genre):
            douteuses += 1
            for *_, l in v:
                ecarter("BIEN", raison, l | ({"hauteurs_du_genre": [min(genre), max(genre)]} if genre else {}))
            continue
        h = round(statistics.median(x for x, *_ in v), 3)
        m.ajouter(taxon, "HAUTEUR", ", ".join(f"{a} : {x:.3g} m" for x, a, _ in v), h, h, "m")
    return f"{m.n} hauteurs ajoutées, {douteuses} douteuses écartées"


def wcfp(db, t):
    m = Mesures(db, "WCFP")
    m.definir("CULTIVEE", "Cultivée", None, "Signalée cultivée par GRIN-Global")
    m.definir("ALIMENT", "Usages recensés par Kew", None, "Catégories d'usage : présence d'un usage connu, pas une garantie d'innocuité")
    noms = {"human_food": "alimentation humaine", "animal_food": "alimentation animale", "invertebrate_food": "nourriture d'invertébrés",
            "medicines": "médecine", "poisons": "poison", "materials": "matériaux", "fuels": "combustible",
            "environmental_uses": "usages environnementaux", "social_uses": "usages sociaux", "gene_sources": "ressource génétique"}
    with zipfile.ZipFile(BRUT / "plantes-alimentaires/wcfp-2026.zip") as z:
        feuille = p.lire_feuilles(io.BytesIO(z.read("WCFP.xlsx")), {"WCFP"})["WCFP"]
        for fichier in ("WCFP_infraspecific_taxa_WCVP.csv", "WCFP_infraspecific_taxa_WFO_GRIN.csv"):
            for l in csv.DictReader(io.TextIOWrapper(z.open(fichier), encoding="utf-8-sig", errors="replace", newline="")):
                ecarter("WCFP", "sous-espèce ou variété que la base n'utilise pas", l | {"fichier": fichier})
    colonnes = {v: k for k, v in feuille[0].items()}
    lues = {*noms, "kingdom", "cultivated_GRIN"}
    for l in feuille[1:]:
        ecarter("WCFP", "colonnes que la base n'utilise pas", {c: l.get(k) for c, k in colonnes.items() if c not in lues})
        usages = [f for c, f in noms.items() if l.get(colonnes[c]) == "1"]
        if usages and l.get(colonnes["kingdom"]) == "Plantae" and (taxon := t("WCFP", l[colonnes["taxon_name_accepted"]], avec_titres(feuille[0], l))):
            m.ajouter(taxon, "ALIMENT", ", ".join(usages))
            if l.get(colonnes["cultivated_GRIN"]) == "1":
                m.ajouter(taxon, "CULTIVEE", "oui")
    return f"{m.n} plantes"


# --- chimie ----------------------------------------------------------------

def chimie(db, t):
    """LOTUS, Duke, TPPT et volatils, reliés entre eux par InChIKey ou par nom exact de molécule."""
    composes, par_nom, plantes_ = {}, {}, {}

    def ajouter(taxon, compose, source, partie="", teneur=None):
        cle = (taxon, compose, source, partie)
        ancien = plantes_.get(cle)
        plantes_[cle] = teneur if ancien is None else max(ancien, teneur or 0)

    with gzip.open(BRUT / "lotus/260413_frozen_metadata.csv.gz", "rt", encoding="utf-8", newline="") as f:
        for l in csv.DictReader(f):
            if l["organism_taxonomy_02kingdom"] != "Archaeplastida":
                continue
            if not (cle := l["structure_inchikey"]):
                ecarter("LOTUS", "molécule sans identifiant InChIKey", l)
                continue
            if not (taxon := t("LOTUS", l["organism_name"], l)):
                continue
            if cle not in composes:
                nom = l["structure_nameTraditional"] or l["structure_nameIupac"] or cle
                classe = l["structure_taxonomy_npclassifier_03class"] or l["structure_taxonomy_npclassifier_02superclass"]
                composes[cle] = (nom, classe if classe != "NA" else None, cle)
                par_nom.setdefault(nom.upper(), cle)
            ajouter(taxon, cle, "LOTUS")

    feuilles = p.lire_feuilles(BRUT / "tppt/TPPT_database.xlsx", {"Phytotoxins", "Plants", "Relationships"})
    toxines = {}
    for l in feuilles["Phytotoxins"][1:]:
        nom, cle = l["B"], l.get("G", "")
        cle = cle if re.fullmatch(r"[A-Z]{14}-[A-Z]{10}-[A-Z]", cle) else par_nom.get(nom.upper(), "TPPT:" + l["A"])
        composes.setdefault(cle, (nom, l.get("F"), cle if "-" in cle else None))
        par_nom.setdefault(nom.upper(), cle)
        toxines[l["A"]] = cle
    for l in feuilles["Relationships"][1:]:
        if not l.get("D") or l["B"] not in toxines:
            ecarter("TPPT", "relation sans plante ou toxine connue", avec_titres(feuilles["Relationships"][0], l))
        elif taxon := t("TPPT", l["E"], avec_titres(feuilles["Relationships"][0], l)):
            ajouter(taxon, toxines[l["B"]], "TPPT")
    m = Mesures(db, "TPPT")
    for trait, libelle in (("TOXICITE_HUMAINE", "Toxicité pour l'être humain"), ("TOXICITE_ANIMALE", "Toxicité pour les animaux"), ("PARTIE_TOXIQUE", "Partie toxique")):
        m.definir(trait, libelle, None, "Base TPPT (Agroscope). L'absence de mention ne signifie pas que la plante est sans danger")
    for l in feuilles["Plants"][1:]:
        if taxon := t("TPPT", l["B"], avec_titres(feuilles["Plants"][0], l)):
            for c, trait in (("M", "TOXICITE_HUMAINE"), ("N", "TOXICITE_ANIMALE"), ("L", "PARTIE_TOXIQUE")):
                if l.get(c):
                    m.ajouter(taxon, trait, l[c])

    duke = BRUT / "duke/Duke-Source-CSV.zip"
    taxons = {l["FNFNUM"]: l["TAXON"] for l in lire_zip(duke, "FNFTAX.csv", "latin-1")}

    def compose_duke(nom):
        nom = nom.strip()
        cle = par_nom.get(nom.upper())
        if not cle:
            cle = "NOM:" + nom.upper()
            composes[cle] = (nom.lower(), None, None)
            par_nom[nom.upper()] = cle
        return cle

    for l in lire_zip(duke, "FARMACY_NEW.csv", "latin-1"):
        nom = taxons.get(l["FNFNUM"], "")
        if l["CHEM"].strip() and (taxon := t("DUKE", nom, l | {"plante": nom})):
            if l["QUANT_UNIT"].strip() and (l["AMT_HI"].strip() or l["AMT_OR_LO"].strip()):
                ecarter("DUKE", "teneur dans une autre unité : présence gardée, teneur écartée", l | {"plante": nom})
            teneur = None if l["QUANT_UNIT"].strip() else max((v for c in ("AMT_HI", "AMT_OR_LO") if (v := nombre(l[c])) is not None), default=None)
            ajouter(taxon, compose_duke(l["CHEM"]), "DUKE", l["PPCO"].strip(), teneur)
    activites = {(compose_duke(l["CHEM"]), l["ACTIVITY"].strip()) for l in lire_zip(duke, "AGGREGAC.csv", "latin-1")
                 if l["CHEM"].strip() and l["ACTIVITY"].strip()}
    for l in lire_csv(BRUT / "volatils/Emissiondata_plants_GCIMS.csv", "latin-1", ";"):
        if l["compound"].lower().startswith("unknown"):
            ecarter("VOLATILS", "molécule non identifiée", l)
        elif l["compound"] and (taxon := t("VOLATILS", l["species"], l)):
            ajouter(taxon, compose_duke(l["compound"]), "VOLATILS", f"{l['plant_part']} ({l['plant_status']})")
    db.executemany("INSERT INTO compose VALUES(?,?,?,?)", ((c, *v) for c, v in composes.items()))
    db.executemany("INSERT OR IGNORE INTO activite_compose VALUES(?,?,'DUKE')", activites)
    db.executemany("INSERT INTO plante_compose VALUES(?,?,?,?,?)", ((*c, v) for c, v in plantes_.items()))
    return f"{len(composes)} molécules, {len(plantes_)} présences dans {len({c[0] for c in plantes_})} plantes, {len(activites)} activités"


# --- relations vivantes ----------------------------------------------------

def nom_valable(organisme):
    """Écarte « no name », « NA », codes de séquences et noms abrégés, qui créeraient de faux points communs."""
    return bool(re.match(r"[A-Z][a-zë-]{2,}( |$)", organisme)) and organisme.lower() not in ("unidentified", "unknown", "undetermined")


def groupe(regne, classe):
    if classe in ("Insecta", "Arachnida", "Aves", "Mammalia"):
        return {"Insecta": "insecte", "Arachnida": "acarien ou araignée", "Aves": "oiseau", "Mammalia": "mammifère"}[classe]
    r = regne.lower()
    if r in ("fungi",):
        return "champignon"
    if r in ("plantae", "archaeplastida", "viridiplantae"):
        return "plante"
    if "vir" in r:
        return "virus"
    if r in ("bacteria", "pseudomonadati", "bacillati", "eubacteria"):
        return "bactérie"
    if r in ("animalia", "metazoa"):
        return "autre animal"
    return "indéterminé"


def relations(db, t):
    """GloBI (réduit par extraire_globi.py) et EuPPollNet."""
    cumul = {}

    def ajouter(cle, infos, obs, etudes):
        v = cumul.setdefault(cle, [infos, 0, 0])
        v[1] += obs
        v[2] = max(v[2], etudes)

    with gzip.open(GLOBI, "rt", encoding="utf-8", newline="") as f:
        for l in csv.DictReader(f):
            if not nom_valable(l["acteur"]):
                ecarter("GLOBI", "organisme lié sans nom exploitable", l)
            elif taxon := t("GLOBI", l["hote"], l):
                ajouter((taxon, l["categorie"], l["acteur"], "GLOBI"),
                        (groupe(l["regne"], l["classe"]), l["ordre"] or None, l["famille"] or None), int(l["observations"]), int(l["etudes"]))
    pollen, incertains = {}, Counter()
    champs = ("Plant_accepted_name", "Plant_rank", "Plant_unsure_id", "Pollinator_accepted_name", "Pollinator_rank", "Pollinator_unsure_id", "Study_id")
    for l in lire_zip(BRUT / "eupollnet/JoseBSL_EuPPollNet-v1.3.0.zip", "3_Final_data/Interaction_data.csv.gz"):
        if l["Plant_rank"] == "SPECIES" and l["Pollinator_rank"] == "SPECIES" and l["Plant_unsure_id"] == "No" and l["Pollinator_unsure_id"] == "No":
            v = pollen.setdefault((l["Plant_accepted_name"], l["Pollinator_accepted_name"]), [l["Pollinator_order"], l["Pollinator_family"], 0, set()])
            v[2] += max(1, int(nombre(l["Interaction"]) or 1))
            v[3].add(l["Study_id"])
        else:
            incertains[tuple(l[c] or "" for c in champs)] += 1
    for c, n in incertains.items():
        ecarter("EUPOLL", "identification incertaine ou moins précise que l'espèce", dict(zip(champs, c)) | {"lignes": n})
    for (plante, insecte), (ordre, famille, obs, etudes) in pollen.items():
        if taxon := t("EUPOLL", plante, {"plante": plante, "insecte": insecte, "ordre": ordre, "famille": famille, "observations": obs, "etudes": sorted(etudes)}):
            ajouter((taxon, "fleur", insecte, "EUPOLL"), ("insecte", ordre, famille), obs, len(etudes))
    db.executemany("INSERT INTO relation_vivante VALUES(?,?,?,?,?,?,?,?,?)",
                   ((c[0], c[1], c[2], *v[0], v[1], v[2], c[3]) for c, v in cumul.items()))
    # Auxiliaires : seulement les ennemis d'insectes et d'acariens qui se nourrissent de plantes de la base.
    proies = {l[0] for l in db.execute("SELECT DISTINCT organisme FROM relation_vivante WHERE categorie IN ('consommation','hote','parasite') "
                                       "AND groupe IN ('insecte','acarien ou araignée')")}
    with gzip.open(AUXILIAIRES, "rt", encoding="utf-8", newline="") as f:
        lignes = []
        for l in csv.DictReader(f):
            if l["hote"] in proies and nom_valable(l["acteur"]):
                lignes.append((l["hote"], l["acteur"], l["categorie"], l["ordre"] or None, l["famille"] or None, int(l["observations"]), "GLOBI"))
            elif l["hote"] in proies:
                ecarter("GLOBI", "ennemi de ravageur sans nom exploitable", l)
    db.executemany("INSERT INTO auxiliaire VALUES(?,?,?,?,?,?,?)", lignes)
    return f"{len(cumul)} relations pour {len({c[0] for c in cumul})} plantes, {len(lignes)} ennemis de ravageurs"


# --- effets mesurés entre plantes -----------------------------------------

def signe(valeur, erreur):
    """Sens d'un effet d'après son intervalle de confiance à 95 %. None si l'incertitude est inconnue."""
    if erreur is None or erreur <= 0:
        return None
    return 0 if abs(valeur) <= 1.96 * erreur else 1 if valeur > 0 else -1


def effets(db, t):
    lignes, ecartes = [], Counter()

    def ajouter(source, acteur, cible, type_, mesure, valeur, sens, conditions, detail, reference):
        ligne = {"acteur": acteur, "cible": cible, "type": type_, "mesure": mesure, "valeur": valeur, "sens": sens,
                 "conditions": conditions, "detail": detail, "reference": reference}
        a = t(source, acteur, ligne)
        c = t(source, cible, ligne if a else None)
        if not a or not c:
            ecartes[source + " nom"] += 1
        elif a == c:
            ecartes[source + " même espèce"] += 1
            ecarter(source, "effet d'une espèce sur elle-même", ligne)
        else:
            lignes.append((a, c, type_, mesure, round(valeur, 4), sens, conditions, detail, reference, source))

    for l in lire_csv(BRUT / "allelopathie/donnees.csv", "latin-1"):
        v, e = nombre(l["eff_size"]), nombre(l["se"])
        if v is None:
            ecarter("ALLELO", "effet non chiffré", l)
            continue
        # « negative » = -1 : variable où une valeur haute est défavorable (durée de germination, par exemple).
        v *= int(l["negative"])
        trait = {"ger": "germination", "growth": "croissance", "fit": "reproduction"}[l["trait"]]
        ajouter("ALLELO", l["allelo_spp_nophylo"], l["test_spp_nophylo"], "allelopathie", "ln(traité/témoin)", v, signe(v, e),
                "champ" if l["exp_envi"] in ("Natural", "Semi-natural") else "laboratoire", f"{trait}, méthode {l['method']}",
                l["author"].replace("_", " "))

    for l in lire_csv(BRUT / "cultures-associees/base.csv", sep=";"):
        # La source nomme l'arachide « Apios americana » : erreur manifeste, l'observation est écartée.
        if "Apios americana" in l["Crop_1_Scientific_Name"] + l["Crop_2_Scientific_Name"]:
            ecartes["ASSOC nom d'arachide erroné"] += 1
            ecarter("ASSOC", "arachide nommée par erreur Apios americana", l)
            continue
        v = nombre(l["LER_tot"])
        v = nombre(l["LER_tot_calc"]) if v is None else v
        if v is None or v <= 0:
            ecartes["ASSOC sans LER"] += 1
            ecarter("ASSOC", "rendement relatif (LER) absent ou nul", l)
            continue
        parts = [nombre(l[a]) if nombre(l[a]) is not None else nombre(l[b]) for a, b in (("LER_crop1", "LER_crop_1_calc"), ("LER_crop2", "LER_crop_2_calc"))]
        detail = f"{l['Country']}" + (f", parts {parts[0]:g} et {parts[1]:g}" if None not in parts else "")
        ajouter("ASSOC", l["Crop_1_Scientific_Name"], l["Crop_2_Scientific_Name"], "culture_associee", "LER", v, None,
                "serre" if l["Greenhouse"].lower() == "yes" else "champ", detail, f"{l['Authors'].split(',')[0].title()} {l['Year_of_publication']}, {l['DOI']}")

    for l in lire_zip(BRUT / "competition/datapluscode.zip", "CompetitionRegressionData071517.csv", "latin-1"):
        v, e = nombre(l["competition coefficient"]), nombre(l["standard error of coefficient"])
        if v is None:
            ecarter("CONC39", "coefficient non chiffré", l)
            continue
        negatif_nuit = l["Negative coefs mean competition"].strip().lower()
        if negatif_nuit not in ("yes", "no"):
            ecartes["CONC39 sens inconnu"] += 1
            ecarter("CONC39", "sens du coefficient non précisé par la source", l)
            continue
        v = v if negatif_nuit == "yes" else -v
        lieu = l["Greenhouse or field experiment"].strip().lower()
        ajouter("CONC39", l["Comp.Species"], l["Focal.Species"], "concurrence", "coefficient (unité propre à l'étude)", v, signe(v, e),
                "champ" if lieu.startswith("field") else "serre" if lieu.startswith("green") else "non precise",
                f"{l['Response variable']}", f"{l['First Author']} {l['Year']}")

    for l in lire_csv(BRUT / "competition/Data_PlantInteractionNetworks.csv", "latin-1"):
        especes = [e.strip() for e in l["Species"].split(",")]
        lieu = {"Field": "champ", "Garden": "champ", "Greenhouse": "serre"}.get(l["ExperimentClass"], "non precise")
        for colonne, mesure in (("NetworkTrueCtrl", "RII, par rapport à la plante seule"), ("NetworkMonoCtrl", "RII, par rapport à sa propre espèce")):
            valeurs = l[colonne].split(",")
            if len(valeurs) != len(especes) ** 2:
                if l[colonne] not in ("", "NA"):
                    ecarter("RESEAUX", "tableau incomplet : une valeur par couple attendue", l | {"colonne": colonne})
                continue
            for k, texte in enumerate(valeurs):
                cible, acteur = divmod(k, len(especes))
                if (v := nombre(texte)) is not None and cible != acteur:
                    ajouter("RESEAUX", especes[acteur], especes[cible], "concurrence", mesure, v, None, lieu, l["PlantPerformanceMetric"], l["Study"])

    pots = defaultdict(list)
    for l in lire_csv(BRUT / "competition/SheppardBrendelNeoBiota_Experimentaldata.csv", "latin-1"):
        if (v := nombre(l["tar.bio.total"])) and v > 0:
            pots[(l["target.id"], l["competitor.id"], l["soil"])].append(math.log(v))
    for (cible, acteur, sol), v in pots.items():
        seul = pots.get((cible, "single", sol))
        if acteur == "single":
            continue  # témoin, utilisé comme référence
        if acteur == "intra" or not seul or len(v) < 2 or len(seul) < 2:
            ecarter("ASTER", "concurrence au sein de la même espèce" if acteur == "intra" else "moins de deux pots à comparer",
                    {"cible": cible, "acteur": acteur, "sol": sol, "ln_biomasse": [round(x, 4) for x in v]})
            continue
        moyenne = [sum(x) / len(x) for x in (v, seul)]
        variance = [sum((y - mo) ** 2 for y in x) / (len(x) - 1) / len(x) for x, mo in zip((v, seul), moyenne)]
        effet = moyenne[0] - moyenne[1]
        ajouter("ASTER", acteur.replace(".", " "), cible.replace(".", " "), "concurrence", "ln(avec/seule)", effet, signe(effet, math.sqrt(sum(variance))),
                "champ", f"biomasse en pot, sol {'pauvre' if sol == 'type1' else 'riche'}, {len(v)} pots", "Sheppard et Brendel 2021")

    entete, *feuille = p.lire_feuilles(BRUT / "retroaction-sol/tableau-s1.xlsx", {"Data"})["Data"]
    for l in feuille:
        a, b = (l[c].replace("_", " ").capitalize() for c in "EG")
        lieu = {"lab": "laboratoire", "field": "champ"}.get(l.get("S", "").lower(), "non precise")
        for cible, acteur, (chez, ses, _), (chez_soi, se0, _) in ((a, b, "XYZ", "UVW"), (b, a, ("AD", "AE", "AF"), ("AA", "AB", "AC"))):
            v, e, v0, e0 = (nombre(l.get(c)) for c in (chez, ses, chez_soi, se0))
            if not v or not v0 or v <= 0 or v0 <= 0:
                ecarter("PSF", "croissance absente ou nulle dans l'un des deux sols", avec_titres(entete, l) | {"cible": cible, "acteur": acteur})
                continue
            erreur = math.sqrt((e / v) ** 2 + (e0 / v0) ** 2) if e and e0 else None
            effet = math.log(v / v0)
            ajouter("PSF", acteur, cible, "sol", "ln(sol de l'autre/son propre sol)", effet, signe(effet, erreur), lieu,
                    "croissance dans un sol occupé avant par l'autre plante", f"étude {l['C']} de la méta-analyse")

    nord = defaultdict(dict)
    for l in p.lire_feuilles(BRUT / "competition/Data_Duarte_Oikos_2020.xlsx", {"Net"})["Net"][1:]:
        if (v := nombre(l.get("E"))) is not None:
            nord[(l["A"], l["C"])][l["B"]] = v
    cumul = defaultdict(list)
    for (_, recrue), v in nord.items():
        for abri, densite in v.items():
            if abri != "Open" and densite + v.get("Open", 0) > 0 and "Open" in v:
                cumul[(abri, recrue)].append((densite - v["Open"]) / (densite + v["Open"]))
    for (abri, recrue), v in cumul.items():
        ajouter("DUARTE", abri, recrue, "recrutement", "RII, jeunes plants sous abri ou à découvert", sum(v) / len(v), None, "champ",
                f"{len(v)} parcelle(s), Andes du Chili", "Duarte et al. 2020")
    db.executemany("INSERT INTO effet(acteur_id,cible_id,type,mesure,valeur,sens,conditions,detail,reference,source_id) VALUES(?,?,?,?,?,?,?,?,?,?)", lignes)
    print("   effets par source :", dict(Counter(l[-1] for l in lignes)), "· écartés :", dict(ecartes))
    return f"{len(lignes)} effets mesurés, {len({tuple(sorted(l[:2])) for l in lignes})} couples de plantes"


TOUTES = (taxref, wcvp, envahissantes, groot, nodulation, fungalroot, mycodb, eive, perturbations, austraits, ecocrop,
          permapeople, bien, wcfp, chimie, relations, effets)


def charger(db, index):
    db.executemany("INSERT INTO source VALUES(?,?,?,?,?,'2026-12-12')", ((i, *d) for i, d in DESCRIPTION.items()))
    t = Rattacheur(db, index)
    for f in TOUTES:
        print(f"{f.__name__} : {f(db, t)}", flush=True)
