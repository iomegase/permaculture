#!/usr/bin/env python3
"""Essai sur une COPIE de la base : sol (SoilGrids), climat mesuré (stations Météo-France) et climat modélisé (WorldClim). La base principale n'est jamais ouverte en écriture.

  python3 essai_milieu.py ajouter          ajoute ou remplace sol et climat dans database/plantes.essai.sqlite
  python3 essai_milieu.py lieu             sol et climat estimés du lieu
  python3 essai_milieu.py croiser          plantes cultivées dont les besoins (EcoCrop) correspondent au lieu

Tables : lieu, sol_maille (cellules de 250 m environ dans la commune), climat_maille (mailles de 13 x 18 km, France et voisinage), milieu_variable (libellés et unités), climat_station (normales 1991-2020 calculées sur les relevés mensuels).
Le climat du lieu vient des stations. WorldClim reste dans la base mais ne décrit pas la commune : il y donne 792 mm de pluie quand la station en mesure 1147.
Le sol est une estimation de modèle : elle ne remplace pas une analyse.
Règles du croisement : pH médian du sol de surface et température moyenne des trois mois les plus chauds (station), comparés aux plages optimale et supportée d'EcoCrop.
Ni le gel ni la pluie ne servent à trier : le climat moyen ne donne pas les gelées extrêmes, et l'arrosage change tout.
"""
import csv
import gzip
import io
import json
import math
import statistics
import sys
import zipfile

import essai_pladias as e
import plantes as p

SOL = p.RACINE / "data/raw/soilgrids/SoilGrids-Cantal.zip"
CLIMAT = p.RACINE / "data/raw/worldclim/WorldClim-55.zip"
METEO = p.RACINE / "data/raw/meteofrance/MENSQ_15_previous-1950-2024.csv.gz"
LIEU = ("Champs-sur-Tarentaine-Marchal (15038)", 2.6039, 45.40417)   # centre de la commune selon PatriNat
PERIODE = (1991, 2020)
STATION_PLUIE = "15038001"          # dans la commune, à 501 m ; elle ne mesure pas la température
STATION_TEMPERATURE = "15169001"    # Saignes : la plus proche du département avec 30 ans de température, altitude voisine (533 m)
TABLES = """
CREATE TABLE climat_station(station TEXT NOT NULL, nom TEXT NOT NULL, altitude REAL NOT NULL, distance_km REAL NOT NULL, variable TEXT NOT NULL PRIMARY KEY, valeur REAL NOT NULL, unite TEXT NOT NULL, periode TEXT NOT NULL,
    source_id TEXT NOT NULL REFERENCES source(id)) WITHOUT ROWID;
CREATE TABLE lieu(id TEXT PRIMARY KEY, longitude REAL NOT NULL, latitude REAL NOT NULL);
CREATE TABLE milieu_variable(id TEXT PRIMARY KEY, libelle TEXT NOT NULL, unite TEXT NOT NULL, source_id TEXT NOT NULL REFERENCES source(id));
CREATE TABLE sol_maille(lieu TEXT NOT NULL REFERENCES lieu(id), longitude REAL NOT NULL, latitude REAL NOT NULL, variable TEXT NOT NULL REFERENCES milieu_variable(id), profondeur TEXT NOT NULL, valeur REAL NOT NULL,
    source_id TEXT NOT NULL REFERENCES source(id), PRIMARY KEY(lieu,variable,profondeur,longitude,latitude)) WITHOUT ROWID;
CREATE TABLE climat_maille(longitude REAL NOT NULL, latitude REAL NOT NULL, variable TEXT NOT NULL REFERENCES milieu_variable(id), valeur REAL NOT NULL, source_id TEXT NOT NULL REFERENCES source(id),
    PRIMARY KEY(longitude,latitude,variable)) WITHOUT ROWID;
"""
SOLS = {"phh2o": "pH du sol (eau)", "clay": "Argile", "silt": "Limon", "sand": "Sable", "soc": "Carbone organique", "nitrogen": "Azote total", "cec": "Capacité d'échange (réserve en minéraux)",
        "cfvo": "Cailloux", "bdod": "Densité apparente", "ocd": "Densité de carbone organique", "ocs": "Stock de carbone organique"}
