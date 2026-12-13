#!/usr/bin/env python3
"""Base locale des plantes : construction et consultation. Bibliothèque standard seulement.

  python3 plantes.py construire
  python3 plantes.py stats
  python3 plantes.py fiche "Artemisia absinthium"
  python3 plantes.py associer "tomate"
  python3 plantes.py concurrentes "liseron des champs"
  python3 plantes.py paire "carotte" "oignon"
  python3 plantes.py cohabiter "Artemisia absinthium" --limite 20
  python3 plantes.py voisines "Artemisia absinthium" --limite 20
"""
import argparse
import csv
import hashlib
import io
import json
import re
import sqlite3
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from pathlib import Path

from ecarts import ecarter, terminer

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[1]
BASE = RACINE / "database/plantes.sqlite"
WFO = RACINE / "data/raw/world-flora-online/_DwC_backbone_R.zip"
ELL = RACINE / "data/raw/ellenberg/Indicator.values-tables-2022-11-07-Zenodo.v2.xlsx"
FLV = RACINE / "data/raw/floraveg/Characteristic-species-combinations-EUNIS-habitats-2021-06-01.xlsx"
T12 = RACINE / "data/staging/tome-12-catalogue-120.json"

# feuille du classeur, colonne de la table ecologie, libellé, bas de l'échelle, haut de l'échelle
FACTEURS = [
    ("LIGHT", "lumiere", "Lumière", "ombre", "plein soleil"),
    ("TEMPERATURE", "temperature", "Température", "froid", "chaud"),
    ("MOISTURE", "humidite", "Humidité du sol", "sec", "eau"),
    ("REACTION", "reaction", "Réaction du sol", "acide", "calcaire"),
    ("NUTRIENTS", "nutriments", "Nutriments", "pauvre", "riche"),
    ("SALINITY", "salinite", "Salinité", "nulle", "salée"),
]
COLONNES = [f[1] for f in FACTEURS]


# --- lecture des sources ---------------------------------------------------

def verifier_empreinte(fichier):
    relatif = str(fichier.relative_to(RACINE))
    attendu = next(l.split()[0] for l in (RACINE / "data/manifests/raw.sha256").read_text().splitlines()
                   if l.endswith(relatif))
    h = hashlib.sha256()
    with open(fichier, "rb") as f:
        while bloc := f.read(1 << 20):
            h.update(bloc)
    if h.hexdigest() != attendu:
        sys.exit(f"Empreinte inattendue : {relatif}")


def verifier_telechargements():
    """Compare les sources téléchargées aux empreintes notées à leur arrivée."""
    manifeste = RACINE / "data/manifests/telechargements.tsv"
    for ligne in manifeste.read_text(encoding="utf-8").splitlines()[1:]:
        attendu, chemin = ligne.split("\t")[:2]
        if "/globi/" in chemin:
            continue  # 2,5 Go, lu une seule fois par extraire_globi.py
        with open(RACINE / chemin, "rb") as f:
            if hashlib.file_digest(f, "sha256").hexdigest() != attendu:
                sys.exit(f"Empreinte inattendue : {chemin}")


def lire_wfo():
    csv.field_size_limit(10**9)
    with zipfile.ZipFile(WFO) as z, z.open("classification.csv") as brut:
        # Quelques remarques (taxonRemarks) sont tronquées au milieu d'un caractère : sans effet sur les noms.
        texte = io.TextIOWrapper(brut, encoding="utf-8", errors="replace", newline="")
        lecteur = csv.DictReader(texte, delimiter="\t")
        n = 0
        for n, ligne in enumerate(lecteur, 1):
            if "\ufffd" in ligne["scientificName"]:
                sys.exit(f"Nom illisible : {ligne['taxonID']}")
            yield ligne
        if n != lecteur.line_num - 1:
            sys.exit(f"Lecture incomplète de WFO : {n} enregistrements pour {lecteur.line_num - 1} lignes")


