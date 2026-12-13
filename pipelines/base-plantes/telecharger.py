#!/usr/bin/env python3
"""Télécharge les sources ouvertes dans data/raw/. N'écrase jamais un fichier existant.

  python3 telecharger.py                 toutes les sources
  python3 telecharger.py groot globi     seulement ces dossiers
  python3 telecharger.py permapeople     nécessite PERMAPEOPLE_KEY_ID et PERMAPEOPLE_KEY_SECRET dans .env

Chaque fichier est consigné dans data/manifests/telechargements.tsv (empreinte, date, licence, adresse).
"""
import hashlib
import json
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
BRUT = RACINE / "data/raw"
MANIFESTE = RACINE / "data/manifests/telechargements.tsv"
AGENT = "base-plantes/1.0 (script de recherche local)"

GITHUB = "https://raw.githubusercontent.com/"
FIGSHARE = "https://ndownloader.figshare.com/files/"


def zenodo(numero, *fichiers):
    return [(f.replace("/", "_"), f"https://zenodo.org/api/records/{numero}/files/{urllib.request.quote(f)}/content") for f in fichiers]


# dossier : (licence annoncée par la source, fichiers)
SOURCES = {
    "groot": ("voir README (citer Guerrero-Ramírez et al. 2021)", [
        ("GRooTFullVersion.zip", GITHUB + "GRooT-Database/GRooT-Data/master/DataFiles/GRooTFullVersion.zip"),
        ("GRooTAggregateSpeciesVersion.zip", GITHUB + "GRooT-Database/GRooT-Data/master/DataFiles/GRooTAggregateSpeciesVersion.zip"),
        ("README.md", GITHUB + "GRooT-Database/GRooT-Data/master/README.md")]),
    "taxref": ("CC BY 4.0 (GBIF)", [("taxref-dwca.zip", "https://ipt.gbif.fr/archive.do?r=taxref")]),
    "griis-france": ("CC BY 4.0", [("griis-france-dwca.zip", "https://cloud.gbif.org/griis/archive.do?r=griis-france")]),
    "fungalroot": ("CC BY-NC 4.0", [("fungalroot-dwca.zip", "https://orphans.gbif.org/EE/744edc21-8dd2-474e-8a0b-b8c3d56a3c2d.232.zip")]),
    "nodulation": ("CC0", zenodo(4992585, "DataS1.zip")),
    "duke": ("CC0", [("Duke-Source-CSV.zip", FIGSHARE + "43363335"), ("dictionnaire.csv", FIGSHARE + "43363338")]),
    "lotus": ("CC BY 4.0", zenodo(19360665, "260413_frozen_metadata.csv.gz")),
    "tppt": ("CC BY 4.0 (Zenodo)", zenodo(15758276, "TPPT_database.xlsx")),
    "volatils": ("CC BY 4.0", zenodo(8413202, "Emissiondata_plants_GCIMS.csv")),
    "allelopathie": ("non précisée", [("donnees.csv", FIGSHARE + "24843662"), ("lisez-moi.docx", FIGSHARE + "43480344"),
                                      ("analyse.Rmd", FIGSHARE + "24845030")]),
    "retroaction-sol": ("non précisée", [("tableau-s1.xlsx", FIGSHARE + "14874749")]),
    "cultures-associees": ("Licence Ouverte Etalab 2.0", [
        (nom, f"https://entrepot.recherche.data.gouv.fr/api/access/datafile/{n}?format=original") for nom, n in
        (("base.csv", 667421), ("resume.csv", 667423), ("references.pdf", 638646), ("classification.xlsx", 667424), ("associations.xlsx", 667425))]),
    "competition": ("CC0", zenodo(4999444, "datapluscode.zip") + zenodo(
        4795849, "SheppardBrendelNeoBiota_CompeffectsRangesize.csv", "SheppardBrendelNeoBiota_ReadMe.xlsx", "SheppardBrendelNeoBiota_Experimentaldata.csv")
        + zenodo(4147030, "README_for_Data_PlantInteractionNetworks.csv", "Data_PlantInteractionNetworks.csv")
        + zenodo(4265797, "Data_Duarte_Oikos_2020.xlsx")),
    "mycodb": ("CC0", zenodo(4997160, "MycoDB_version4.csv", "README.txt")),
    "eive": ("CC BY 4.0", zenodo(7534792, "EIVE_Paper_1.0_SM_08.xlsx")),
    "perturbations": ("CC BY 4.0", zenodo(7116957, "legend.pdf", "disturbance_indicator_values.csv", "disturbance-habitat.xlsx")),
    "ecocrop": ("non précisée (données FAO)", [("EcoCrop_DB.csv", GITHUB + "OpenCLIM/ecocrop/main/EcoCrop_DB.csv")]),
    "wcvp": ("CC BY", [("wcvp.zip", "https://sftp.kew.org/pub/data-repositories/WCVP/wcvp.zip")]),
    "glonaf": ("CC BY 4.0", zenodo(17105725, "glonaf_flora2.csv", "glonaf_taxon_wcvp.csv", "glonaf_region.csv", "glonaf_list.csv", "glonaf_flora2_datadictionary.csv")),
    "eupollnet": ("CC BY 4.0", zenodo(15183272, "JoseBSL/EuPPollNet-v1.3.0.zip")),
    "austraits": ("CC BY 4.0", zenodo(24543275, "austraits-8.0.0-observed-means.csv.gz", "austraits-8.0.0-observed-means-dictionary.csv", "README.md")),
    "plantes-alimentaires": ("non précisée", [("wcfp-2026.zip", FIGSHARE + "71003193")]),
    "meteofrance": ("Licence Ouverte Etalab 2.0", [("MENSQ_15_previous-1950-2024.csv.gz", "https://meteofrance.s3.sbg.io.cloud.ovh.net/data/synchro_ftp/BASE/MENS/MENSQ_15_previous-1950-2024.csv.gz")]),
    "globi": ("CC0 ; citer les études d'origine", zenodo(22691479, "interactions.csv.gz", "datasets.tsv")),
}


