#!/usr/bin/env python3
"""Essai sur une COPIE de la base : textes et photos d'Edible Plant Database. La base principale n'est jamais ouverte en écriture.

  python3 essai_epdb.py ajouter                  ajoute ou remplace cette source dans database/plantes.essai.sqlite
  python3 essai_epdb.py photos "achillée millefeuille"   copie les photos d'une plante dans database/apercu/photos/

La source est un site entier dans un seul fichier (format ZIM), lu sur place : les photos n'en sont pas extraites.
Textes en anglais, réécrits par le site d'après Food Plants International, PFAF et Wikipedia. Aucun calcul d'association ne les lit.
  fiche_epdb   une page du site, reliée à une plante
  texte_epdb   un texte par rubrique ; « reserve » dit pourquoi s'en méfier
  photo_epdb   chemin de la photo dans le fichier, auteur et licence

Erreur de la source : une même description d'acacia remplace celle de centaines de plantes, d'Aaronsohnia à Acronychia.
Elle est retirée quand la plante n'est certainement pas un acacia, et gardée avec une réserve sinon.
"""
import bisect
import html
import re
import struct
import sys
from collections import Counter
from compression import zstd

import ecarts
import essai_pladias as e
import plantes as p

ZIM = p.RACINE / "data/raw/epdb/edibleplantdb.zim"
SOURCE = "EPDB"
TABLES = """
CREATE TABLE fiche_epdb(id INTEGER PRIMARY KEY, taxon_id TEXT NOT NULL REFERENCES taxon(id), nom_source TEXT NOT NULL, page TEXT NOT NULL UNIQUE, source_id TEXT NOT NULL REFERENCES source(id));
CREATE INDEX fiche_epdb_taxon ON fiche_epdb(taxon_id);
CREATE TABLE texte_epdb(fiche_id INTEGER NOT NULL REFERENCES fiche_epdb(id), rubrique TEXT NOT NULL, texte TEXT NOT NULL, reserve TEXT, PRIMARY KEY(fiche_id,rubrique));
CREATE TABLE photo_epdb(fiche_id INTEGER NOT NULL REFERENCES fiche_epdb(id), chemin TEXT NOT NULL, origine TEXT, licence TEXT NOT NULL, auteur TEXT, PRIMARY KEY(fiche_id,chemin));
"""
NOMS_TABLES = ("photo_epdb", "texte_epdb", "fiche_epdb")
# titre du site : rubrique. Ordre d'affichage : le danger passe avant ce qui se mange.
RUBRIQUES = {"Known Hazards": "dangers", "Documented Toxic Effects": "effets toxiques documentés", "Dangerous Lookalikes": "plantes dangereuses ressemblantes", "What to Eat": "parties mangées",
             "How to Identify": "description", "Wikipedia": "résumé", "How to Grow": "culture", "Medicinal Uses": "usages médicinaux", "Other Uses": "autres usages", "Where to Find It": "où elle pousse",
             "Production": "production", "Other Information": "autres informations", "Notes": "notes", "Nutrition": "nutrition", "Names & Synonyms": "autres noms", "References": "références"}
IGNORES = {"More from"}  # liens vers d'autres pages
ACACIA = "A shrub or small tree. It grows 5 m tall. There are prickles along the stem. The leaves are twice divided and there are 8-18 pairs of pinnae."
PAS_ACACIAS = {"Abrus"}  # légumineuses, mais lianes sans épines, à feuilles une seule fois divisées
VIDE = re.compile(r"(none|no (medicinal |other |edible )?(uses|hazards)|no known hazards)( are| is)?( known| mentioned| reported| recorded)?( for this (plant|species))?\.?", re.I)


class Zim:
    """Lecture seule du format ZIM 6 : https://wiki.openzim.org/wiki/ZIM_file_format"""
    def __init__(self, chemin):
        self.f = open(chemin, "rb")
        tete = self.f.read(80)
        if struct.unpack_from("<I", tete)[0] != 0x44D495A:
            sys.exit(f"Ce n'est pas un fichier ZIM : {chemin}")
        self.n, nc = struct.unpack_from("<II", tete, 24)
        adresses, _, grappes, types = struct.unpack_from("<4Q", tete, 32)
        self.fin, = struct.unpack_from("<Q", tete, 72)
        self.types = self.lire(types, 1 << 16).split(b"\0\0")[0].decode().split("\0")
        self.adresses = struct.unpack(f"<{self.n}Q", self.lire(adresses, 8 * self.n))
        self.grappes = struct.unpack(f"<{nc}Q", self.lire(grappes, 8 * nc))
        self.bornes = sorted([*self.grappes, *self.adresses, adresses, grappes, types, self.fin])
        self.garde = None, None, None

    def lire(self, ou, n):
        self.f.seek(ou)
        return self.f.read(n)

    def entrees(self):
        """(chemin, (grappe, rang)) des pages et des images, sans les renvois."""
        for ou in self.adresses:
            b = self.lire(ou, 2048)
            if b[3:4] == b"C" and b[:2] != b"\xff\xff":
                yield b[16:].split(b"\0")[0].decode(), struct.unpack_from("<II", b, 8)

    def contenu(self, place):
        grappe, rang = place
        if self.garde[0] != grappe:
            debut = self.grappes[grappe]
            b = self.lire(debut, self.bornes[bisect.bisect_right(self.bornes, debut)] - debut)
            d = b[1:]
            if b[0] & 15 == 5:
                d = zstd.ZstdDecompressor().decompress(d)
            elif b[0] & 15 > 1:
                sys.exit(f"Compression ZIM non gérée : {b[0] & 15}")
            large, lettre = (8, "Q") if b[0] & 16 else (4, "I")
            k = int.from_bytes(d[:large], "little") // large
            self.garde = grappe, d, struct.unpack(f"<{k}{lettre}", d[:k * large])
        _, d, bornes = self.garde
        return d[bornes[rang]:bornes[rang + 1]]


