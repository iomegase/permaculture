#!/usr/bin/env python3
"""Essai sur une COPIE de la base : photos de plantes et calendrier des fleurs et des fruits. La base principale n'est jamais ouverte en écriture.

  python3 essai_photos.py ajouter            ajoute ou remplace les photos dans database/plantes.essai.sqlite
  python3 ../../data/raw/photos/telecharger.py 25   rapporte 25 photos de plus (script fourni, une toutes les deux secondes)
  python3 essai_photos.py actualiser         relie à leur plante les photos rapportées
  python3 essai_photos.py voir "ortie dioïque"     photos d'une plante

Aucun calcul d'association ne lit ces tables :
  photo              53 photos enregistrées sur ce Mac (« fichier »), et une sélection de liens, au plus TROIS par plante et par organe
  calendrier_photo   observations Pl@ntNet par organe, mois et zone. Mois où l'on photographie, pas une mesure de floraison
  database/plantes.photos.sqlite   tous les liens Pl@ntNet, dans un fichier à part car ils pèsent lourd

Les noms viennent des sources et peuvent être faux. Auteur et licence suivent chaque photo : à respecter avant toute publication.
"""
import csv
import hashlib
import io
import sqlite3
import sys
import zipfile
from collections import Counter, defaultdict
from datetime import datetime, timedelta

import ecarts
import essai_pladias as e
import plantes as p

DOSSIER = p.RACINE / "data/raw/photos"
IMAGES = DOSSIER / "images"
NOUVELLES = DOSSIER / "images_PlantNet"  # dossier créé par le script fourni
TOUS = p.RACINE / "database/plantes.photos.sqlite"
TROIS = 3
URL = "https://bs.plantnet.org/image/o/"
ORGANES = {"flower": "fleur", "leaf": "feuille", "fruit": "fruit", "habit": "plante entière", "bark": "écorce", "other": "autre", "branch": "rameau", "scan": "planche", "none": "non précisé"}
BASES = {"PN": "Pl@ntNet", "GB": "GBIF", "WC": "Wikimedia Commons"}
ZONES = ("France et voisinage", "hémisphère nord", "hémisphère sud", "lieu inconnu")
TABLES = """
CREATE TABLE photo(taxon_id TEXT NOT NULL REFERENCES taxon(id), url TEXT NOT NULL, organe TEXT, origine TEXT NOT NULL, fiche TEXT, auteur TEXT, licence TEXT NOT NULL, fichier TEXT, largeur INTEGER, hauteur INTEGER,
    nom_source TEXT NOT NULL, source_id TEXT NOT NULL REFERENCES source(id), PRIMARY KEY(taxon_id,url)) WITHOUT ROWID;
CREATE TABLE calendrier_photo(taxon_id TEXT NOT NULL REFERENCES taxon(id), organe TEXT NOT NULL, zone TEXT NOT NULL, mois INTEGER NOT NULL CHECK(mois BETWEEN 1 AND 12), observations INTEGER NOT NULL,
    source_id TEXT NOT NULL REFERENCES source(id), PRIMARY KEY(taxon_id,organe,zone,mois)) WITHOUT ROWID;
"""


def mois_local(date):
    """Pl@ntNet note minuit en France comme 22 h ou 23 h la veille, en temps universel : sans correction, le 1er du mois passe au mois d'avant."""
    if len(date) < 20:
        return None
    return (datetime.strptime(date[:19], "%Y-%m-%dT%H:%M:%S") + timedelta(hours=2)).month


def zone(latitude, longitude):
    """Rectangle autour de la France métropolitaine : il déborde sur les pays voisins."""
    if not latitude or not longitude:
        return "lieu inconnu"
    y, x = float(latitude), float(longitude)
    if 41.3 <= y <= 51.1 and -5.2 <= x <= 9.6:
        return "France et voisinage"
    return "hémisphère nord" if y >= 0 else "hémisphère sud"


def sans_auteur(nom, auteur):
    return nom[:-len(auteur)].strip() if auteur and nom.endswith(auteur) else nom.strip()