def lire_feuilles(chemin, noms):
    """Lit des feuilles XLSX sous forme {feuille: [{colonne: texte}]}."""
    ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    rel = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
    with zipfile.ZipFile(chemin) as z:
        textes = ["".join(t.text or "" for t in si.iter(ns + "t"))
                  for si in ET.parse(z.open("xl/sharedStrings.xml")).getroot()] if "xl/sharedStrings.xml" in z.namelist() else []
        cibles = {r.get("Id"): r.get("Target").lstrip("/").removeprefix("xl/")
                  for r in ET.parse(z.open("xl/_rels/workbook.xml.rels")).getroot()}
        feuilles = {}
        for s in ET.parse(z.open("xl/workbook.xml")).getroot().iter(ns + "sheet"):
            if s.get("name") not in noms:
                continue
            lignes = []
            for _, e in ET.iterparse(z.open("xl/" + cibles[s.get(rel)])):
                if e.tag != ns + "row":
                    continue
                ligne = {}
                for c in e:
                    v = c.find(ns + "v")
                    if c.get("t") == "inlineStr":
                        ligne[re.match("[A-Z]+", c.get("r"))[0]] = "".join(x.text or "" for x in c.iter(ns + "t"))
                    elif v is not None:
                        col = re.match("[A-Z]+", c.get("r"))[0]
                        ligne[col] = textes[int(v.text)] if c.get("t") == "s" else v.text
                lignes.append(ligne)
                e.clear()
            feuilles[s.get("name")] = lignes
    return feuilles


# --- rattachement des noms -------------------------------------------------

# Orthographes courantes que ni WFO ni Kew ne relient sans ambiguïté, relues à la main.
# « Prunus dulcis » (Mill.) D.A.Webb, l'amandier, est illégitime ; sans relecture il tombait sur l'homonyme de Rouchy, un cerisier.
NOMS_RELUS = {"Prunus dulcis": "Prunus amygdalus", "Allium porrum": "Allium ampeloprasum", "Atropa belladonna": "Atropa bella-donna",
              "Andropogon gerardi": "Andropogon gerardii", "Calamagrostis epigeios": "Calamagrostis epigejos"}
NOMS_ECARTES = {"illegitimate", "invalid", "rejected", "superfluous"}


def radical(epithete):
    """Épithète sans sa terminaison, qui change avec le genre grammatical."""
    return re.sub(r"(rum|us|um|is|os|on|er|ra|a|e)$", "", epithete)


def parente_visible(nom, accepte):
    """Vrai si les deux noms partagent le genre ou une épithète."""
    a, b = nom.split(), accepte.split()
    return a[0] == b[0] or bool({radical(x) for x in a[1:]} & {radical(x) for x in b[1:]})


class Index:
    """Associe un nom scientifique à un taxon. Un cas ambigu n'est tranché que si Kew (WCVP) le confirme."""

    def __init__(self):
        self.kew = {}                        # nom -> (nom accepté par Kew, auteur) ; None si Kew hésite aussi
        self.auteurs = {}                    # taxon accepté -> auteur
        self.non_verifies = defaultdict(set)  # nom -> taxons au statut non résolu dans WFO
        self.acceptes = defaultdict(dict)    # nom -> {taxon: nom régulier ?}
        self.synonymes = defaultdict(dict)
        self.autres = set()
        self.noms = {}                       # taxon accepté -> nom

    def ajouter(self, table, nom, taxon, validite):
        regulier = validite.lower() not in NOMS_ECARTES
        table[nom][taxon] = table[nom].get(taxon, False) or regulier

    def chercher(self, nom):
        """Renvoie (taxon ou None, mode ou raison, nom proposé à la relecture)."""
        nom = NOMS_RELUS.get(nom, nom)
        resultat = self._chercher_wfo(nom)
        return resultat if resultat[0] else self._arbitrer(nom) or resultat

    def _arbitrer(self, nom):
        """Deuxième avis : Kew. Puis le taxon non résolu de WFO, s'il est seul à porter ce nom."""
        accepte, auteur = self.kew.get(nom) or (None, None)
        if accepte:
            candidats = list(self.acceptes.get(accepte, ()))
            if len(candidats) > 1:
                candidats = [t for t in candidats if normaliser_auteur(self.auteurs[t]) == normaliser_auteur(auteur)]
            if len(candidats) == 1:
                return candidats[0], "confirmé par Kew", accepte
            if not candidats and accepte not in self.acceptes:
                t, _, n = self._chercher_wfo(accepte)
                if t:
                    return t, "confirmé par Kew", n
        for essai in (nom, accepte):
            if essai and essai not in self.acceptes and essai not in self.synonymes and len(self.non_verifies.get(essai, ())) == 1:
                return next(iter(self.non_verifies[essai])), "non vérifié par WFO", essai
        return None

    def _chercher_wfo(self, nom):
        for table, mode in ((self.acceptes, "accepté"), (self.synonymes, "synonyme")):
            candidats = table.get(nom)
            if not candidats:
                continue
            choix = list(candidats)
            if len(choix) > 1:
                choix = [t for t, regulier in candidats.items() if regulier]
            if len(choix) != 1:
                return None, f"homonymes non départagés ({mode})", " ; ".join(sorted({self.noms[t] for t in candidats}))
            accepte = self.noms[choix[0]]
            if mode == "synonyme" and not parente_visible(nom, accepte):
                return None, "synonymie à relire : ni genre ni épithète en commun", accepte
            return choix[0], mode, accepte
        return None, "nom non vérifié par WFO" if nom in self.autres else "absent de WFO", None