def texte(b):
    b = re.sub(r"(?s)<(script|style|svg)\b.*?</\1>", "", b)
    b = re.sub(r"</?(p|div|li|h\d|tr|section|dt|dd|table|br|details|summary|ul)\b[^>]*>", "\n", b)
    b = html.unescape(re.sub(r"<[^>]+>", " ", b))
    return re.sub(r"\s*\n\s*", "\n", re.sub(r"[ \t\xa0]+", " ", b)).strip()


def lire_page(b):
    """(nom, {rubrique: texte}, [(chemin, origine, licence, auteur)])"""
    b = b.split("</main>")[0]
    nom = texte(re.search(r"(?s)<h1[^>]*>(.*?)</h1>", b)[1])
    textes = {}
    for titre, corps in re.findall(r"(?s)<(?:h2|summary)[^>]*>(.*?)</(?:h2|summary)>(.*?)(?=<h2|<summary|$)", b):
        titre = re.sub(r" \(\d+\)$", "", texte(titre))
        if any(titre.startswith(x) for x in IGNORES):
            continue
        note = re.fullmatch(r"Nutrition Score: (\d+)/100", titre)
        if titre not in RUBRIQUES and not note:
            raise ValueError(f"Rubrique inconnue : {titre!r}")
        rubrique = "nutrition" if note else RUBRIQUES[titre]
        corps = texte(corps).removeprefix("Source ↗").strip()
        if corps and not VIDE.fullmatch(corps):
            textes[rubrique] = (f"{titre}\n" if note else "") + corps
    photos = {}
    for chemin, legende in re.findall(r'(?s)<img src="(?:\.\./)*(images/[^"]+)"[^>]*>\s*<div class="caption"[^>]*>(.*?)</div>', b):  # sans légende : vignette d'une autre plante
        if "/lookalikes/" in chemin:
            continue
        l = texte(legende).split("\n")
        origine, _, licence = l[0].partition(" · ")
        photos[html.unescape(chemin)] = (origine or None, licence or "non précisée", " ".join(l[1:]) or None)
    return nom, textes, [(c, *v) for c, v in photos.items()]


# Même nom, écrit autrement dans WFO : vérifié un par un.
ECRITURES = {"Atropa belladonna": "Atropa bella-donna", "Aleurites montana": "Aleurites montanus"}


def nom_propre(nom):
    """« Abies concolor - (Gordon.&Glend.)Lindl. » : le site colle parfois l'auteur au nom, ou « ZZ » devant (surtout des plantes médicinales)."""
    nom = re.sub(r" x (?=[a-z])", " × ", re.sub(r"^ZZ+ ", "", nom).split(" - ")[0]).strip()
    return ECRITURES.get(nom, nom)


def juger_description(t, famille, genre):
    """(garder ?, réserve) pour la description d'acacia recopiée partout."""
    if not t.startswith(ACACIA):
        return True, None
    if famille and (famille != "Fabaceae" or genre in PAS_ACACIAS):
        return False, None
    return True, "Texte identique sur plusieurs centaines de plantes : description d'un acacia, pas forcément de celui-ci"