def tableau(archive, fichier, colonnes):
    """Lignes d'un fichier Darwin Core. Le TSV n'a pas de guillemets ; une ligne de mauvaise longueur arrête tout."""
    with zipfile.ZipFile(archive) as z, z.open(fichier) as f:
        lignes = io.TextIOWrapper(f, "utf-8", newline="\n")
        tete = next(lignes).rstrip("\n").split("\t")
        rangs = [tete.index(c) for c in colonnes]
        for l in lignes:
            c = l.rstrip("\n").split("\t")
            if len(c) != len(tete):
                raise ValueError(f"{fichier} : ligne de {len(c)} colonnes")
            yield [c[i] for i in rangs]


def csv_zip(archive, nom):
    with zipfile.ZipFile(archive) as z, z.open(nom) as f:
        yield from csv.DictReader(io.TextIOWrapper(f, "utf-8-sig", newline=""))


def rattacher(t, source, nom, plus):
    cherche, info = e.nom_utilisable(nom)
    if not cherche:
        ecarts.ecarter(source, info, {"nom": nom, **plus})
        return None
    return t(source, cherche, {"nom": nom, **plus})


def extraire_images():
    """Copie les 53 photos hors de l'archive et vérifie leur empreinte. Renvoie leurs crédits."""
    credits = list(csv_zip(DOSSIER / "Photos-botaniques.zip", "credits.csv"))
    IMAGES.mkdir(exist_ok=True)
    with zipfile.ZipFile(DOSSIER / "Photos-botaniques.zip") as z:
        for l in credits:
            contenu = z.read(l["fichier"])
            if hashlib.sha256(contenu).hexdigest() != l["sha256"]:
                raise ValueError(f"{l['fichier']} : empreinte différente de celle des crédits")
            (IMAGES / l["fichier"].rsplit("/", 1)[1]).write_bytes(contenu)
    return credits


def preparer_telechargement():
    """Sort de l'archive le script fourni et sa liste, sans les modifier."""
    with zipfile.ZipFile(DOSSIER / "Photos-botaniques.zip") as z:
        (DOSSIER / "telecharger.py").write_bytes(z.read("telecharger.py"))


def telechargees(noms):
    """{nom: chemin} des photos rapportées par le script fourni, si elles sont des JPEG complets."""
    r = {}
    for nom in noms:
        f = NOUVELLES / (nom.replace(" ", "_") + ".jpg")
        if f.exists():
            b = f.read_bytes()
            if not b.startswith(b"\xff\xd8") or not b.rstrip().endswith(b"\xff\xd9"):
                raise ValueError(f"{f.name} : JPEG incomplet, à supprimer puis à télécharger de nouveau")
            r[nom] = str(f.relative_to(p.RACINE))
    return r


def relier(db):
    """Enregistre le fichier des photos téléchargées sur la ligne de leur lien."""
    with open(DOSSIER / "couverture.csv", encoding="utf-8-sig", newline="") as f:
        liens = {l["nom"]: l["url"] for l in csv.DictReader(f) if l["url"]}
    n = 0
    for nom, fichier in telechargees(liens).items():
        n += db.execute("UPDATE photo SET fichier=? WHERE url=? AND nom_source=?", (fichier, liens[nom], nom)).rowcount
    return n


def actualiser():
    """Après un téléchargement : quelques secondes, sans relire les archives."""
    db, temporaire, _ = e.ouvrir_copie()
    print(f"{relier(db)} photos téléchargées reliées à leur plante")
    e.fermer_copie(db, temporaire)


def organe_du_titre(titre):
    return ORGANES.get(titre.rsplit(": ", 1)[-1])