def empreinte(fichier, algorithme="sha256"):
    h = hashlib.new(algorithme)
    with open(fichier, "rb") as f:
        while bloc := f.read(1 << 20):
            h.update(bloc)
    return h.hexdigest()


def consigner(fichier, licence, adresse):
    chemin = str(fichier.relative_to(RACINE))
    lignes = MANIFESTE.read_text(encoding="utf-8").splitlines() if MANIFESTE.exists() else ["sha256\tfichier\tdate\tlicence\tadresse"]
    if not any(l.split("\t")[1] == chemin for l in lignes):
        lignes.append("\t".join((empreinte(fichier), chemin, date.today().isoformat(), licence, adresse)))
        MANIFESTE.write_text("\n".join(lignes) + "\n", encoding="utf-8")


def md5_zenodo(adresse):
    """Empreinte annoncée par Zenodo, pour vérifier que le fichier est arrivé entier."""
    if "zenodo.org" not in adresse:
        return None
    with urllib.request.urlopen(urllib.request.Request(adresse.removesuffix("/content"), headers={"User-Agent": AGENT}), timeout=60) as r:
        return json.load(r)["checksum"].removeprefix("md5:")


def telecharger(dossier):
    licence, fichiers = SOURCES[dossier]
    erreurs = []
    for nom, adresse in fichiers:
        cible = BRUT / dossier / nom
        if not cible.exists():
            cible.parent.mkdir(parents=True, exist_ok=True)
            partiel = cible.with_name(nom + ".part")
            r = subprocess.run(["curl", "-fsSL", "-A", AGENT, "--retry", "5", "--retry-delay", "10", "-C", "-", "-o", str(partiel), adresse],
                               capture_output=True, text=True)
            if r.returncode:
                erreurs.append(f"{dossier}/{nom} : {r.stderr.strip()[:200]}")
                continue
            attendu = md5_zenodo(adresse)
            if attendu and empreinte(partiel, "md5") != attendu:
                erreurs.append(f"{dossier}/{nom} : empreinte différente de celle de Zenodo")
                continue
            partiel.rename(cible)
            time.sleep(1)
        consigner(cible, licence, adresse)
        print(f"{dossier}/{nom} : {cible.stat().st_size / 1e6:.1f} Mo", flush=True)
    return erreurs


