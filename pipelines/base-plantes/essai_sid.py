#!/usr/bin/env python3
"""Essai sur une COPIE de la base : SID, données sur les graines (SER et Kew). La base principale n'est jamais ouverte en écriture.

  python3 essai_sid.py ajouter        ajoute ou remplace SID dans database/plantes.essai.sqlite

La fiche s'affiche avec « essai_sources.py fiche ». Préfixe SID_ : aucun calcul d'association ne lit ces caractères.
"""
import re
import sqlite3
import statistics
import sys
import tempfile
import zipfile
from collections import Counter, defaultdict

import ecarts
import essai_pladias as e
import plantes as p
import sources
from essai_sources import resumer

ARCHIVE = p.RACINE / "data/raw/ser-sid/SER-SID.zip"
TRAITS = {
    "SID_MASSE": ("Masse d'une graine", "mg", "Médiane des lots, puis étendue. Graine, akène ou caryopse ; fruits et graines incomplètes écartés"),
    "SID_GERMINATION": ("Germination en laboratoire, essais réussis seulement", None, "SID ne contient aucun essai sous 50 % : seules les réussites y figurent. Surtout sur gélose : ce qui est possible, pas le résultat attendu au jardin"),
    "SID_STOCKAGE": ("Conservation des graines", None, "Réaction au séchage et au froid. Ne dit pas combien de temps la graine survit dans le sol"),
    "SID_SOL": ("Réserve de graines dans le sol", None, "D'après Thompson et al. 1997, dont les essais sont aussi dans LEDA : ce n'est pas une seconde preuve"),
    "SID_HUILE": ("Huile des graines", "%", "Médiane, puis étendue. Humidité des graines rarement précisée"),
    "SID_PROTEINES": ("Protéines des graines", "%", "Médiane, puis étendue. Humidité des graines rarement précisée"),
    "SID_DISPERSION": ("Dispersion des graines", None, "« Supposé » : déduit de la forme de la graine, sans observation"),
}
GRAINES = {"Seed", "Seed+pericarp", "Germinule", "Caryopsis", "Achene", "Cypsela", "Nutlet", "Nut", "Seed+ovary tissues (e.g. achene)", "Seed cleaned of pulp",
           "Seed excluding 'dispersal structures'", "Seed excluding wings", "Seed excluding pappus"}
STOCKAGE = {"Orthodox": "supporte le séchage et le froid", "Orthodox p": "supporte probablement le séchage et le froid", "Orthodox?": "supporte peut-être le séchage et le froid",
            "Intermediate": "supporte mal le séchage ou le froid", "Intermediate?": "supporte peut-être mal le séchage ou le froid",
            "Recalcitrant": "MEURT EN SÉCHANT : à semer fraîche", "Recalcitrant?": "meurt peut-être en séchant : plutôt à semer fraîche", "Uncertain": "réaction au séchage incertaine"}
AGENTS = {"animal": "animaux", "wind": "vent", "water": "eau", "unassisted": "sans aide", "methods originating from parent plant or diaspore": "par elle-même",
          "methods originating from parent plant": "par elle-même", "dispersal prevented": "dispersion empêchée", "vegetative growth": "croissance végétative"}
MIN_GRAINES, REUSSITE = 10, 75   # essais d'au moins 10 graines ; réussite à partir de 75 %


def nom_sid(nom):
    """« Aa bbb subsp. ccc var. ddd » devient « Aa bbb var. ddd ». Tout reste inattendu fait refuser le nom."""
    return e.nom_utilisable(re.sub(r" subsp\. [a-zë-]+(?= (var|f)\. )", "", " ".join(nom.split())))


def sol(texte):
    """Durée de survie dans le sol écrite dans les notes de conservation, ou None."""
    m = re.search(r"(transient|short-term persistent|long-term persistent) soil seed bank", texte or "")
    if not m:
        return None
    r = {"transient": "passagère, moins d'un an", "short-term persistent": "moyenne, 1 à 5 ans", "long-term persistent": "longue, plus de 5 ans"}[m[1]]
    if age := re.search(r"maximum longevity ?(>|<)? ?(\d+)", texte):
        r += f", record {'de plus de ' if age[1] == '>' else 'de moins de ' if age[1] == '<' else ''}{age[2]} ans"
    return r


def agents(texte):
    texte = texte.removeprefix("Combination: ").lower()
    mots = re.split(r"\+| and/or ", texte)
    return [AGENTS[m.strip().rstrip("?")] + (" (incertain)" if m.endswith("?") else "") for m in mots]


def germination(essais):
    """essais : (pourcentage, température, entaillée ou traitée ?)"""
    r = f"médiane {statistics.median(x[0] for x in essais):.0f} % sur {len(essais)} essai{'s' if len(essais) > 1 else ''}"
    bons = [x for x in essais if x[0] >= REUSSITE]
    if bons:
        temperatures = Counter(x[1] for x in bons if x[1])
        r += f" ; {REUSSITE} % ou plus à " + ", ".join(f"{t} ({n})" for t, n in temperatures.most_common(5)) if temperatures else ""
        if traites := sum(x[2] for x in bons):
            r += f" ; graine entaillée, décortiquée ou traitée dans {traites} de ces {len(bons)} essais"
    return r