def ajouter():
    credits = extraire_images()
    preparer_telechargement()
    db, temporaire, t = e.ouvrir_copie()
    db.execute("DROP TABLE IF EXISTS photo")
    db.execute("DROP TABLE IF EXISTS calendrier_photo")
    e.retirer(db, "PLANTNET", "PHO_")
    e.retirer(db, "PHOTOS", "PHO_")
    db.executemany("INSERT INTO source VALUES(?,?,?,?,?,'2026-12-13')", [
        ("PLANTNET", "Pl@ntNet, observations et photos (archive Darwin Core)", "https://ipt.plantnet.org/resource?r=observations", "Photo par photo : CC BY-SA, CC BY-NC ou CC BY-NC-SA", "1.9, 2025-04-16"),
        ("PHOTOS", "Sélection de photos GBIF, Pl@ntNet et Wikimedia Commons", None, "Photo par photo, voir la table photo", "2026-12-13")])
    db.executescript(TABLES)

    print("Pl@ntNet : observations…", flush=True)
    taxons, observations = {}, {}
    for ident, date, y, x, nom, auteur in tableau(DOSSIER / "PlantNet-DwCA-v1.9.zip", "occurrence.txt", ("id", "eventDate", "decimalLatitude", "decimalLongitude", "scientificName", "scientificNameAuthorship")):
        if nom not in taxons:
            taxons[nom] = rattacher(t, "PLANTNET", sans_auteur(nom, auteur), {"auteur du nom": auteur})
        if taxons[nom]:
            observations[ident] = (nom, zone(y, x), mois_local(date))

    print("Pl@ntNet : photos…", flush=True)
    temp_tous = TOUS.with_suffix(".tmp")
    temp_tous.unlink(missing_ok=True)
    tous = sqlite3.connect(temp_tous)
    tous.executescript("""CREATE TABLE lien(taxon_id TEXT NOT NULL, organe TEXT NOT NULL, image TEXT NOT NULL, observation TEXT NOT NULL, auteur TEXT, licence TEXT NOT NULL, nom_source TEXT NOT NULL, jeu_300k TEXT,
        PRIMARY KEY(taxon_id,organe,image)) WITHOUT ROWID;
        CREATE TABLE information(texte TEXT); INSERT INTO information VALUES('Adresse d''une photo : https://bs.plantnet.org/image/o/ suivi de « image ». taxon_id : même identifiant que dans plantes.essai.sqlite. Citer auteur et licence.');""")
    jeu = {l["PN_hash"]: l for l in csv_zip(DOSSIER / "PlantNet-300K-index.zip", "plantnet300K_metadata.csv")}
    vus, calendrier, choisies, lot, n, connus = set(), Counter(), defaultdict(list), [], 0, 0
    for ident, image, auteur, licence, organe, fiche in tableau(DOSSIER / "PlantNet-DwCA-v1.9.zip", "multimedia.txt", ("id", "identifier", "Owner", "UsageTerms", "subjectPart", "associatedObservationReference")):
        organe, o = ORGANES[organe], observations.get(ident)
        k = jeu.pop(image, None)
        connus += k is not None
        if not o:
            continue
        nom, lieu, mois = o
        taxon = taxons[nom]
        n += 1
        lot.append((taxon, organe, image, ident, auteur, licence, nom, k and k["split"]))
        if len(lot) == 100000:
            tous.executemany("INSERT OR IGNORE INTO lien VALUES(?,?,?,?,?,?,?,?)", lot)
            lot.clear()
        if mois and (ident, organe) not in vus:  # plusieurs photos de la même fleur : une seule observation
            vus.add((ident, organe))
            calendrier[(taxon, organe, lieu, mois)] += 1
        c = choisies[(taxon, organe)]  # au plus trois, celles de France et voisinage d'abord
        pres = lieu == ZONES[0]
        if len(c) < TROIS or pres and not all(x[0] for x in c):
            if len(c) == TROIS:
                c.remove(next(x for x in c if not x[0]))
            c.append((pres, taxon, URL + image, organe, "Pl@ntNet", fiche, auteur, licence, None, None, None, nom, "PLANTNET"))
    del vus, observations
    especes = {l["species_id"]: l["species"] for l in csv_zip(DOSSIER / "PlantNet-300K-index.zip", "species_metadata.csv")}
    restes = 0
    for image, l in jeu.items():  # photos du jeu 300K absentes de l'archive
        if taxon := rattacher(t, "PLANTNET", especes[l["species_id"]], {}):
            lot.append((taxon, ORGANES[l["organ"]], image, "o-" + l["PN_observation_id"], l["author"], l["license"], especes[l["species_id"]], l["split"]))
            restes += 1
    tous.executemany("INSERT OR IGNORE INTO lien VALUES(?,?,?,?,?,?,?,?)", lot)
    tous.commit()

    trop = "INSERT OR IGNORE INTO photo VALUES(?,?,?,?,?,?,?,?,?,?,?,?)"
    for l in credits:
        if taxon := rattacher(t, "PHOTOS", l["nom"], {"fichier": l["fichier"]}):
            fichier = str((IMAGES / l["fichier"].rsplit("/", 1)[1]).relative_to(p.RACINE))
            db.execute(trop, (taxon, l["original"], organe_du_titre(l["titre"]) if l["base"] == "PN" else None, BASES[l["base"]], l["fiche"], l["auteur"], l["licence_declaree"], fichier,
                              int(l["largeur"]), int(l["hauteur"]), l["nom"], "PHOTOS"))
    for l in csv_zip(DOSSIER / "Photos-botaniques.zip", "candidats.csv"):
        if taxon := rattacher(t, "PHOTOS", l["nom"], {"lien": l["original"]}):
            db.execute(trop, (taxon, l["original"], organe_du_titre(l["titre"]) if l["base"] == "PN" else None, BASES[l["base"]], l["fiche"], l["auteur"], l["licence_declaree"] or "non précisée", None, None, None, l["nom"], "PHOTOS"))
    with open(DOSSIER / "couverture.csv", encoding="utf-8-sig", newline="") as f:
        for l in csv.DictReader(f):
            if l["url"] and (taxon := rattacher(t, "PHOTOS", l["nom"], {"lien": l["url"]})):
                db.execute(trop, (taxon, l["url"], ORGANES[l["organe"]], "Pl@ntNet", l["source"], l["auteur"], l["licence"], None, None, None, l["nom"], "PHOTOS"))
    db.executemany(trop, (x[1:] for c in choisies.values() for x in c))
    print(f"{relier(db)} photos téléchargées reliées à leur plante")
    db.executemany("INSERT INTO calendrier_photo VALUES(?,?,?,?,?,'PLANTNET')", ((*k, v) for k, v in calendrier.items()))
    print("Copie : {} photos pour {} plantes, dont {} enregistrées sur ce Mac".format(*db.execute("SELECT count(*), count(DISTINCT taxon_id), count(fichier) FROM photo").fetchone()))
    print(f"Pl@ntNet : {n} photos rattachées ; jeu 300K : {connus} déjà dans l'archive, {restes} ajoutées ; {sum(1 for x in taxons.values() if not x)} noms refusés sur {len(taxons)}")
    print("Fichier des liens : {} liens pour {} plantes".format(*tous.execute("SELECT count(*), count(DISTINCT taxon_id) FROM lien").fetchone()))
    tous.close()
    e.fermer_copie(db, temporaire)
    temp_tous.replace(TOUS)