def ajouter():
    z = Zim(ZIM)
    toutes = dict(z.entrees())
    pages = sorted(((c, g) for c, g in toutes.items() if c.startswith("plants/")), key=lambda x: x[1])
    db, temporaire, t = e.ouvrir_copie()
    for nom in NOMS_TABLES:
        db.execute(f"DROP TABLE IF EXISTS {nom}")
    e.retirer(db, SOURCE, "EPD_")
    db.execute("INSERT INTO source VALUES(?,?,?,?,?,'2026-12-13')", (SOURCE, "Edible Plant Database, édition hors ligne", "https://edibleplantdb.org",
               "Usage non commercial, citer les sources : Food Plants International, PFAF, Wikipedia (CC BY-SA 4.0). Photo par photo, voir photo_epdb", "2026-04-13"))
    db.executescript(TABLES)
    infos = {l[0]: l[1:] for l in db.execute("SELECT taxon_id, family, genus FROM taxon_info")}
    bilan, sans_photo = Counter(), 0
    for page, place in pages:
        nom, textes, photos = lire_page(z.contenu(place).decode("utf-8"))
        cherche, info = e.nom_utilisable(nom_propre(nom))
        brut = {"page": page, "nom": nom, **textes}
        if not cherche:
            ecarts.ecarter(SOURCE, info, brut)
            continue
        if not (taxon := t(SOURCE, cherche, brut)):
            continue
        fiche = db.execute("INSERT INTO fiche_epdb(taxon_id,nom_source,page,source_id) VALUES(?,?,?,?)", (taxon, nom, page, SOURCE)).lastrowid
        for rubrique, contenu in textes.items():
            reserve = None
            if rubrique == "description":
                garder, reserve = juger_description(contenu, *infos.get(taxon, (None, None)))
                if not garder:
                    bilan["descriptions retirées"] += 1
                    ecarts.ecarter(SOURCE, "description d'acacia sur une plante qui n'en est pas un", {"page": page, "nom": nom, "description": contenu})
                    continue
                bilan["descriptions gardées avec réserve"] += bool(reserve)
            db.execute("INSERT INTO texte_epdb VALUES(?,?,?,?)", (fiche, rubrique, contenu, reserve))
        for photo in photos:
            if photo[0] in toutes:
                db.execute("INSERT INTO photo_epdb VALUES(?,?,?,?,?)", (fiche, *photo))
            else:
                sans_photo += 1
    print("Pages : {} pour {} plantes, sur {}".format(*db.execute("SELECT count(*), count(DISTINCT taxon_id) FROM fiche_epdb").fetchone(), len(pages)), dict(bilan))
    for l in db.execute("SELECT rubrique, count(DISTINCT taxon_id) FROM texte_epdb JOIN fiche_epdb f ON f.id=fiche_id GROUP BY 1 ORDER BY 2 DESC"):
        print(f"  {l[0]} : {l[1]} plantes")
    print("Photos : {} pour {} plantes".format(*db.execute("SELECT count(*), count(DISTINCT taxon_id) FROM photo_epdb JOIN fiche_epdb f ON f.id=fiche_id").fetchone()), f"; {sans_photo} absentes du fichier")
    e.fermer_copie(db, temporaire)


def afficher(db, t, longueur=350):
    fiches = db.execute("SELECT id, nom_source FROM fiche_epdb WHERE taxon_id=? ORDER BY id", (t,)).fetchall()
    if not fiches:
        print("  Aucune donnée.")
    for i, nom in fiches:
        textes = {l[0]: l[1:] for l in db.execute("SELECT rubrique, texte, reserve FROM texte_epdb WHERE fiche_id=?", (i,))}
        print(f"  Page « {nom} »")
        for rubrique in RUBRIQUES.values():
            if rubrique in textes and rubrique not in ("références", "autres noms", "notes"):
                contenu, reserve = textes[rubrique]
                contenu = contenu.replace("\n", " ")
                print(f"  {'ATTENTION, ' if rubrique in list(RUBRIQUES.values())[:3] else ''}{rubrique} : {contenu[:longueur]}{'…' if len(contenu) > longueur else ''}" + (f" [À VÉRIFIER : {reserve}]" if reserve else ""))
        print("  Photos dans le fichier : {}".format(db.execute("SELECT count(*) FROM photo_epdb WHERE fiche_id=?", (i,)).fetchone()[0]))


def photos(nom):
    p.BASE = e.COPIE
    db = p.ouvrir()
    taxon = p.trouver(db, nom)
    z = Zim(ZIM)
    toutes = dict(z.entrees())
    dossier = p.RACINE / "database/apercu/photos"
    dossier.mkdir(parents=True, exist_ok=True)
    for chemin, licence, auteur in db.execute("SELECT chemin, licence, auteur FROM photo_epdb JOIN fiche_epdb f ON f.id=fiche_id WHERE taxon_id=? ORDER BY chemin", (taxon,)).fetchall():
        cible = dossier / chemin.rsplit("/", 1)[-1]
        cible.write_bytes(z.contenu(toutes[chemin]))
        print(f"{cible} · {auteur} · {licence}")


if __name__ == "__main__":
    if sys.argv[1:] == ["ajouter"]:
        ajouter()
    elif len(sys.argv) == 3 and sys.argv[1] == "photos":
        photos(sys.argv[2])
    else:
        sys.exit(__doc__)