CLIMATS = {"BIO01": "Température moyenne annuelle", "BIO02": "Écart moyen entre jour et nuit", "BIO03": "Isothermie", "BIO04": "Saisonnalité des températures", "BIO05": "Maximum moyen du mois le plus chaud",
           "BIO06": "Minimum moyen du mois le plus froid", "BIO07": "Amplitude annuelle", "BIO08": "Température du trimestre le plus humide", "BIO09": "Température du trimestre le plus sec",
           "BIO10": "Température du trimestre le plus chaud", "BIO11": "Température du trimestre le plus froid", "BIO12": "Pluie annuelle", "BIO13": "Pluie du mois le plus humide", "BIO14": "Pluie du mois le plus sec",
           "BIO15": "Saisonnalité des pluies", "BIO16": "Pluie du trimestre le plus humide", "BIO17": "Pluie du trimestre le plus sec", "BIO18": "Pluie du trimestre le plus chaud", "BIO19": "Pluie du trimestre le plus froid"}
MENSUELS = {"solar_radiation": "Rayonnement solaire", "water_vapor": "Pression de vapeur", "wind_speed": "Vent"}


def table(z, nom):
    return list(csv.DictReader(io.StringIO(z.read(nom).decode("utf-8-sig"))))


def libelle_climat(code):
    if code in CLIMATS:
        return CLIMATS[code]
    nom, mois = code.rsplit("_", 1)
    return f"{MENSUELS[nom]}, {e.MOIS[int(mois) - 1]}"


def moyennes_mensuelles(releves, mesure):
    """Moyenne de chaque mois sur la période. Refuse un mois connu moins de 24 années sur 30."""
    r = []
    for mois in range(1, 13):
        v = [releves[cle] for a in range(PERIODE[0], PERIODE[1] + 1) if (cle := (f"{a}{mois:02}", mesure)) in releves]
        if len(v) < 24:
            raise ValueError(f"{mesure}, {e.MOIS[mois - 1]} : {len(v)} années seulement")
        r.append(statistics.mean(v))
    return r


def normales():
    """[(station, nom, altitude, distance en km, variable, valeur, unité)] d'après les relevés mensuels. Les valeurs douteuses (code 2) sont écartées."""
    infos, releves = {}, {STATION_PLUIE: {}, STATION_TEMPERATURE: {}}
    with gzip.open(METEO, "rt", encoding="utf-8") as f:
        for l in csv.DictReader(f, delimiter=";"):
            s = l["NUM_POSTE"].strip()
            if s in releves and PERIODE[0] <= int(l["AAAAMM"][:4]) <= PERIODE[1]:
                infos[s] = l["NOM_USUEL"].strip(), float(l["ALTI"]), math.hypot((float(l["LON"]) - LIEU[1]) * 111.3 * math.cos(math.radians(LIEU[2])), (float(l["LAT"]) - LIEU[2]) * 111.2)
                for mesure in ("RR", "TN", "TM"):
                    if l[mesure].strip() and l["Q" + mesure].strip() != "2":
                        releves[s][l["AAAAMM"], mesure] = float(l[mesure])
    tm = moyennes_mensuelles(releves[STATION_TEMPERATURE], "TM")
    valeurs = ((STATION_PLUIE, "PLUIE", sum(moyennes_mensuelles(releves[STATION_PLUIE], "RR")), "mm"),
               (STATION_TEMPERATURE, "ETE", max(statistics.mean(tm[i:i + 3]) for i in range(10)), "°C"),
               (STATION_TEMPERATURE, "MIN_HIVER", min(moyennes_mensuelles(releves[STATION_TEMPERATURE], "TN")), "°C"))
    return [(s, *infos[s], variable, round(v, 1), unite) for s, variable, v, unite in valeurs]