def normaliser_auteur(auteur):
    return re.sub(r"[^a-z]", "", (auteur or "").lower())


def nettoyer_nom(nom):
    """Renvoie (nom sans mention d'agrégat, est_un_agrégat)."""
    nom = " ".join(nom.replace("\xa0", " ").split())
    court = re.sub(r"\s+(aggr?\.|agg\.|s\.\s?l\.|sect\.)$", "", nom)
    return court, court != nom


def nombre(texte):
    try:
        return float(texte)
    except (TypeError, ValueError):
        return None


# --- construction ----------------------------------------------------------

def charger_wfo(db):
    index, taxons, infos, noms, parents = Index(), [], [], [], {}
    synonymes = []
    for r in lire_wfo():
        i, nom, statut = r["taxonID"], r["scientificName"].strip(), r["taxonomicStatus"].lower()
        if not i or not nom:
            ecarter("WFO", "ligne sans identifiant ou sans nom", r)
            continue
        if statut == "synonym":
            synonymes.append((i, nom, r["scientificNameAuthorship"], r["acceptedNameUsageID"],
                              r["nomenclaturalStatus"]))
            continue
        statut = "accepted" if statut == "accepted" else "unresolved"
        parents[i] = r["parentNameUsageID"]
        taxons.append((i, r["taxonRank"].lower()))
        infos.append((i, nom, statut, r["family"] or None, r["genus"] or None, r["majorGroup"] or None))
        noms.append((i, i, nom, r["scientificNameAuthorship"] or None, statut, "WFO"))
        if statut == "accepted":
            index.ajouter(index.acceptes, nom, i, r["nomenclaturalStatus"])
            index.noms[i] = nom
            index.auteurs[i] = r["scientificNameAuthorship"]
        else:
            index.autres.add(nom)
            index.non_verifies[nom].add(i)
    perdus = 0
    for i, nom, auteur, cible, validite in synonymes:
        if cible in index.noms:
            noms.append((i, cible, nom, auteur or None, "synonym", "WFO"))
            index.ajouter(index.synonymes, nom, cible, validite)
        else:
            perdus += 1
            ecarter("WFO", "synonyme sans nom accepté", {"taxonID": i, "scientificName": nom, "scientificNameAuthorship": auteur,
                                                        "acceptedNameUsageID": cible, "nomenclaturalStatus": validite})
    db.executemany("INSERT INTO taxon VALUES(?,?,?,0)",
                   ((i, rang, parents[i] if parents[i] in parents else None) for i, rang in taxons))
    db.executemany("INSERT INTO taxon_info VALUES(?,?,?,?,?,?)", infos)
    db.executemany("INSERT INTO taxon_name VALUES(?,?,?,?,?,?)", noms)
    print(f"WFO : {len(taxons)} taxons, {len(noms)} noms, {perdus} synonymes sans nom accepté écartés")
    return index


def charger_kew(index):
    """Noms de la World Checklist of Vascular Plants, pour départager les cas douteux de WFO."""
    acceptes, renvois = {}, defaultdict(set)
    with zipfile.ZipFile(RACINE / "data/raw/wcvp/wcvp.zip") as z, z.open("wcvp_names.csv") as brut:
        for l in csv.DictReader(io.TextIOWrapper(brut, encoding="utf-8", newline=""), delimiter="|", quoting=csv.QUOTE_NONE):
            if l["taxon_status"] == "Accepted":
                acceptes[l["plant_name_id"]] = (l["taxon_name"], l["taxon_authors"])
            elif l["accepted_plant_name_id"] and l["taxon_status"] not in ("Misapplied", "Illegitimate", "Invalid"):
                renvois[l["taxon_name"]].add(l["accepted_plant_name_id"])
    for nom, cibles in renvois.items():
        cibles = {acceptes[c] for c in cibles if c in acceptes}
        index.kew[nom] = next(iter(cibles)) if len(cibles) == 1 else None
    index.kew.update({nom: (nom, auteur) for nom, auteur in acceptes.values()})  # un nom accepté l'emporte
    print(f"Kew : {len(index.kew)} noms pour départager")


