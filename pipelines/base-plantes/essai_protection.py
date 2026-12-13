#!/usr/bin/env python3
"""Essai sur une COPIE de la base : EPPO (ravageurs et maladies) et TAXREF v18 (présence en France). La base principale n'est jamais ouverte en écriture.

  python3 essai_protection.py ajouter        ajoute ou remplace les deux sources dans database/plantes.essai.sqlite

La fiche s'affiche avec « essai_sources.py fiche ». Aucun calcul d'association ne lit ces tables :
  hote_eppo         plante et ravageur ou maladie. « niveau » dit sur quoi porte l'observation : espèce, genre, famille ou rang supérieur.
                    Un lien de genre ou de famille ne prouve rien pour chaque espèce. « statut » garde les réserves d'EPPO, dont « non-hôte ».
  vecteur_eppo      vecteur d'une maladie, connu ou possible
  lutte_eppo        auxiliaire employé contre un ravageur, avec le même « niveau »
  reglement_eppo    listes de l'Union européenne et listes A1 et A2 d'EPPO. Information, pas un avis juridique
  nom_eppo          noms français d'EPPO, non relus, gardés à part
  statut_france     statut TAXREF par territoire. Une case vide de TAXREF n'est pas écrite : elle ne veut pas dire « absente »
"""
import csv
import io
import re
import sys
import zipfile
from collections import Counter, defaultdict

import ecarts
import essai_pladias as e
import plantes as p

EPPO = p.RACINE / "data/raw/eppo/EPPO.zip"
TAXREF = p.RACINE / "data/raw/taxref/TAXREF_v18_2025.zip"
NIVEAUX = ("espèce", "genre", "famille", "rang supérieur")
TABLES = """
CREATE TABLE hote_eppo(taxon_id TEXT NOT NULL REFERENCES taxon(id), organisme TEXT NOT NULL, code TEXT NOT NULL, regne TEXT, niveau TEXT NOT NULL CHECK(niveau IN ('espèce','genre','famille','rang supérieur')),
    statut TEXT NOT NULL, nom_source TEXT NOT NULL, reference TEXT, source_id TEXT NOT NULL REFERENCES source(id), PRIMARY KEY(taxon_id,code,niveau,statut,nom_source)) WITHOUT ROWID;
CREATE INDEX hote_eppo_organisme ON hote_eppo(organisme);
CREATE TABLE vecteur_eppo(maladie TEXT NOT NULL, vecteur TEXT NOT NULL, statut TEXT NOT NULL, reference TEXT, source_id TEXT NOT NULL REFERENCES source(id), PRIMARY KEY(maladie,vecteur,statut)) WITHOUT ROWID;
CREATE TABLE lutte_eppo(ravageur TEXT NOT NULL, auxiliaire TEXT NOT NULL, niveau TEXT NOT NULL CHECK(niveau IN ('espèce','genre','famille','rang supérieur')), reference TEXT, source_id TEXT NOT NULL REFERENCES source(id),
    PRIMARY KEY(ravageur,auxiliaire,niveau)) WITHOUT ROWID;
CREATE INDEX lutte_eppo_auxiliaire ON lutte_eppo(auxiliaire);
CREATE TABLE reglement_eppo(organisme TEXT NOT NULL, code TEXT, liste TEXT NOT NULL, groupe TEXT, annee TEXT, taxon_id TEXT REFERENCES taxon(id), source_id TEXT NOT NULL REFERENCES source(id));
CREATE TABLE nom_eppo(taxon_id TEXT NOT NULL REFERENCES taxon(id), nom TEXT NOT NULL, deja_connu INTEGER NOT NULL CHECK(deja_connu IN (0,1)), source_id TEXT NOT NULL REFERENCES source(id), PRIMARY KEY(taxon_id,nom)) WITHOUT ROWID;
CREATE TABLE statut_france(taxon_id TEXT NOT NULL REFERENCES taxon(id), territoire TEXT NOT NULL, statut TEXT NOT NULL, libelle TEXT NOT NULL, nom_source TEXT NOT NULL, source_id TEXT NOT NULL REFERENCES source(id),
    PRIMARY KEY(taxon_id,territoire,nom_source)) WITHOUT ROWID;
"""
STATUTS_HOTE = {"Major host": "hôte principal", "Host": "hôte", "Alternate": "hôte alternant", "Wild/Weed": "hôte sauvage ou adventice", "Experimental": "hôte en essai seulement",
                "Doubtful host": "hôte douteux", "Non-host": "non-hôte"}