def lire():
    ecarts.DOSSIER = e.COPIE.with_name("plantes.essai.ecartees")
    with tempfile.TemporaryDirectory() as dossier, zipfile.ZipFile(ARCHIVE) as z:
        chemin = z.extract("SER-SID/sid.sqlite", dossier)
        db = sqlite3.connect(f"file:{chemin}?mode=ro", uri=True)
        db.row_factory = sqlite3.Row
        refuses = []
        noms, auteurs = {}, defaultdict(set)
        for l in db.execute("SELECT int_id, nom_sid, authority, infraspecies_authority FROM species"):
            nom = " ".join(l["nom_sid"].split())
            noms[l["int_id"]] = nom
            if a := p.normaliser_auteur((l["infraspecies_authority"] or "").strip() or l["authority"]):
                auteurs[nom].add(a)
        homonymes = {n for n, a in auteurs.items() if len(a) > 1}

        def lignes(table, champs):
            for l in db.execute(f"SELECT species_id, {champs} FROM {table}"):
                nom = noms[l["species_id"]]
                if nom in homonymes:
                    refuses.append(("même nom, auteurs différents", {"table": table, "nom": nom, **dict(l)}))
                else:
                    yield nom, l

        masse, germe, huile, proteines, modes = (defaultdict(list) for _ in range(5))
        stock, terre = defaultdict(dict), defaultdict(dict)
        for nom, l in lignes("seed_weights", "thousandseedweight AS v, material_weighed AS m"):
            v = sources.nombre(l["v"])
            if not v or v <= 0 or l["m"] not in GRAINES:
                refuses.append(("masse nulle ou absente" if l["m"] in GRAINES else "fruit, enveloppe ou graine incomplète", {"nom": nom, "masse_g_pour_1000": l["v"], "materiel": l["m"]}))
            else:
                masse[nom].append(v)   # g pour 1 000 graines = mg par graine
        for nom, l in lignes("germination", "percent_germ AS v, sample_size AS n, temperature AS t, presow_treatment AS avant, medium AS milieu, notes"):
            v, n = sources.nombre(l["v"]), sources.nombre(l["n"])
            if v is None or not n or n < MIN_GRAINES or l["notes"] == "test_grm_upload":
                refuses.append(("ligne de test" if l["notes"] == "test_grm_upload" else "essai de moins de 10 graines ou effectif inconnu", {"nom": nom, "pourcentage": l["v"], "graines": l["n"], "temperature": l["t"]}))
            else:
                germe[nom].append((v, re.sub(r" \(Therm.*", "", l["t"] or ""), bool((l["avant"] or "").strip()) or "with" in (l["milieu"] or "")))
        for table, colonne, cible in (("oil_content", "oil_content", huile), ("protein_content", "protein_content", proteines)):
            for nom, l in lignes(table, f"{colonne} AS v"):
                v = sources.nombre(l["v"])
                if v is None or not 0 <= v <= 100:
                    refuses.append(("pourcentage impossible ou absent", {"table": table, "nom": nom, "valeur": l["v"]}))
                else:
                    cible[nom].append(v)
        for nom, l in lignes("storage_behaviour", "storage_behaviour AS s, storage_conditions AS c"):
            stock[nom][STOCKAGE[l["s"].strip("`")]] = True
            if texte := sol(l["c"]):
                terre[nom][texte] = True
        for nom, l in lignes("dispersal", "dispersal_agents AS a, method AS m"):
            if l["a"]:
                modes[nom] += [x + (" (supposé)" if (l["m"] or "").startswith("Assumption") else "") for x in agents(l["a"])]
        db.close()
    d = {"SID_MASSE": {n: resumer(v, "mg") for n, v in masse.items()}, "SID_HUILE": {n: resumer(v, "%") for n, v in huile.items()},
         "SID_PROTEINES": {n: resumer(v, "%") for n, v in proteines.items()},
         "SID_GERMINATION": {n: (germination(v), min(x[0] for x in v), max(x[0] for x in v)) for n, v in germe.items()}}
    for trait, v in (("SID_STOCKAGE", stock), ("SID_SOL", terre)):
        d[trait] = {n: (" ; ".join(x), None, None) for n, x in v.items()}
    d["SID_DISPERSION"] = {n: (", ".join(dict.fromkeys(v)), None, None) for n, v in modes.items()}
    return d, refuses


def ajouter():
    donnees, refuses = lire()
    db, temporaire, t = e.ouvrir_copie()
    e.retirer(db, "SID", "SID_")
    db.execute("INSERT INTO source VALUES('SID','Seed Information Database, Society for Ecological Restoration et Royal Botanic Gardens, Kew','https://ser-sid.org',"
               "'Aucune licence de redistribution confirmée : usage local, demander à SER avant toute publication','export du 2026-12-13','2026-12-13')")
    for raison, ligne in refuses:
        ecarts.ecarter("SID", raison, ligne)
    e.ecrire(db, t, "SID", donnees, TRAITS, nom_sid)
    e.fermer_copie(db, temporaire)


if __name__ == "__main__":
    ajouter() if sys.argv[1:] == ["ajouter"] else sys.exit(__doc__)