def charger_ellenberg(db, index):
    db.executemany("INSERT INTO context VALUES(?,?,?,NULL)", [
        ("ELL-PUBLIE", "Moyenne de valeurs publiées dans des flores régionales d'Europe ; bornes = minimum et maximum entre jeux", "Tichý et al. 2023"),
        ("ELL-ESTIME", "Valeur estimée par similarité de cooccurrence : espèce absente des jeux publiés", "Tichý et al. 2023"),
        ("ELL-AGREGAT", "Valeur d'un agrégat d'espèces proches, rattachée à l'espèce du même nom : approximation", "Tichý et al. 2023"),
    ])
    feuilles = lire_feuilles(ELL, {f[0] for f in FACTEURS})
    cibles, refus = {}, []
    tous = {nettoyer_nom(l["B"])[0] for l in feuilles["LIGHT"][2:] if l.get("B") and not nettoyer_nom(l["B"])[1]}
    for l in feuilles["LIGHT"][2:]:
        brut = l.get("B")
        if not brut:
            continue
        nom, agregat = nettoyer_nom(brut)
        if agregat and nom in tous:
            refus.append(("ELL", brut, "agrégat : l'espèce a déjà ses propres valeurs", None))
            continue
        taxon, mode, propose = index.chercher(nom)
        if taxon:
            cibles[brut] = (taxon, mode, agregat)
        else:
            refus.append(("ELL", brut, mode, propose))
    resume = defaultdict(lambda: {"v": {}, "x": set(), "e": set()})
    for feuille, colonne, libelle, bas, haut in FACTEURS:
        lignes = [l for l in feuilles[feuille][2:] if l.get("B")]
        valeurs = [v for l in lignes if (v := nombre(l.get("C"))) is not None]
        trait = "ELL-" + feuille
        db.execute("INSERT INTO trait_definition VALUES(?,?,?,?)", (
            trait, libelle, "indice de type Ellenberg",
            f"Indice ordinal, de « {bas} » à « {haut} » ; valeurs observées de {min(valeurs):.1f} à {max(valeurs):.1f}. "
            "« x » = espèce indifférente. Décrit l'optimum en végétation naturelle, pas une exigence de culture."))
        for l in lignes:
            if l["B"] not in cibles:
                continue
            brut = l.get("C", "NA")
            v = nombre(brut)
            if v is None and brut.lower() != "x":
                continue
            taxon, _, agregat = cibles[l["B"]]
            mini, maxi = nombre(l.get("E")), nombre(l.get("F"))
            estime = nombre(l.get("G")) is None
            contexte = "ELL-AGREGAT" if agregat else "ELL-ESTIME" if estime else "ELL-PUBLIE"
            db.execute("INSERT INTO measurement VALUES(?,?,?,?,?,?,?,?,?,?)", (
                f"{trait}-{l['A']}", taxon, trait, "ELL", contexte, brut,
                mini if mini is not None else v, maxi if maxi is not None else v, "indice", "derived"))
            fiche = resume[(taxon, l["B"])]
            if v is None:
                fiche["x"].add(colonne)
            else:
                # Les estimations statistiques descendent un peu sous 0 : la synthèse des auteurs les ramène à 0.
                fiche["v"][colonne] = round(max(v, 0.0), 2)
            if estime:
                fiche["e"].add(colonne)
    # Plusieurs noms source peuvent désigner le même taxon : on garde le nom accepté, sinon on s'abstient.
    par_taxon = defaultdict(list)
    for taxon, brut in resume:
        par_taxon[taxon].append(brut)
    conflits = 0
    for taxon, bruts in par_taxon.items():
        choix = bruts if len(bruts) == 1 else [b for b in bruts if cibles[b][1] == "accepté" or index.noms.get(taxon) == nettoyer_nom(b)[0]]
        if len(choix) != 1:
            conflits += 1
            refus += [("ELL", b, "plusieurs noms pour un même taxon : mesures gardées, résumé omis", index.noms.get(taxon)) for b in bruts]
            continue
        f = resume[(taxon, choix[0])]
        db.execute("INSERT INTO ecologie VALUES(?,?,?,?,?,?,?,?,?,?)", (
            taxon, *(f["v"].get(c) for c in COLONNES), ",".join(c for c in COLONNES if c in f["x"]),
            ",".join(c for c in COLONNES if c in f["e"]), int(cibles[choix[0]][2])))
    db.executemany("INSERT INTO nom_non_rattache VALUES(?,?,?,?)", refus)
    valeurs = {f[0]: {l["B"]: l for l in feuilles[f[0]][2:] if l.get("B")} for f in FACTEURS}
    for _, brut, raison, propose in refus:
        # Pour chaque facteur : valeur publiée ou estimée, puis minimum et maximum.
        donnee = {f: [l.get(c) for c in "CEF"] for f, v in valeurs.items() if (l := v.get(brut))}
        ecarter("ELL", raison, donnee, nom=brut, propose=propose)
    print(f"Ellenberg : {len(cibles)} noms rattachés, {len(refus)} signalés, {conflits} taxons en conflit")