def permapeople():
    """Toutes les fiches, page par page, puis les plantes compagnes de chaque fiche. Lecture seule."""
    env = dict(l.strip().split("=", 1) for l in (RACINE / ".env").read_text().splitlines() if "=" in l and not l.startswith("#"))
    entetes = {"x-permapeople-key-id": env["PERMAPEOPLE_KEY_ID"].strip("\"' "),
               "x-permapeople-key-secret": env["PERMAPEOPLE_KEY_SECRET"].strip("\"' "),
               "User-Agent": AGENT, "Accept": "application/json"}

    def lire(chemin):
        for essai in range(6):
            try:
                with urllib.request.urlopen(urllib.request.Request("https://permapeople.org/api" + chemin, headers=entetes), timeout=60) as r:
                    return json.load(r)
            except urllib.error.HTTPError as e:
                if e.code not in (429, 500, 502, 503, 504):
                    raise SystemExit(f"Permapeople refuse la requête {chemin} : HTTP {e.code}")
                attente = int(e.headers.get("Retry-After") or 0) or 10 * 2 ** essai
            except (urllib.error.URLError, TimeoutError):
                attente = 10 * 2 ** essai
            time.sleep(attente)
        raise SystemExit(f"Permapeople ne répond pas : {chemin}")

    dossier = BRUT / "permapeople"
    complet = dossier / "permapeople-complet.json"
    licence = "CC BY-SA 4.0, citer Permapeople.org, pas d'usage commercial de l'API"
    if not complet.exists():
        plantes, dernier = [], 0
        while True:
            page = lire(f"/plants?last_id={dernier}")
            plantes += page["plants"]
            p = page["pagination"]
            print(f"Permapeople : {len(plantes)}/{p['total']}", flush=True)
            if not p["has_more"]:
                break
            if p["last_id"] <= dernier:
                raise SystemExit("Pagination Permapeople incohérente")
            dernier = p["last_id"]
            time.sleep(1)
        if len({x["id"] for x in plantes}) != len(plantes) or abs(len(plantes) - p["total"]) > 5:
            raise SystemExit(f"Export incomplet : {len(plantes)} fiches pour {p['total']} annoncées")
        complet.write_text(json.dumps(plantes, ensure_ascii=False), encoding="utf-8")
    consigner(complet, licence, "https://permapeople.org/api/plants")

    # Une ligne par fiche : reprise possible après une interruption.
    journal, final = dossier / "compagnes.jsonl.part", dossier / "compagnes.jsonl"
    if not final.exists():
        faits = {json.loads(l)["id"] for l in journal.read_text().splitlines()} if journal.exists() else set()
        ids = [x["id"] for x in json.loads(complet.read_text(encoding="utf-8"))]
        with open(journal, "a", encoding="utf-8") as f:
            for n, i in enumerate(ids, 1):
                if i in faits:
                    continue
                compagnes, page = [], 1
                while True:
                    r = lire(f"/plants/{i}/companions?page={page}")
                    compagnes += [c["id"] for c in r["plants"]]
                    if page >= r["pagination"]["total_pages"]:
                        break
                    page += 1
                f.write(json.dumps({"id": i, "compagnes": compagnes}) + "\n")
                f.flush()
                if n % 500 == 0:
                    print(f"Compagnes : {n}/{len(ids)}", flush=True)
                time.sleep(0.5)
        journal.rename(final)
    consigner(final, licence, "https://permapeople.org/api/plants/<id>/companions")


def main():
    demandes = sys.argv[1:] or [*SOURCES, "permapeople"]
    inconnus = set(demandes) - set(SOURCES) - {"permapeople"}
    if inconnus:
        sys.exit(f"Source inconnue : {', '.join(sorted(inconnus))}. Connues : {', '.join([*SOURCES, 'permapeople'])}")
    erreurs = []
    for d in demandes:
        if d == "permapeople":
            permapeople()
        else:
            erreurs += telecharger(d)
    print("\n".join(["ERREURS :", *erreurs]) if erreurs else "Terminé sans erreur.")
    sys.exit(bool(erreurs))


if __name__ == "__main__":
    main()
