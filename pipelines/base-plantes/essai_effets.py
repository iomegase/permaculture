#!/usr/bin/env python3
"""Essai sur une COPIE de la base : effet et niveau de preuve de chaque relation vivante. La base actuelle n'est jamais modifiée.

  python3 essai_effets.py construire   relit GloBI (quelques minutes) et écrit database/plantes.essai.sqlite
  python3 essai_effets.py comparer     associations proposées par la base actuelle et par la copie

Effet : nuisible, bénéfique, neutre ou inconnu. « inconnu » par défaut : aucun organisme n'est jugé sur son seul genre.
"""
import csv
import gzip
import shutil
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

import conseil
import extraire_globi as g
import plantes as p
import sources
import valider

COPIE = p.RACINE / "database/plantes.essai.sqlite"

# Du plus fort au plus faible. Une relation garde la meilleure preuve trouvée, et la liste complète.
PREUVES = ("essai", "observation", "compilation", "ADN", "texte lu par une IA")
ETUDES = {
    "ADN": {"globalbioticinteractions/globalfungi", "globalbioticinteractions/globalamfungi", "globalbioticinteractions/maarjam",
            "globalbioticinteractions/maps", "globalbioticinteractions/unite"},
    "essai": {"globalbioticinteractions/mycodb", "mdrishti/pushPullIntxn", "PHI-base/data"},
    "texte lu par une IA": {"fkeck/gpt_interactions"},
    "observation": {"globalbioticinteractions/inaturalist", "globalbioticinteractions/mycoportal", "globalbioticinteractions/dopi",
                    "globalbioticinteractions/ysu-bc", "globalbioticinteractions/bold", "JoseBSL/EuPPollNet", "ibartomeus/CropPol"},
}
NIVEAU = {etude: niveau for niveau, etudes in ETUDES.items() for etude in etudes}
OBSERVE = ("observation", "specimen", "exsiccati", "transect", "materialsample", "material_sample")


def preuve(etude, support):
    """Niveau de preuve d'une ligne GloBI. Sans précision de la source : « compilation » (liste tirée de publications)."""
    if etude in NIVEAU:
        return NIVEAU[etude]
    return "observation" if any(m in support.lower() for m in OBSERVE) else "compilation"


def effet(categorie, types, ordre, preuves, butine):
    """Effet sur la plante. Ne conclut que si la relation elle-même dit l'effet, et si la preuve ne se limite pas à l'ADN ou à une IA."""
    if set(preuves) <= {"ADN", "texte lu par une IA"}:
        return "inconnu"
    if categorie in ("maladie", "tue"):
        return "nuisible"
    if categorie == "parasite":
        # Presque tous les Hyménoptères notés ici sont des guêpes parasites d'insectes, pas de la plante.
        return "inconnu" if ordre == "Hymenoptera" else "nuisible"
    if categorie == "consommation":
        return "inconnu" if butine else "nuisible"  # même animal vu sur les fleurs de la même plante : nectar, pollen ou dégâts ?
    if categorie in ("pollinisation", "dispersion", "mycorhize"):
        return "bénéfique"
    if categorie == "symbiose":
        return "bénéfique" if "mutualistOf" in types else "neutre" if types == {"commensalistOf"} else "inconnu"
    return "inconnu"