def charger_habitats(db, index):
    """Fréquence, fidélité et dominance des espèces dans les habitats EUNIS."""
    colonnes = {"Constant": "frequence", "Diagnostic": "fidelite", "Dominant": "dominance"}
    habitats, especes = {}, defaultdict(dict)
    for l in lire_feuilles(FLV, {"Data"})["Data"][1:]:
        code = l["A"].strip()
        habitats[code] = l["B"].strip()
        especes[(code, " ".join(l["D"].split()))][colonnes[l["C"]]] = round(float(l["E"]), 1)
    db.executemany("INSERT INTO habitat VALUES(?,?,'FLV')", habitats.items())
    trouves = {}
    for brut in sorted({nom for _, nom in especes}):
        nom, agregat = nettoyer_nom(brut)
        taxon, raison, propose = index.chercher(nom)
        if taxon:
            trouves[brut] = (taxon, int(agregat))
        else:
            db.execute("INSERT INTO nom_non_rattache VALUES('FLV',?,?,?)", (brut, raison, propose))
            for (code, nom_source), v in especes.items():
                if nom_source == brut:
                    ecarter("FLV", "nom non rattaché : " + raison, {"habitat": code, **v}, nom=brut, propose=propose)
    db.executemany("INSERT INTO habitat_espece VALUES(?,?,?,?,?,?,?)", (
        (code, brut, *trouves[brut], v.get("frequence"), v.get("fidelite"), v.get("dominance"))
        for (code, brut), v in especes.items() if brut in trouves))
    total = len({nom for _, nom in especes})
    print(f"Habitats : {len(habitats)}, {len(trouves)} noms rattachés sur {total}")


def charger_noms_francais(db, index):
    n = 0
    for p in json.loads(T12.read_text(encoding="utf-8")):
        taxon, raison, propose = index.chercher(p["scientific_name"].replace(" x ", " × "))
        if taxon:
            n += db.execute("INSERT OR IGNORE INTO vernacular_name VALUES(?,?,'fr','T12')", (taxon, p["label"])).rowcount
        else:
            db.execute("INSERT OR IGNORE INTO nom_non_rattache VALUES('T12',?,?,?)", (p["scientific_name"], raison, propose))
            ecarter("T12", "nom non rattaché : " + raison, p, nom=p["scientific_name"], propose=propose)
    print(f"Noms français (tome 12) : {n}")


def construire():
    for f in (WFO, ELL, FLV):
        verifier_empreinte(f)
    temporaire = BASE.with_suffix(".tmp")
    temporaire.unlink(missing_ok=True)
    db = sqlite3.connect(temporaire)
    db.executescript((RACINE / "database/schema.sql").read_text(encoding="utf-8"))
    db.executescript((ICI / "complements.sql").read_text(encoding="utf-8"))
    db.execute("PRAGMA foreign_keys=OFF")  # vérifiées d'un coup à la fin
    db.executemany("INSERT INTO source VALUES(?,?,?,?,?,NULL)", [
        ("WFO", "World Flora Online, export Darwin Core", "https://www.worldfloraonline.org", "CC0 1.0", "2026-06-20"),
        ("ELL", "Tichý et al. 2023, Ellenberg-type indicator values for European vascular plant species",
         "https://doi.org/10.1111/jvs.13168", "À vérifier sur la notice Zenodo avant redistribution", "Zenodo v2, 2022-11-07"),
        ("FLV", "Chytrý et al., EUNIS-ESy, characteristic species combinations",
         "https://doi.org/10.5281/zenodo.4812736", "À vérifier sur la notice Zenodo avant redistribution", "2021-06-01"),
        ("T12", "PERMACULTURE, tome 12, catalogue candidat", None, "Tous droits réservés", "2026-12"),
    ])
    index = charger_wfo(db)
    charger_kew(index)
    charger_ellenberg(db, index)
    charger_habitats(db, index)
    charger_noms_francais(db, index)
    import sources  # ici et non en tête : sources.py utilise ce module
    verifier_telechargements()
    sources.charger(db, index)
    print(f"Données écartées : {terminer()}, gardées dans database/plantes.ecartees/")
    db.commit()
    erreurs = db.execute("PRAGMA foreign_key_check").fetchmany(5)
    if erreurs or db.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
        sys.exit(f"Base incohérente : {erreurs}")
    db.execute("ANALYZE")
    db.commit()
    db.close()
    temporaire.replace(BASE)
    print(f"Base écrite : {BASE.relative_to(RACINE)} ({BASE.stat().st_size / 1e6:.0f} Mo)")


