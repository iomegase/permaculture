#!/usr/bin/env python3
"""Essai sur une COPIE de la base : GloBI de décembre 2026, en plus de celui de septembre. La base principale n'est jamais ouverte en écriture.

  python3 essai_globi.py ajouter             relit GloBI (une dizaine de minutes) et complète database/plantes.essai.sqlite
  python3 essai_globi.py retirer             rend à la copie son GloBI de septembre

Aucune relation de septembre n'est supprimée :
  source GLOBI       relations de septembre. « observations_decembre » est vide si décembre ne les contient plus
  source GLOBI-DEC   relations absentes de septembre
Une relation présente dans les deux extractions n'est écrite qu'une fois et ses observations ne sont jamais additionnées.
Les effets et les preuves sont recalculés avec les règles de « essai_effets.py » ; les anciens sont gardés dans « globi_avant ».
"""
import csv
import gzip
import sys
from collections import Counter

import ecarts
import essai_effets as e
import essai_pladias
import extraire_globi as g
import plantes as p
import sources

ENTREE = p.RACINE / "data/raw/globi/interactions-2026-12.tsv.gz"
AUXILIAIRES = p.RACINE / "database/plantes.auxiliaires-decembre.csv.gz"
SOURCE = "GLOBI-DEC"
PROIES = ("SELECT DISTINCT organisme FROM relation_vivante WHERE categorie IN ('consommation','hote','parasite') "
          "AND groupe IN ('insecte','acarien ou araignée')")


def effet_commun(categorie, ancien, types, ordre, preuves, butine):
    """Effet d'une relation vue en septembre et en décembre. La base ne garde pas les types de septembre, seulement l'effet déjà conclu."""
    nouveau = e.effet(categorie, types, ordre, preuves, butine)
    if categorie != "symbiose":
        return nouveau
    return "bénéfique" if "bénéfique" in (ancien, nouveau) else nouveau if ancien == nouveau else "inconnu"


def regrouper(lues, t):
    """{(taxon, catégorie, organisme): [preuves, types, observations, études, classification]}, comme « essai_effets.construire »."""
    cumul = {}
    for (plante, categorie, organisme), (preuves, types, obs, etudes, taxo) in lues.items():
        if taxon := t(SOURCE, plante, {"plante": plante, "categorie": categorie, "organisme": organisme, "observations": obs}):
            v = cumul.setdefault((taxon, categorie, organisme), [set(), set(), 0, 0, taxo])
            v[0] |= preuves
            v[1] |= types
            v[2] += obs
            v[3] = max(v[3], len(etudes))
    return cumul


def retirer(db):
    """Remet l'état de septembre. Sans effet si décembre n'a jamais été ajouté."""
    if db.execute("SELECT 1 FROM sqlite_master WHERE name='globi_avant'").fetchone():
        db.execute("DELETE FROM relation_vivante WHERE source_id=?", (SOURCE,))
        db.execute("DELETE FROM auxiliaire WHERE source_id=?", (SOURCE,))
        db.execute(f"DELETE FROM auxiliaire WHERE proie NOT IN ({PROIES})")
        db.execute("""UPDATE relation_vivante AS r SET effet=a.effet, preuve=a.preuve, preuves=a.preuves FROM globi_avant a
                      WHERE a.taxon_id=r.taxon_id AND a.categorie=r.categorie AND a.organisme=r.organisme AND a.source_id=r.source_id""")
        db.execute("DROP TABLE globi_avant")
        db.execute("ALTER TABLE relation_vivante DROP COLUMN observations_decembre")
        db.execute("ALTER TABLE auxiliaire DROP COLUMN observations_decembre")
    db.execute("DELETE FROM nom_non_rattache WHERE source_id=?", (SOURCE,))
    db.execute("DELETE FROM source WHERE id=?", (SOURCE,))


def declarer(db):
    """À faire avant de rattacher les noms : les noms refusés citent la source."""
    db.execute("INSERT INTO source VALUES(?,'Global Biotic Interactions, extraction de décembre 2026','https://www.globalbioticinteractions.org','CC0, citer les études d''origine','2026-12','2026-12-13')", (SOURCE,))


