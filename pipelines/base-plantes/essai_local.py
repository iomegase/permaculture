#!/usr/bin/env python3
"""Essai sur une COPIE de la base : espèces observées dans une commune (GBIF). La base principale n'est jamais ouverte en écriture.

  python3 essai_local.py ajouter        ajoute ou remplace les observations dans database/plantes.essai.sqlite

Table observation_locale : une ligne par observation, plantes, animaux, champignons. « taxon_id » n'est rempli que pour une plante reconnue.
  precision « commune » : point posé au centre d'une commune ou d'un secteur (incertitude d'un kilomètre ou plus) ; « inconnue » : incertitude non donnée.
Collecte complète des observations GBIF avec coordonnées, à la date de la source : une espèce absente de la table n'est pas absente de la commune, et le nombre d'observations ne mesure pas l'abondance.
PatriNat.csv est un sous-ensemble de GBIF.csv : il n'est pas ajouté une seconde fois, seulement signalé par la colonne « patrinat ».
"""
import csv
import io
import json
import sys
import zipfile

import ecarts
import essai_pladias as e
import plantes as p

ARCHIVES = {"Champs-sur-Tarentaine-Marchal (15038)": p.RACINE / "data/raw/gbif/GBIF-complet-15038.zip"}
TABLE = """CREATE TABLE observation_locale(id TEXT PRIMARY KEY, lieu TEXT NOT NULL, regne TEXT NOT NULL, classe TEXT, ordre TEXT, famille TEXT, espece TEXT, nom_source TEXT NOT NULL, rang TEXT NOT NULL,
    taxon_id TEXT REFERENCES taxon(id), date TEXT, latitude REAL NOT NULL, longitude REAL NOT NULL, incertitude_m REAL, precision TEXT NOT NULL CHECK(precision IN ('point','commune','inconnue')),
    patrinat INTEGER NOT NULL CHECK(patrinat IN (0,1)), licence TEXT NOT NULL, jeu TEXT NOT NULL, fiche TEXT NOT NULL, source_id TEXT NOT NULL REFERENCES source(id));
CREATE INDEX observation_locale_taxon ON observation_locale(taxon_id);
CREATE INDEX observation_locale_espece ON observation_locale(espece);"""
LICENCES = {"http://creativecommons.org/licenses/by/4.0/legalcode": "CC BY 4.0", "http://creativecommons.org/licenses/by-nc/4.0/legalcode": "CC BY-NC 4.0 : pas d'usage commercial",
            "http://creativecommons.org/publicdomain/zero/1.0/legalcode": "CC0 1.0"}


def precision(metres):
    return "inconnue" if metres in (None, "") else "commune" if float(metres) >= 1000 else "point"


def lire(archive):
    with zipfile.ZipFile(archive) as z:
        editeur = json.loads(z.read("requete.json"))["patrinat"]
        for l in csv.DictReader(io.StringIO(z.read("GBIF.csv").decode("utf-8-sig"), newline="")):
            yield l, l["publishingOrgKey"] == editeur


def ajouter():
    db, temporaire, t = e.ouvrir_copie()
    db.execute("DROP TABLE IF EXISTS observation_locale")
    db.execute("DELETE FROM nom_non_rattache WHERE source_id='GBIF'")
    db.execute("DELETE FROM source WHERE id='GBIF'")
    db.executescript(TABLE)
    db.execute("PRAGMA foreign_keys=ON")
    db.execute("INSERT INTO source VALUES('GBIF','GBIF, observations par commune, dont PatriNat (OFB-MNHN-CNRS-IRD)','https://www.gbif.org','Par ligne : CC BY 4.0 ou CC BY-NC 4.0 ; citer chaque jeu de données','collecte complète du 2026-12-14, observations avec coordonnées','2026-12-14')")
    for lieu, archive in ARCHIVES.items():
        for l, patrinat in lire(archive):
            taxon = None
            if l["kingdom"] == "Plantae" and l["taxonRank"] in ("SPECIES", "SUBSPECIES", "VARIETY"):
                # Le nom accepté par GBIF suit un autre référentiel : on cherche d'abord le nom donné par l'observateur.
                taxon = t("GBIF", l["scientificName"]) or t("GBIF", l["acceptedScientificName"])
                if not taxon:   # l'observation reste dans la table, sans lien avec une plante de la base
                    ecarts.ecarter("GBIF", "plante gardée sans lien : nom non rattaché", {"cle": l["key"], "nom": l["scientificName"]})
            v = l["coordinateUncertaintyInMeters"]
            db.execute("INSERT INTO observation_locale VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,'GBIF')", (
                "GBIF-" + l["key"], lieu, l["kingdom"], l["class"] or None, l["order"] or None, l["family"] or None, l["species"] or None, l["scientificName"], l["taxonRank"], taxon,
                l["eventDate"] or None, float(l["decimalLatitude"]), float(l["decimalLongitude"]), float(v) if v else None, precision(v), patrinat, LICENCES[l["license"]], l["source"], l["fiche"]))
    for requete in ("SELECT regne, count(*), count(DISTINCT espece), count(DISTINCT taxon_id), sum(regne='Plantae' AND taxon_id IS NULL) FROM observation_locale GROUP BY 1", "SELECT precision, count(*) FROM observation_locale GROUP BY 1"):
        for l in db.execute(requete):
            print("  " + " | ".join(map(str, l)))
    e.fermer_copie(db, temporaire)


def afficher(db, taxon):
    lignes = db.execute("SELECT lieu, count(*) AS n, min(substr(date,1,4)) AS a, max(substr(date,1,4)) AS b FROM observation_locale WHERE taxon_id=? GROUP BY lieu", (taxon,)).fetchall()
    for l in lignes:
        print(f"  {l['lieu']} : {l['n']} observation{'s' if l['n'] > 1 else ''}, {l['a'] if l['a'] == l['b'] else l['a'] + ' à ' + l['b']}")
    if not lignes:
        print("  Aucune observation dans GBIF. Cela ne prouve pas son absence.")


if __name__ == "__main__":
    ajouter() if sys.argv[1:] == ["ajouter"] else sys.exit(__doc__)