# --- consultation ----------------------------------------------------------

def ouvrir():
    if not BASE.exists():
        sys.exit("Base absente : lancez d'abord « python3 plantes.py construire ».")
    db = sqlite3.connect(f"{BASE.as_uri()}?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    return db


def trouver(db, nom):
    """Trouve un taxon par nom scientifique, synonyme ou nom français."""
    nom = NOMS_RELUS.get(nom, nom)
    import sources
    for forme in sources.formes(nom[:1].upper() + nom[1:]):  # « Malus domestica » pour « Malus × domestica »
        if "×" in forme and "×" not in nom and db.execute("SELECT 1 FROM taxon_name WHERE name=? AND status='accepted'", (forme,)).fetchone() \
                and not db.execute("SELECT 1 FROM taxon_name WHERE name=? AND status<>'unresolved'", (nom,)).fetchone():
            nom = forme
    lignes = db.execute("SELECT DISTINCT taxon_id, status FROM taxon_name WHERE name=? COLLATE NOCASE", (nom,)).fetchall()
    fr = db.execute("SELECT DISTINCT taxon_id FROM vernacular_name WHERE name=? COLLATE NOCASE", (nom,)).fetchall()
    for ids in (*({l["taxon_id"] for l in lignes if l["status"] == s} for s in ("accepted", "synonym", "unresolved")), {l[0] for l in fr}):
        if len(ids) > 1:  # l'espèce plutôt que ses propres sous-espèces
            noms = dict(db.execute(f"SELECT taxon_id, name FROM taxon_info WHERE taxon_id IN ({','.join('?' * len(ids))})", tuple(ids)))
            ids = {i for i in ids if not any(noms[i].startswith(n + " ") for j, n in noms.items() if j != i)}
        if len(ids) > 1:
            choix = db.execute(f"SELECT name, family FROM taxon_info WHERE taxon_id IN ({','.join('?' * len(ids))}) ORDER BY name", tuple(ids))
            sys.exit(f"« {nom} » désigne plusieurs plantes. Précisez le nom scientifique :\n" + "\n".join(f"  {a}  ({b})" for a, b in choix))
        if ids:
            return ids.pop()
    proches = [l[0] for l in db.execute(
        "SELECT name FROM (SELECT name FROM taxon_info WHERE name LIKE ? AND status='accepted' UNION "
        "SELECT name FROM vernacular_name WHERE name LIKE ?) ORDER BY length(name) LIMIT 12", (f"%{nom}%", f"%{nom}%"))]
    sys.exit(f"« {nom} » introuvable." + (f" Proches : {', '.join(proches)}" if proches else ""))


def fiche(nom):
    db = ouvrir()
    t = trouver(db, nom)
    i = db.execute("SELECT * FROM taxon_info JOIN taxon ON id=taxon_id WHERE taxon_id=?", (t,)).fetchone()
    print(f"{i['name']}  [{t}]\nFamille : {i['family'] or 'inconnue'} · rang : {i['rank']} · statut : {i['status']}")
    fr = [l[0] for l in db.execute("SELECT name FROM vernacular_name WHERE taxon_id=?", (t,))]
    print("Nom français :", ", ".join(fr) or "inconnu")
    syn = [l[0] for l in db.execute(
        "SELECT DISTINCT name FROM taxon_name WHERE taxon_id=? AND status='synonym' ORDER BY name", (t,))]
    print(f"Synonymes : {len(syn)}" + (f" ({', '.join(syn[:5])}…)" if syn else ""))
    connus = 0
    for feuille, _, libelle, bas, haut in FACTEURS:
        ms = db.execute("SELECT * FROM measurement WHERE taxon_id=? AND trait_id=?", (t, "ELL-" + feuille)).fetchall()
        connus += bool(ms)
        for m in ms:
            v = nombre(m["raw_value"])
            valeur = "indifférente" if v is None else f"{v:.1f}"
            note = {"ELL-ESTIME": " · estimé", "ELL-AGREGAT": " · agrégat d'espèces"}.get(m["context_id"], "")
            etendue = f" [{m['value_low']:g} à {m['value_high']:g}]" if m["value_low"] != m["value_high"] else ""
            print(f"  {libelle:<17}{valeur}{etendue}  ({bas} → {haut}){note}")
        if not ms:
            print(f"  {libelle:<17}inconnu")
    for l in habitats_de(db, t)[:5]:
        print(f"  Habitat {l['code']} : {l['name']} ({l['frequence']:g} % des relevés)")
    print(f"Milieu renseigné : {connus}/{len(FACTEURS)}")
    import conseil
    conseil.suite_fiche(db, t)


def habitats_de(db, taxon):
    return db.execute("SELECT code, name, max(frequence) AS frequence FROM habitat_espece JOIN habitat ON code=habitat_code "
                      "WHERE taxon_id=? AND frequence IS NOT NULL GROUP BY code ORDER BY 3 DESC, code", (taxon,)).fetchall()


def voisines(nom, limite):
    """Plantes fréquentes dans les mêmes habitats, puis plantes qui dominent ces habitats."""
    db = ouvrir()
    t = trouver(db, nom)
    miens = habitats_de(db, t)
    if not miens:
        sys.exit("Aucun habitat connu pour cette plante : elle n'y atteint pas le seuil de fréquence publié (environ 10 %),"
                 " ou son nom n'a pas pu être rattaché.")
    print("Habitats où la plante est fréquente :")
    for l in miens:
        print(f"  {l['code']:<7}{l['frequence']:>4g} %  {l['name']}")
    # Score : somme, sur les habitats communs, du produit des fréquences. Il suppose les présences indépendantes.
    lignes = db.execute("""
        WITH f AS (SELECT habitat_code h, taxon_id t, max(frequence) v FROM habitat_espece WHERE frequence IS NOT NULL GROUP BY 1,2)
        SELECT i.name, i.family, count(*) AS communs, max(b.v) AS maxi, sum(a.v*b.v) AS score
        FROM f a JOIN f b ON a.h=b.h AND b.t<>a.t JOIN taxon_info i ON i.taxon_id=b.t
        WHERE a.t=? GROUP BY b.t ORDER BY score DESC, i.name LIMIT ?""", (t, limite)).fetchall()
    print(f"\n{'Plante':<34}{'Famille':<18}{'habitats communs':>17}{'fréquence max':>15}")
    for l in lignes:
        print(f"{l['name']:<34}{l['family'] or '':<18}{l['communs']:>17}{l['maxi']:>13g} %")
    dominantes = db.execute("""
        SELECT h.habitat_code, i.name, max(h.dominance) AS d FROM habitat_espece h JOIN taxon_info i USING(taxon_id)
        WHERE h.dominance IS NOT NULL AND h.taxon_id<>? AND h.habitat_code IN
          (SELECT habitat_code FROM habitat_espece WHERE taxon_id=? AND frequence IS NOT NULL)
        GROUP BY 1, h.taxon_id ORDER BY d DESC, i.name""", (t, t)).fetchall()
    print("\nPlantes qui dominent souvent ces habitats :" + ("" if dominantes else " aucune au seuil publié (25 % des relevés)"))
    for l in dominantes:
        print(f"  {l['name']} : dans {l['d']:g} % des relevés de {l['habitat_code']}")
    print("\nFréquentes dans les mêmes habitats : cela ne prouve ni entraide, ni concurrence, ni présence côte à côte."
          "\nUne plante dominante est une piste de concurrente, pas une preuve.")


def ecart(a, b):
    """Distance entre deux intervalles ; 0 s'ils se recouvrent."""
    return max(a[0] - b[1], b[0] - a[1], 0.0)


def milieux(db):
    """{taxon: {facteur: (bas, haut)}} : l'optimum, ou l'étendue si la plante est indifférente."""
    resultat = defaultdict(dict)
    for l in db.execute("SELECT * FROM ecologie"):
        for c in COLONNES:
            if l[c] is not None:
                resultat[l["taxon_id"]][c] = (l[c], l[c])
    noms = {"ELL-" + f[0]: f[1] for f in FACTEURS}
    for l in db.execute("SELECT m.* FROM measurement m JOIN ecologie USING(taxon_id) WHERE lower(raw_value)='x' AND value_low IS NOT NULL"):
        resultat[l["taxon_id"]].setdefault(noms[l["trait_id"]], (l["value_low"], l["value_high"]))
    return resultat


def cohabiter(nom, limite):
    db = ouvrir()
    t = trouver(db, nom)
    tous = milieux(db)
    moi = tous.pop(t, None)
    if not moi:
        sys.exit("Milieu de vie inconnu pour cette plante : comparaison impossible.")
    infos = {l["taxon_id"]: l for l in db.execute("SELECT i.* FROM taxon_info i JOIN ecologie USING(taxon_id)")}
    resultats = []
    for autre, milieu in tous.items():
        communs = [c for c in COLONNES if c in moi and c in milieu]
        # Sans lumière ni humidité comparables, le rapprochement n'a pas de sens.
        if len(communs) < 5 or "lumiere" not in communs or "humidite" not in communs:
            continue
        ecarts = [ecart(moi[c], milieu[c]) for c in communs]
        vagues = [c for c in communs if milieu[c][0] != milieu[c][1]]
        # Une plante indifférente à la lumière ou à l'eau passe après celles dont l'optimum concorde.
        rang = len({"lumiere", "humidite"} & set(vagues))
        resultats.append((rang, max(ecarts), sum(ecarts) / len(ecarts), infos[autre]["name"], infos[autre]["family"] or "",
                          ", ".join(vagues), ", ".join(c for c in COLONNES if c not in communs)))
    print(f"{'Plante':<34}{'Famille':<18}{'écart max':>9}{'moyen':>7}  indifférente à / inconnu")
    for _, maxi, moyen, plante, famille, vagues, manque in sorted(resultats)[:limite]:
        print(f"{plante:<34}{famille:<18}{maxi:>9.1f}{moyen:>7.2f}  {vagues or '-'}{' / inconnu : ' + manque if manque else ''}")
    print(f"\n{len(resultats)} plantes comparées. Même milieu de vie : elles PEUVENT cohabiter."
          "\nCela ne prouve ni entraide ni absence de concurrence.")


def stats():
    db = ouvrir()
    un = lambda q: f"{db.execute(q).fetchone()[0]:,}".replace(",", " ")
    for libelle, q in (
        ("Espèces acceptées", "SELECT count(*) FROM taxon JOIN taxon_info ON id=taxon_id WHERE rank='species' AND status='accepted'"),
        ("Taxons (tous rangs)", "SELECT count(*) FROM taxon"),
        ("Synonymes", "SELECT count(*) FROM taxon_name WHERE status='synonym'"),
        ("Taxons avec milieu de vie", "SELECT count(*) FROM ecologie"),
        ("  dont les 6 facteurs connus", "SELECT count(*) FROM (SELECT taxon_id FROM measurement WHERE source_id='ELL' GROUP BY 1 HAVING count(DISTINCT trait_id)=6)"),
        ("Mesures", "SELECT count(*) FROM measurement"),
        ("Habitats", "SELECT count(*) FROM habitat"),
        ("Taxons relevés en habitat", "SELECT count(DISTINCT taxon_id) FROM habitat_espece"),
        ("Noms français", "SELECT count(*) FROM vernacular_name"),
        ("Effets mesurés entre plantes", "SELECT count(*) FROM effet"),
        ("Relations avec d'autres êtres vivants", "SELECT count(*) FROM relation_vivante"),
        ("Molécules", "SELECT count(*) FROM compose"),
        ("Noms source signalés", "SELECT count(*) FROM nom_non_rattache")):
        print(f"{libelle:<40}{un(q):>10}")
    for l in db.execute("SELECT source_id, reason, count(*) FROM nom_non_rattache GROUP BY 1,2 ORDER BY 3 DESC"):
        print(f"    {l[0]} · {l[1]} : {l[2]}")


def main():
    p = argparse.ArgumentParser(description="Base locale des plantes")
    s = p.add_subparsers(dest="commande", required=True)
    s.add_parser("construire")
    s.add_parser("stats")
    s.add_parser("fiche").add_argument("nom")
    for commande in ("cohabiter", "voisines"):
        c = s.add_parser(commande)
        c.add_argument("nom")
        c.add_argument("--limite", type=int, default=20)
    c = s.add_parser("associer")
    c.add_argument("nom")
    c.add_argument("--limite", type=int, default=12)
    c.add_argument("--toutes", action="store_true", help="aussi les plantes non cultivées, absentes de France, et les arbres")
    c = s.add_parser("concurrentes")
    c.add_argument("nom")
    c.add_argument("--limite", type=int, default=12)
    c = s.add_parser("paire")
    c.add_argument("nom")
    c.add_argument("autre")
    a = p.parse_args()
    if a.commande in ("associer", "concurrentes", "paire"):
        import conseil
        if a.commande == "associer":
            conseil.associer(a.nom, a.limite, a.toutes)
        elif a.commande == "concurrentes":
            conseil.concurrentes(a.nom, a.limite)
        else:
            conseil.paire(a.nom, a.autre)
        return
    if a.commande == "construire":
        construire()
    elif a.commande == "stats":
        stats()
    elif a.commande == "fiche":
        fiche(a.nom)
    elif a.commande == "cohabiter":
        cohabiter(a.nom, a.limite)
    else:
        voisines(a.nom, a.limite)


if __name__ == "__main__":
    main()