def completer(db, cumul):
    """Ajoute les relations nouvelles, date les anciennes et recalcule les effets."""
    db.execute("ALTER TABLE relation_vivante ADD COLUMN observations_decembre INTEGER")
    db.execute("ALTER TABLE auxiliaire ADD COLUMN observations_decembre INTEGER")
    db.execute("""CREATE TABLE globi_avant(taxon_id TEXT, categorie TEXT, organisme TEXT, source_id TEXT, effet TEXT, preuve TEXT, preuves TEXT,
                  PRIMARY KEY(taxon_id,categorie,organisme,source_id)) WITHOUT ROWID""")
    anciennes = db.execute("SELECT taxon_id, categorie, organisme, ordre, effet, preuve, preuves FROM relation_vivante WHERE source_id='GLOBI'").fetchall()
    butineurs = set(db.execute("SELECT taxon_id, organisme FROM relation_vivante WHERE categorie IN ('fleur','pollinisation')"))
    nouveaux_butineurs = {(c[0], c[2]) for c in cumul if c[1] in ("fleur", "pollinisation")} - butineurs
    butineurs |= nouveaux_butineurs
    dates, avant, apres, changes, connues = [], [], [], Counter(), set()
    for taxon, categorie, organisme, ordre, effet, preuve, preuves in anciennes:
        cle = (taxon, categorie, organisme)
        connues.add(cle)
        v = cumul.get(cle)
        if v:
            dates.append((v[2], *cle))
            tri = sorted(v[0] | set((preuves or "").split(", ")) - {""}, key=e.PREUVES.index)
            nouvel_effet = effet_commun(categorie, effet, v[1], ordre or v[4][2], tri, (taxon, organisme) in butineurs)
        elif categorie == "consommation" and effet == "nuisible" and (taxon, organisme) in nouveaux_butineurs:
            tri, nouvel_effet = preuves.split(", "), "inconnu"  # décembre l'a vu sur les fleurs de la même plante
        else:
            continue
        if (nouvel_effet, ", ".join(tri)) != (effet, preuves):
            avant.append((*cle, "GLOBI", effet, preuve, preuves))
            apres.append((nouvel_effet, tri[0], ", ".join(tri), *cle))
            changes[(effet, nouvel_effet)] += effet != nouvel_effet
    ou = "WHERE taxon_id=? AND categorie=? AND organisme=? AND source_id='GLOBI'"
    db.executemany(f"UPDATE relation_vivante SET observations_decembre=? {ou}", dates)
    db.executemany("INSERT INTO globi_avant VALUES(?,?,?,?,?,?,?)", avant)
    db.executemany(f"UPDATE relation_vivante SET effet=?, preuve=?, preuves=? {ou}", apres)
    nouvelles = []
    for cle, (preuves, types, obs, etudes, (regne, classe, ordre, famille)) in cumul.items():
        if cle not in connues:
            tri = sorted(preuves, key=e.PREUVES.index)
            nouvelles.append((*cle, sources.groupe(regne, classe), ordre or None, famille or None, obs, etudes, SOURCE,
                              e.effet(cle[1], types, ordre, tri, (cle[0], cle[2]) in butineurs), tri[0], ", ".join(tri), obs))
    db.executemany("INSERT INTO relation_vivante VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)", nouvelles)
    return {"de septembre": len(anciennes), "retrouvées en décembre": len(dates), "absentes de décembre": len(anciennes) - len(dates),
            "nouvelles": len(nouvelles), "effets changés": {f"{a} → {b}": n for (a, b), n in changes.items() if n}}


def completer_auxiliaires(db, lignes_septembre, lignes_decembre):
    """Ennemis des ravageurs. Une proie devenue connue grâce à décembre reçoit aussi ses ennemis de septembre."""
    proies = {l[0] for l in db.execute(PROIES)}
    connus = {l[:3] for l in db.execute("SELECT proie, organisme, categorie FROM auxiliaire")}
    n = Counter()
    for source, lignes in (("GLOBI", lignes_septembre), (SOURCE, lignes_decembre)):
        for l in lignes:
            if l["hote"] not in proies or not sources.nom_valable(l["acteur"]):
                continue
            cle, obs = (l["hote"], l["acteur"], l["categorie"]), int(l["observations"])
            if cle not in connus:
                connus.add(cle)
                db.execute("INSERT INTO auxiliaire VALUES(?,?,?,?,?,?,?,?)", (*cle, l["ordre"] or None, l["famille"] or None, obs, source, obs if source == SOURCE else None))
                n["ajoutés depuis " + ("décembre" if source == SOURCE else "septembre")] += 1
            elif source == SOURCE:
                n["retrouvés"] += db.execute("UPDATE auxiliaire SET observations_decembre=? WHERE proie=? AND organisme=? AND categorie=?", (obs, *cle)).rowcount
    return dict(n)


def lignes(chemin):
    with gzip.open(chemin, "rt", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f)


def ajouter():
    g.ENTREE = ENTREE
    if not AUXILIAIRES.exists():
        ecarts.DOSSIER = e.COPIE.with_name("plantes.essai.ecartees")
        g.PLANTES, g.PREDATEURS = p.RACINE / "database/plantes.globi-decembre.csv.gz", AUXILIAIRES
        g.main("GLOBI-DEC-extraction")
    print("Lecture des preuves…", flush=True)
    lues = e.relire_globi()
    db, temporaire, t = essai_pladias.ouvrir_copie()
    retirer(db)
    declarer(db)
    cumul = regrouper(lues, t)
    del lues
    print("Relations :", completer(db, cumul))
    print("Ennemis des ravageurs :", completer_auxiliaires(db, lignes(sources.AUXILIAIRES), lignes(AUXILIAIRES)))
    essai_pladias.fermer_copie(db, temporaire)


def enlever():
    db, temporaire, _ = essai_pladias.ouvrir_copie()
    retirer(db)
    essai_pladias.fermer_copie(db, temporaire)


if __name__ == "__main__":
    if sys.argv[1:] not in (["ajouter"], ["retirer"]):
        sys.exit(__doc__)
    {"ajouter": ajouter, "retirer": enlever}[sys.argv[1]]()