def afficher(db, t):
    ls = db.execute("SELECT * FROM photo WHERE taxon_id=? ORDER BY fichier IS NULL, organe IS NULL, organe, url", (t,)).fetchall()
    if not ls:
        print("  Aucune photo.")
    for l in [l for l in ls if l["fichier"]]:
        print(f"  Sur ce Mac : {l['fichier']} · {l['origine']} · {l['auteur']} · {l['licence']}")
    deja = set()
    for l in ls:
        if not l["fichier"] and l["organe"] and l["organe"] not in deja:  # un lien par organe
            deja.add(l["organe"])
            print(f"  {l['organe'].capitalize()} : {l['url']} · {l['auteur']} · {l['licence']}")
    for organe, verbe in (("fleur", "fleurs"), ("fruit", "fruits")):
        v = dict(db.execute("SELECT mois, observations FROM calendrier_photo WHERE taxon_id=? AND organe=? AND zone=?", (t, organe, ZONES[0])).fetchall())
        total = sum(v.values())
        if total >= 20:
            print(f"  Mois où l'on photographie ses {verbe}, en France et autour : " + ", ".join(f"{e.MOIS[m - 1]} {v[m] * 100 / total:.0f} %" for m in sorted(v) if v[m] * 20 >= total) + f" ({total} observations)")


def voir(nom):
    p.BASE = e.COPIE
    db = p.ouvrir()
    t = p.trouver(db, nom)
    print(db.execute("SELECT name FROM taxon_info WHERE taxon_id=?", (t,)).fetchone()[0])
    afficher(db, t)


if __name__ == "__main__":
    if sys.argv[1:] == ["ajouter"]:
        ajouter()
    elif sys.argv[1:] == ["actualiser"]:
        actualiser()
    elif len(sys.argv) == 3 and sys.argv[1] == "voir":
        voir(sys.argv[2])
    else:
        sys.exit(__doc__)