def relire_globi():
    """{(plante, catégorie, organisme): [preuves, types, observations, études, classification]}, avec les mêmes règles que extraire_globi.py."""
    r = {}
    csv.field_size_limit(10**9)
    with gzip.open(g.ENTREE, "rt", encoding="utf-8", errors="replace", newline="") as f:
        lecteur = g.lecteur_de(f)
        tete = next(lecteur)
        col = {c: i for i, c in enumerate(tete)}
        src, cib = ([col[cote + c] for c in g.CHAMPS] for cote in ("sourceTaxon", "targetTaxon"))
        relation, argument, etude, citation, support = (col[c] for c in ("interactionTypeName", "argumentTypeId", "sourceNamespace", "sourceCitation", "sourceBasisOfRecordName"))
        for l in lecteur:
            if len(l) != len(tete) or l[relation] not in g.RELATIONS or "refute" in l[argument]:
                continue
            type_ = l[relation]
            categorie, source_agit = g.RELATIONS[type_]
            acteur, hote = (src, cib) if source_agit else (cib, src)
            if categorie == "symbiose" and l[hote[1]] not in g.REGNE_VEGETAL and l[acteur[1]] in g.REGNE_VEGETAL:
                # Relation réciproque notée depuis la plante. « symbiontOf » vient surtout d'ADN : on ne retient que la présence.
                acteur, hote = hote, acteur
                categorie = "presence" if type_ == "symbiontOf" else categorie
            if l[hote[1]] not in g.REGNE_VEGETAL or not g.acteur_plausible(categorie, l[acteur[1]]):
                continue
            nom_a, nom_h = l[acteur[0]] or l[acteur[5]], l[hote[0]] or l[hote[5]]
            if not nom_a or not nom_h or nom_a == nom_h or not sources.nom_valable(nom_a):
                continue
            v = r.setdefault((nom_h, categorie, nom_a), [set(), set(), 0, set(), None])
            v[0].add(preuve(l[etude], l[support]))
            v[1].add(type_)
            v[2] += 1
            v[3].add(hash(l[citation]))
            v[4] = tuple(l[i] for i in acteur[1:5])
    return r


def construire():
    print("Lecture de GloBI…", flush=True)
    lues = relire_globi()
    memoire = sqlite3.connect(":memory:")
    memoire.executescript((p.RACINE / "database/schema.sql").read_text(encoding="utf-8"))
    memoire.executescript((p.ICI / "complements.sql").read_text(encoding="utf-8"))
    memoire.execute("PRAGMA foreign_keys=OFF")
    index = p.charger_wfo(memoire)
    p.charger_kew(index)
    t = sources.Rattacheur(memoire, index)
    cumul = {}
    for (plante, categorie, organisme), (preuves, types, obs, etudes, taxo) in lues.items():
        if taxon := t("GLOBI", plante):
            v = cumul.setdefault((taxon, categorie, organisme), [set(), set(), 0, 0, taxo])
            v[0] |= preuves
            v[1] |= types
            v[2] += obs
            v[3] = max(v[3], len(etudes))
    del lues
    temporaire = COPIE.with_suffix(".tmp")
    shutil.copyfile(p.BASE, temporaire)
    db = sqlite3.connect(temporaire)
    for c in ("effet TEXT NOT NULL DEFAULT 'inconnu'", "preuve TEXT", "preuves TEXT"):
        db.execute(f"ALTER TABLE relation_vivante ADD COLUMN {c}")
    butineurs = set(db.execute("SELECT taxon_id, organisme FROM relation_vivante WHERE categorie IN ('fleur','pollinisation')"))
    maj, sans = [], 0
    for taxon, categorie, organisme, ordre, source in db.execute("SELECT taxon_id, categorie, organisme, ordre, source_id FROM relation_vivante").fetchall():
        v = ({"observation"}, set()) if source == "EUPOLL" else cumul.get((taxon, categorie, organisme))
        if not v:
            sans += 1
            continue
        tri = sorted(v[0], key=PREUVES.index)
        maj.append((effet(categorie, v[1], ordre, tri, (taxon, organisme) in butineurs), tri[0], ", ".join(tri), taxon, categorie, organisme, source))
    db.executemany("UPDATE relation_vivante SET effet=?, preuve=?, preuves=? WHERE taxon_id=? AND categorie=? AND organisme=? AND source_id=?", maj)
    nouvelles = []
    connues = {l[:3] for l in db.execute("SELECT taxon_id, categorie, organisme FROM relation_vivante WHERE source_id='GLOBI'")}
    for (taxon, categorie, organisme), (preuves, types, obs, etudes, (regne, classe, ordre, famille)) in cumul.items():
        if (taxon, categorie, organisme) not in connues and categorie in ("presence", "symbiose"):
            tri = sorted(preuves, key=PREUVES.index)
            nouvelles.append((taxon, categorie, organisme, sources.groupe(regne, classe), ordre or None, famille or None, obs, etudes, "GLOBI",
                              effet(categorie, types, ordre, tri, False), tri[0], ", ".join(tri)))
    db.executemany("INSERT INTO relation_vivante VALUES(?,?,?,?,?,?,?,?,?,?,?,?)", nouvelles)
    db.commit()
    db.close()
    temporaire.replace(COPIE)
    print(f"Copie écrite : {COPIE.relative_to(p.RACINE)} · {len(maj)} relations qualifiées, {sans} sans détail retrouvé, {len(nouvelles)} ajoutées")