def ajouter():
    mesures = normales()
    with zipfile.ZipFile(SOL) as z:
        unites = {l["fichier"].split("_")[0]: l["unite_csv"] for l in table(z, "unites_sources.csv")}
        sols = table(z, "mailles_commune.csv")
    with zipfile.ZipFile(CLIMAT) as z:
        variables = json.loads(z.read("variables.json"))
        climats = table(z, "France_et_voisinage.csv")
    db, temporaire, _ = e.ouvrir_copie()
    for t in ("climat_station", "sol_maille", "climat_maille", "milieu_variable", "lieu"):
        db.execute(f"DROP TABLE IF EXISTS {t}")
    db.execute("DELETE FROM source WHERE id IN ('SOILGRIDS','WORLDCLIM','METEOFRANCE')")
    db.executescript(TABLES)
    db.execute("PRAGMA foreign_keys=ON")
    db.executemany("INSERT INTO source VALUES(?,?,?,?,?,'2026-12-13')", (
        ("SOILGRIDS", "SoilGrids 2.0, ISRIC", "https://www.isric.org/explore/soilgrids", "CC BY 4.0", "2.0, moyennes prédites"),
        ("WORLDCLIM", "WorldClim, climat moyen 1970-2000 (Fick et Hijmans 2017)", "https://doi.org/10.1002/joc.5086", "À vérifier sur worldclim.org avant toute redistribution", "2.1 probable : copie tierce, version non certifiée ; 10 minutes d'arc"),
        ("METEOFRANCE", "Météo-France, données climatologiques mensuelles", "https://www.data.gouv.fr/datasets/donnees-climatologiques-de-base-mensuelles", "Licence Ouverte Etalab 2.0", "département 15, 1950-2024")))
    db.executemany("INSERT INTO climat_station VALUES(?,?,?,?,?,?,?,'1991-2020','METEOFRANCE')", mesures)
    db.execute("INSERT INTO lieu VALUES(?,?,?)", LIEU)
    db.executemany("INSERT INTO milieu_variable VALUES(?,?,?,'SOILGRIDS')", ((k, SOLS[k], u) for k, u in unites.items()))
    db.executemany("INSERT INTO milieu_variable VALUES(?,?,?,'WORLDCLIM')", ((k, libelle_climat(k), v["unite"]) for k, v in variables.items()))
    for l in sols:
        x, y = float(l.pop("longitude")), float(l.pop("latitude"))
        db.executemany("INSERT INTO sol_maille VALUES(?,?,?,?,?,?,'SOILGRIDS')", ((LIEU[0], x, y, *k.split("_"), float(v)) for k, v in l.items() if v != ""))
    for l in climats:
        x, y = float(l.pop("longitude")), float(l.pop("latitude"))
        db.executemany("INSERT INTO climat_maille VALUES(?,?,?,?,'WORLDCLIM')", ((x, y, k, float(v)) for k, v in l.items() if v != ""))
    print(db.execute("SELECT count(*) FROM sol_maille").fetchone()[0], "valeurs de sol,", db.execute("SELECT count(*) FROM climat_maille").fetchone()[0], "valeurs de climat")
    e.fermer_copie(db, temporaire)


def ouvrir():
    p.BASE = e.COPIE
    return p.ouvrir()


def climat(db):
    """{variable: valeur} de la maille WorldClim qui contient le lieu. Pour décrire la commune, utiliser « stations »."""
    _, x, y = LIEU
    maille = db.execute("SELECT longitude, latitude FROM climat_maille WHERE variable='BIO01' ORDER BY (longitude-?)*(longitude-?)+(latitude-?)*(latitude-?) LIMIT 1", (x, x, y, y)).fetchone()
    return {l["variable"]: l["valeur"] for l in db.execute("SELECT variable, valeur FROM climat_maille WHERE longitude=? AND latitude=?", tuple(maille))}


def stations(db):
    """{variable: ligne} : climat mesuré, moyennes 1991-2020."""
    return {l["variable"]: l for l in db.execute("SELECT * FROM climat_station")}


def sol(db, variable, profondeur="0-5cm"):
    v = [l[0] for l in db.execute("SELECT valeur FROM sol_maille WHERE lieu=? AND variable=? AND profondeur=?", (LIEU[0], variable, profondeur))]
    return min(v), statistics.median(v), max(v)