RESERVES = ("hôte en essai seulement", "hôte douteux", "non-hôte")
STATUTS_VECTEUR = {"Known vector": "vecteur connu", "Potential vector": "vecteur possible"}
REGNES = {"Animalia": "animal", "Viruses and viroids": "virus ou viroïde", "Fungi": "champignon", "Bacteria": "bactérie", "Chromista": "oomycète ou proche", "Plantae": "plante", "Protista": "protiste", "Archaea": "archée"}
STATUTS = {"P": "présente, indigène ou origine indéterminée", "E": "endémique", "S": "subendémique", "C": "origine inconnue", "I": "introduite et établie", "J": "introduite envahissante",
           "M": "introduite, non établie ou seulement cultivée", "B": "occasionnelle", "D": "présence douteuse", "G": "ADN seulement", "Q": "mentionnée par erreur", "A": "absente",
           "W": "disparue", "X": "éteinte", "Z": "endémique éteinte", "Y": "introduite, puis disparue"}
TERRITOIRES = {"FR": "France métropolitaine", "GF": "Guyane", "MAR": "Martinique", "GUA": "Guadeloupe", "SM": "Saint-Martin", "SB": "Saint-Barthélemy", "SPM": "Saint-Pierre-et-Miquelon", "MAY": "Mayotte",
               "EPA": "îles Éparses", "REU": "La Réunion", "SA": "îles subantarctiques", "TA": "Terre Adélie", "TAAF": "Terres australes et antarctiques", "PF": "Polynésie française", "NC": "Nouvelle-Calédonie",
               "WF": "Wallis-et-Futuna", "CLI": "Clipperton"}


def separer(nom):
    """« Aonidia lauri (as Malus) » donne (« Aonidia lauri », « genre »). Un nom d'espèce entre parenthèses est un synonyme de l'hôte."""
    nom = " ".join(nom.split())
    m = re.search(r" \(as ([^()]+(?:\([^()]*\)[^()]*)?)\)$", nom)
    if not m:
        return nom, "espèce"
    vu = re.sub(r"^[x×] ", "", m[1].strip())
    if re.search(r" ", vu) and not re.search(r" (sp|spp)\.?$", vu):
        niveau = "espèce"
    elif re.search(r"(idae|aceae|oideae)$", vu):
        niveau = "famille"
    elif re.search(r"(ales|opsida|oidea|ptera|phyta)$", vu) or vu in ("Plantae", "Animalia", "Insecta", "Acarida", "Acari", "Arachnida", "Gastropoda", "Nematoda"):
        niveau = "rang supérieur"
    else:
        niveau = "genre"
    return nom[:m.start()], niveau


def propre(texte):
    return None if texte in (None, "", "null") else " ".join(texte.split())