# Seuls ces organismes comptent comme ravageurs communs dans la copie.
NUISIBLES_ESSAI = ("effet='nuisible' AND categorie IN ('consommation','maladie','parasite') AND "
                   "groupe IN ('insecte','champignon','virus','bactérie','acarien ou araignée')")
LEGUMES = ("Solanum lycopersicum", "Zea mays", "Daucus carota", "Brassica oleracea", "Phaseolus vulgaris", "Allium cepa", "Solanum tuberosum", "Cucumis sativus",
           "Lactuca sativa", "Pisum sativum", "Fragaria × ananassa", "Capsicum annuum", "Beta vulgaris", "Vicia faba", "Allium sativum", "Cucurbita pepo",
           "Malus domestica", "Prunus persica", "Vitis vinifera", "Juglans regia")


def pistes(base, nuisibles):
    p.BASE, conseil.NUISIBLES = base, nuisibles
    db = p.ouvrir()
    r = {}
    for nom in LEGUMES:
        t = p.trouver(db, nom)
        c = conseil.ravageurs_communs(db, t)
        connus = conseil.preuves(db, t)
        exclues = {e["autre"] for e in connus if e["conditions"] in ("champ", "serre") and e["direction"] != "exercé" and e["verdict"]}
        liste, pourquoi = conseil.calculer_pistes(db, t, False, c, exclues)
        r[nom] = ([x[1] for x in liste], len(conseil.ravageurs(db, t)), pourquoi)
    noms = conseil.noms_fr(db, {x for v in r.values() for x in v[0][:15]})
    print(f"\n=== {base.name}")
    n = db.execute(f"SELECT count(*) FROM (SELECT 1 FROM relation_vivante WHERE {nuisibles} GROUP BY taxon_id HAVING count(DISTINCT organisme)>=?)", (conseil.MIN_RAVAGEURS,)).fetchone()[0]
    print(f"{n} plantes assez connues pour comparer leurs ravageurs")
    valider.main()
    complets = {x: conseil.nom_complet(db, x, noms) for v in r.values() for x in v[0][:15]}
    return r, complets


def comparer():
    actuelle, noms1 = pistes(p.BASE, conseil.NUISIBLES)
    essai, noms2 = pistes(COPIE, NUISIBLES_ESSAI)
    noms = noms1 | noms2
    print("\nPistes calculées, 15 premières de chaque liste")
    for nom in LEGUMES:
        (a, na, pa), (b, nb, pb) = actuelle[nom], essai[nom]
        print(f"\n{nom} : {na} → {nb} nuisibles connus ; {len(a)} → {len(b)} pistes ; {len(set(a[:15]) & set(b[:15]))}/15 en commun" + (f" ; {pb}" if pb else ""))
        print("  sortent : " + (", ".join(noms[x] for x in a[:15] if x not in b[:15]) or "-"))
        print("  entrent : " + (", ".join(noms[x] for x in b[:15] if x not in a[:15]) or "-"))


if __name__ == "__main__":
    {"construire": construire, "comparer": comparer}[sys.argv[1] if len(sys.argv) > 1 else "comparer"]()