def lieu():
    db = ouvrir()
    print(LIEU[0], "\nMesures de Météo-France, moyennes 1991-2020")
    for l in stations(db).values():
        print(f"  {l['variable']} : {l['valeur']:g} {l['unite']} ({l['nom']}, {l['altitude']:.0f} m, à {l['distance_km']:.0f} km)")
    print("Sol, estimations de modèle")
    for l in db.execute("SELECT id, libelle, unite FROM milieu_variable WHERE source_id='SOILGRIDS'").fetchall():
        bas, milieu, haut = sol(db, l["id"], "0-30cm" if l["id"] == "ocs" else "0-5cm")
        print(f"  {l['libelle']} : {milieu:g} {l['unite']} (de {bas:g} à {haut:g} dans la commune)")
    c = climat(db)
    print("WorldClim, maille de 13 x 18 km : ne décrit pas la commune")
    for l in db.execute("SELECT id, libelle, unite FROM milieu_variable WHERE id LIKE 'BIO%' ORDER BY id").fetchall():
        print(f"  {l['libelle']} : {c[l['id']]:.1f} {l['unite']}")


def accord(valeur, brut, bas, haut):
    """« optimal », « supporté », « hors plage ». brut : plage optimale « a à b » ; bas et haut : plage supportée."""
    a, b = (float(x) for x in brut.split(" à "))
    if min(a, b) <= valeur <= max(a, b):
        return "optimal"
    return "supporté" if bas is not None and haut is not None and bas <= valeur <= haut else "hors plage"


def croiser(db):
    """[(nom, nom français, usages, accord pH, accord température)] des plantes d'EcoCrop qui ont les deux plages."""
    ph, ete = sol(db, "phh2o")[1], stations(db)["ETE"]["valeur"]
    plages = {}
    for l in db.execute("SELECT taxon_id, trait_id, raw_value, value_low, value_high FROM measurement WHERE source_id='ECOCROP' AND trait_id IN ('PH_CULTURE','TEMPERATURE_CULTURE')"):
        plages.setdefault(l["taxon_id"], {})[l["trait_id"]] = tuple(l)[2:]
    r = []
    for t, v in plages.items():
        if len(v) == 2:
            nom = db.execute("SELECT name FROM taxon_info WHERE taxon_id=?", (t,)).fetchone()[0]
            fr = db.execute("SELECT name FROM vernacular_name WHERE taxon_id=? AND language='fr' ORDER BY rowid LIMIT 1", (t,)).fetchone()
            usages = db.execute("SELECT raw_value FROM measurement WHERE taxon_id=? AND source_id='ECOCROP' AND trait_id='USAGES'", (t,)).fetchone()
            r.append((nom, fr[0] if fr else "", usages[0] if usages else "", accord(ph, *v["PH_CULTURE"]), accord(ete, *v["TEMPERATURE_CULTURE"])))
    return ph, ete, sorted(r)


def afficher_croisement():
    ph, ete, lignes = croiser(ouvrir())
    print(f"{LIEU[0]} : pH de surface {ph:g}, température d'été {ete:.1f} °C. {len(lignes)} plantes comparées.")
    for titre, garder in (("pH et été dans la plage optimale", lambda a, b: a == b == "optimal"), ("une des deux plages seulement supportée", lambda a, b: {a, b} == {"optimal", "supporté"}),
                          ("les deux seulement supportées", lambda a, b: a == b == "supporté"), ("hors plage pour le pH ou l'été", lambda a, b: "hors plage" in (a, b))):
        choix = [l for l in lignes if garder(l[3], l[4])]
        print(f"\n{titre} : {len(choix)}")
        if titre.startswith("pH"):
            for nom, fr, usages, *_ in choix:
                print(f"  {nom}" + (f" ({fr})" if fr else "") + (f" — {usages}" if usages else ""))


if __name__ == "__main__":
    {("ajouter",): ajouter, ("lieu",): lieu, ("croiser",): afficher_croisement}.get(tuple(sys.argv[1:]), lambda: sys.exit(__doc__))()