def eppo(db, t):
    csv.field_size_limit(10**9)
    with zipfile.ZipFile(EPPO) as z:
        def table(nom):
            return csv.DictReader(io.TextIOWrapper(z.open(nom + ".csv"), encoding="utf-8-sig", newline=""))
        noms = {l["code_fiche"]: " ".join(l["prefname"].split()) for l in table("overview")}
        regnes = {l["code_fiche"]: l["prefname"] for l in table("taxonomy") if l["level"] == "1"}
        taxons = {}
        for l in table("pests"):     # quelques fiches citées n'ont pas de nom : on garde leur code
            noms.setdefault(l["code_fiche"], l["code_fiche"])
        for nom in ("vectors", "bca", "names"):
            for l in table(nom):
                noms.setdefault(l["code_fiche"], l["code_fiche"])

        def plante(code, ligne):
            """Taxon d'une fiche de plante. Le genre seul n'est jamais étendu à ses espèces."""
            if code not in taxons:
                if noms[code] == code:
                    taxons[code] = None, "fiche EPPO sans nom"
                    return ecarts.ecarter("EPPO", "fiche EPPO sans nom", ligne)
                cherche, info = e.nom_utilisable(re.sub(r"\bssp\.", "subsp.", noms[code]))
                taxons[code] = (t("EPPO", cherche), "nom non rattaché à WFO") if cherche else (None, "hôte au niveau du " + info)
            taxon, raison = taxons[code]
            if not taxon:
                ecarts.ecarter("EPPO", raison, ligne)
            return taxon

        liens = defaultdict(dict)
        for l in table("pests"):
            if regnes.get(l["code_fiche"]) != "Plantae":
                ecarts.ecarter("EPPO", "hôte qui n'est pas une plante", {"hote": noms[l["code_fiche"]], "organisme": l["prefname"]})
                continue
            ligne = {"hote": noms[l["code_fiche"]], "organisme": l["prefname"], "statut": l["class_label"]}
            if taxon := plante(l["code_fiche"], ligne):
                organisme, niveau = separer(l["prefname"])
                cle = (taxon, organisme, l["eppocode"], REGNES[regnes[l["eppocode"]]] if l["eppocode"] in regnes else None, niveau, STATUTS_HOTE[l["class_label"]], noms[l["code_fiche"]])
                if r := propre(l["bibref"]):
                    liens[cle][r] = True
                else:
                    liens[cle]
        db.executemany("INSERT OR IGNORE INTO hote_eppo VALUES(?,?,?,?,?,?,?,?,'EPPO')", ((*c, " | ".join(r) or None) for c, r in liens.items()))
        db.executemany("INSERT OR IGNORE INTO vecteur_eppo VALUES(?,?,?,?,'EPPO')",
                       ((noms[l["code_fiche"]], separer(l["prefname"])[0], STATUTS_VECTEUR[l["vectorclass_label"]], propre(l["bibref"])) for l in table("vectors")))
        db.executemany("INSERT OR IGNORE INTO lutte_eppo VALUES(?,?,?,?,'EPPO')", ((noms[l["code_fiche"]], *separer(l["prefname"]), propre(l["bibref"])) for l in table("bca")))

        def regle(organisme, code, liste, groupe=None, annee=None):
            taxon = None
            if regnes.get(code) == "Plantae":
                taxon = plante(code, {"organisme": organisme, "liste": liste})
            db.execute("INSERT INTO reglement_eppo VALUES(?,?,?,?,?,?,'EPPO')", (organisme, code or None, liste, groupe, annee, taxon))
        for l in table("EU"):
            regle(l["organisme"], l["code"], "UE : " + l["liste"], l["groupe"] or None, l["annee_ajout"] or None)
        for liste in ("a1", "a2"):
            for l in table(liste):
                if l["codes_cites"]:     # les autres lignes sont des titres
                    codes = dict.fromkeys(l["codes_cites"].split("|"))
                    regle(" ".join(l["texte_integral"].split()), next(iter(codes)) if len(codes) == 1 else None, "EPPO " + liste.upper())
        connus = {(a, b.lower()) for a, b in db.execute("SELECT taxon_id, name FROM vernacular_name WHERE language='fr'")}
        for l in table("names"):
            if l["lang_iso"] == "fr" and regnes.get(l["code_fiche"]) == "Plantae":
                nom = " ".join(l["fullname"].split())
                if taxon := plante(l["code_fiche"], {"plante": noms[l["code_fiche"]], "nom français": nom}):
                    db.execute("INSERT OR IGNORE INTO nom_eppo VALUES(?,?,?,'EPPO')", (taxon, nom, (taxon, nom.lower()) in connus))


def taxref(db, t):
    with zipfile.ZipFile(TAXREF) as z, z.open("TAXREFv18.txt") as brut:
        for l in csv.DictReader(io.TextIOWrapper(brut, encoding="utf-8-sig", newline=""), delimiter="\t"):
            if l["REGNE"] != "Plantae" or l["CD_NOM"] != l["CD_REF"] or l["RANG"] not in ("ES", "SSES", "VAR"):
                continue
            statuts = {k: l[k].strip() for k in TERRITOIRES if l[k].strip()}
            if not statuts:
                continue
            ligne = {"cd_nom": l["CD_NOM"], "nom": l["NOM_COMPLET"], "statuts": statuts}
            cherche, raison = e.nom_utilisable(l["LB_NOM"])
            if not cherche:     # une nothosous-espèce n'est pas l'espèce
                ecarts.ecarter("TAXREF18", raison, ligne)
            elif taxon := t("TAXREF18", cherche, ligne):
                db.executemany("INSERT OR IGNORE INTO statut_france VALUES(?,?,?,?,?,'TAXREF18')", ((taxon, TERRITOIRES[k], s, STATUTS[s], l["LB_NOM"]) for k, s in statuts.items()))


def ajouter():
    db, temporaire, t = e.ouvrir_copie()
    for table in re.findall(r"CREATE TABLE (\w+)", TABLES):
        db.execute(f"DROP TABLE IF EXISTS {table}")
    db.execute("DELETE FROM nom_non_rattache WHERE source_id IN ('EPPO','TAXREF18')")
    db.execute("DELETE FROM source WHERE id IN ('EPPO','TAXREF18')")
    db.executescript(TABLES)
    db.execute("PRAGMA foreign_keys=ON")
    db.executemany("INSERT INTO source VALUES(?,?,?,?,?,'2026-12-13')", (
        ("EPPO", "EPPO Global Database, copie archivée par des tiers", "https://gd.eppo.int", "Licence ouverte confirmée pour les codes EPPO seulement : usage local, vérifier avant toute publication", "Zenodo 23047175, 2026-09-29"),
        ("TAXREF18", "TAXREF v18, référentiel taxonomique national (PatriNat, MNHN), statuts par territoire", "https://inpn.mnhn.fr", "À vérifier sur le site de l'INPN ; citer TAXREF v18.0", "18.0, 2025-01-09")))
    eppo(db, t)
    taxref(db, t)
    for requete in ("SELECT 'EPPO, niveau '||niveau, count(*), count(DISTINCT taxon_id), count(DISTINCT organisme) FROM hote_eppo GROUP BY niveau", "SELECT 'statut '||statut, count(*) FROM hote_eppo GROUP BY statut",
                    "SELECT 'vecteurs', count(*) FROM vecteur_eppo", "SELECT 'lutte, niveau '||niveau, count(*) FROM lutte_eppo GROUP BY niveau", "SELECT liste, count(*), count(taxon_id) FROM reglement_eppo GROUP BY 1",
                    "SELECT 'noms français', count(*), sum(1-deja_connu) FROM nom_eppo", "SELECT 'TAXREF '||libelle, count(*), count(DISTINCT taxon_id) FROM statut_france WHERE territoire='France métropolitaine' GROUP BY 1",
                    "SELECT 'TAXREF '||territoire, count(*) FROM statut_france WHERE statut IN ('P','E','S','C','I','J') GROUP BY 1"):
        for l in db.execute(requete):
            print("  " + " | ".join(map(str, l)))
    print("Écartées :", {s: dict(ecarts._comptes[s]) for s in ("EPPO", "TAXREF18")})
    e.fermer_copie(db, temporaire)


def afficher_statut(db, taxon):
    lignes = db.execute("SELECT territoire, libelle, nom_source FROM statut_france WHERE taxon_id=? AND statut<>'A' ORDER BY territoire<>'France métropolitaine', territoire", (taxon,)).fetchall()
    plusieurs = len({l["nom_source"] for l in lignes}) > 1
    for l in lignes:
        print(f"  {l['territoire']} : {l['libelle']}" + (f" (sous le nom {l['nom_source']})" if plusieurs else ""))
    if not lignes:
        print("  Aucune donnée.")


def afficher_eppo(db, taxon, maximum=12):
    lignes = db.execute("SELECT organisme, regne, niveau, statut FROM hote_eppo WHERE taxon_id=? ORDER BY organisme", (taxon,)).fetchall()
    directs = [l for l in lignes if l["niveau"] == "espèce"]
    surs = [l for l in directs if l["statut"] not in RESERVES]
    if not lignes:
        print("  Aucune donnée.")
        return
    groupes = defaultdict(dict)
    for l in sorted(surs, key=lambda l: l["statut"] != "hôte principal"):
        groupes[l["regne"] or "non précisé"].setdefault(l["organisme"], l["statut"])
    for regne, organismes in sorted(groupes.items(), key=lambda x: -len(x[1])):
        montres = [o + (" (hôte principal)" if s == "hôte principal" else "") for o, s in list(organismes.items())[:maximum]]
        print(f"  {regne}, {len(organismes)} : {', '.join(montres)}" + (", …" if len(organismes) > maximum else ""))
    for statut in RESERVES:
        if v := sorted({l["organisme"] for l in directs if l["statut"] == statut}):
            print(f"  {statut}, {len(v)} : {', '.join(v[:maximum])}" + (", …" if len(v) > maximum else ""))
    autres = Counter(l["niveau"] for l in lignes if l["niveau"] != "espèce")
    if autres:
        print("  Non prouvés pour cette espèce : " + ", ".join(f"{n} liens au niveau « {k} »" for k, n in autres.items()))
    for l in db.execute("SELECT DISTINCT liste FROM reglement_eppo WHERE taxon_id=?", (taxon,)):
        print(f"  Réglementation, à vérifier dans les textes en vigueur : {l['liste']}")


if __name__ == "__main__":
    ajouter() if sys.argv[1:] == ["ajouter"] else sys.exit(__doc__)
