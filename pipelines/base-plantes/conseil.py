"""Fiche complète, associations, concurrentes et comparaison de deux plantes.

Ordre des preuves : effet mesuré au champ ou en serre, puis indices calculés, puis laboratoire et tradition.
Seuls deux indices classent les pistes, car eux seuls suivent le rendement de 227 associations mesurées
(voir valider.py) : des hauteurs différentes, et peu de ravageurs et maladies en commun.
"""
import math
import statistics
from collections import Counter, defaultdict

import plantes as p

AXES = {"EIVE-MOISTURE": ("humidité", 1.5), "EIVE-REACTION": ("pH", 2.0), "EIVE-NUTRIENTS": ("nutriments", 2.0),
        "EIVE-TEMPERATURE": ("température", 1.5), "EIVE-LIGHT": ("lumière", 3.0)}
# Relations affichées seulement : elles n'entrent dans aucun calcul.
INFORMATIVES = "('visite','vecteur','mycorhize','allelopathie','tue')"
NUISIBLES = ("categorie IN ('consommation','hote','maladie','parasite') AND "
             "groupe IN ('insecte','champignon','virus','bactérie','acarien ou araignée')")
MIN_RAVAGEURS = 10          # en dessous, une plante est trop peu étudiée pour comparer ses ravageurs
# Plantes traçantes ou tenaces, jamais proposées comme associées même si elles sont cultivées ou indigènes.
CONQUERANTES = ("Elymus repens", "Cynodon dactylon", "Cyperus rotundus", "Cyperus esculentus", "Convolvulus arvensis", "Calystegia sepium",
                "Equisetum arvense", "Aegopodium podagraria", "Sorghum halepense", "Cirsium arvense", "Ranunculus repens", "Oxalis corniculata")
TYPES = {"culture_associee": "culture associée", "concurrence": "concurrence", "sol": "effet du sol laissé par l'autre",
         "recrutement": "jeunes plants sous abri", "allelopathie": "allélopathie"}


def noms_fr(db, ids):
    """{taxon: nom français}, le tome 12 d'abord, puis le nom principal de TAXREF."""
    ids, noms = list(ids), {}
    for i in range(0, len(ids), 500):
        lot = ids[i:i + 500]
        for t, n in db.execute(f"SELECT taxon_id, name FROM vernacular_name WHERE taxon_id IN ({','.join('?' * len(lot))}) "
                               "ORDER BY source_id='T12' DESC, rowid", lot):
            noms.setdefault(t, n)
    return noms


def nom_complet(db, t, fr=None):
    nom = db.execute("SELECT name FROM taxon_info WHERE taxon_id=?", (t,)).fetchone()[0]
    fr = fr if fr is not None else noms_fr(db, [t])
    return f"{fr[t]} ({nom})" if t in fr else nom


def valeurs(db, trait):
    """{taxon: valeur centrale} pour un caractère chiffré, médiane des sources."""
    v = defaultdict(list)
    for t, bas, haut in db.execute("SELECT taxon_id, value_low, value_high FROM measurement WHERE trait_id=? AND value_low IS NOT NULL", (trait,)):
        v[t].append((bas + haut) / 2)
    return {t: statistics.median(x) for t, x in v.items()}


def azote(db, t):
    r = [l[0] for l in db.execute("SELECT raw_value FROM measurement WHERE taxon_id=? AND trait_id='AZOTE' "
                                  "ORDER BY raw_value LIKE '%genre%', source_id='PERMAPEOPLE'", (t,))]
    return r[0] if r else None


def classer(type_, mesure, vals, sens):
    """Verdict d'un groupe d'observations : 1 favorable, -1 défavorable, 0 sans effet net ou contradictoire."""
    m = statistics.median(vals)
    if type_ == "culture_associee":
        return 1 if m > 1.05 else -1 if m < 0.95 else 0
    juges = [s for s in sens if s is not None]
    if juges:
        plus, moins = juges.count(1), juges.count(-1)
        return 1 if plus > moins and plus >= len(juges) / 2 else -1 if moins > plus and moins >= len(juges) / 2 else 0
    if "RII" in mesure:
        return 1 if m > 0.1 else -1 if m < -0.1 else 0
    return 0  # ni incertitude publiée ni échelle commune : on ne conclut pas


def preuves(db, t):
    """Effets mesurés touchant la plante t, regroupés par partenaire, type et conditions."""
    groupes = defaultdict(list)
    for l in db.execute("SELECT * FROM effet WHERE acteur_id=? OR cible_id=?", (t, t)):
        autre = l["acteur_id"] if l["cible_id"] == t else l["cible_id"]
        direction = "mutuel" if l["type"] == "culture_associee" else "reçu" if l["cible_id"] == t else "exercé"
        groupes[(autre, direction, l["type"], l["mesure"], l["conditions"])].append(l)
    resultat = []
    for (autre, direction, type_, mesure, conditions), ls in groupes.items():
        vals = [l["valeur"] for l in ls]
        resultat.append({"autre": autre, "direction": direction, "type": type_, "mesure": mesure, "conditions": conditions,
                         "n": len(ls), "etudes": len({l["reference"] for l in ls}), "mediane": statistics.median(vals),
                         "verdict": classer(type_, mesure, vals, [l["sens"] for l in ls]), "references": sorted({l["reference"] for l in ls})})
    return resultat


def dire(e):
    if e["type"] == "culture_associee":
        chiffre = f"LER {e['mediane']:.2f}"
    elif e["mesure"].startswith("ln"):
        chiffre = f"{(math.exp(e['mediane']) - 1) * 100:+.0f} %"
    elif "RII" in e["mesure"]:
        chiffre = f"RII {e['mediane']:+.2f}"
    else:
        chiffre = f"coefficient {e['mediane']:+.3g}"
    lieu = {"laboratoire": "labo", "non precise": "lieu non précisé"}.get(e["conditions"], e["conditions"])
    return f"{TYPES[e['type']]}, {lieu} : {chiffre} ({e['n']} obs., {e['etudes']} étude{'s' if e['etudes'] > 1 else ''})"


def ravageurs(db, t):
    return {l[0] for l in db.execute(f"SELECT DISTINCT organisme FROM relation_vivante WHERE taxon_id=? AND {NUISIBLES}", (t,))}


def ravageurs_communs(db, t):
    """{autre plante: cosinus des ravageurs}, pour les plantes assez étudiées. Vide si t ne l'est pas."""
    taille = dict(db.execute(f"SELECT taxon_id, count(DISTINCT organisme) FROM relation_vivante WHERE {NUISIBLES} GROUP BY 1"))
    if taille.get(t, 0) < MIN_RAVAGEURS:
        return {}
    communs = dict(db.execute(
        f"SELECT b.taxon_id, count(DISTINCT b.organisme) FROM (SELECT DISTINCT organisme FROM relation_vivante WHERE taxon_id=? AND {NUISIBLES}) a "
        f"JOIN relation_vivante b ON b.organisme=a.organisme AND {NUISIBLES.replace('categorie', 'b.categorie').replace('groupe', 'b.groupe')} GROUP BY 1", (t,)))
    return {a: communs.get(a, 0) / math.sqrt(n * taille[t]) for a, n in taille.items() if n >= MIN_RAVAGEURS and a != t}


def auxiliaires(db, t):
    """{plante: {auxiliaire: ravageurs de t qu'il attaque}} : visiteurs des fleurs qui attaquent les ravageurs de t."""
    attaque = defaultdict(set)
    for ennemi, proie in db.execute(
            "SELECT a.organisme, a.proie FROM auxiliaire a JOIN (SELECT DISTINCT organisme FROM relation_vivante WHERE taxon_id=? "
            "AND categorie IN ('consommation','hote','parasite') AND groupe IN ('insecte','acarien ou araignée')) r ON r.organisme=a.proie", (t,)):
        attaque[ennemi].add(proie)
    resultat = defaultdict(dict)
    for ennemi, proies in attaque.items():
        for (plante,) in db.execute("SELECT DISTINCT taxon_id FROM relation_vivante WHERE organisme=? AND categorie IN ('fleur','pollinisation')", (ennemi,)):
            resultat[plante][ennemi] = proies
    return resultat


def allelopathie_signalee(db, t):
    """(plantes signalées comme agissant sur t, plantes sur lesquelles t agirait), d'après GloBI. Le sens, utile ou nuisible, n'est pas connu."""
    recues = [l[0] for l in db.execute("SELECT DISTINCT organisme FROM relation_vivante WHERE taxon_id=? AND categorie='allelopathie' ORDER BY 1", (t,))]
    exercees = [l[0] for l in db.execute(
        "SELECT DISTINCT i.name FROM relation_vivante r JOIN taxon_info i ON i.taxon_id=r.taxon_id WHERE categorie='allelopathie' "
        "AND organisme IN (SELECT name FROM taxon_name WHERE taxon_id=?) ORDER BY 1", (t,))]
    return recues, exercees


def afficher_allelopathie(db, t):
    recues, exercees = allelopathie_signalee(db, t)
    if recues or exercees:
        print("\nAllélopathie signalée dans des essais « push-pull » [GLOBI]. Sens non précisé : l'effet peut être utile, comme protéger d'une plante parasite")
        if recues:
            print("  Agiraient sur elle : " + ", ".join(recues))
        if exercees:
            print("  Elle agirait sur : " + ", ".join(exercees))


def envahissante(db, t):
    """Mention de statut, ou None. Le registre français ne connaît que 42 plantes : le statut mondial complète."""
    s = {(l["source_id"], l["statut"]): l["regions"] for l in db.execute("SELECT * FROM envahissante WHERE taxon_id=?", (t,))}
    if ("GRIIS", "envahissante en France") in s:
        return "ENVAHISSANTE EN FRANCE"
    if ("GLONAF", "envahissante en France ou pays voisin") in s:
        return "ENVAHISSANTE EN FRANCE OU DANS UN PAYS VOISIN"
    if (n := s.get(("GLONAF", "envahissante"), 0)) >= 10:
        return f"signalée envahissante dans {n} régions du monde"
    return None


# --- commandes -------------------------------------------------------------

def associer(nom, limite, toutes):
    db = p.ouvrir()
    t = p.trouver(db, nom)
    print(f"ASSOCIATIONS POUR {nom_complet(db, t)}")
    tous = preuves(db, t)
    solides = [e for e in tous if e["conditions"] in ("champ", "serre")]
    parcours = defaultdict(set)
    for e in solides:
        if e["direction"] != "exercé":
            parcours[e["autre"]].add(e["verdict"])
    fr = noms_fr(db, {e["autre"] for e in tous})

    print("\n1. MESURÉ AU CHAMP OU EN SERRE, favorable")
    bons = sorted((e for e in solides if e["verdict"] == 1 and e["direction"] != "exercé"), key=lambda e: (-e["etudes"], -e["n"]))
    cosinus = ravageurs_communs(db, t)
    for e in bons[:limite]:
        contraire = "  [autres mesures défavorables]" if -1 in parcours[e["autre"]] else ""
        if cosinus.get(e["autre"], 0) >= 0.3:
            contraire += f"  ⚠ beaucoup de ravageurs et maladies en commun ({cosinus[e['autre']] * 100:.0f} %)"
        print(f"  {nom_complet(db, e['autre'], fr)} — {dire(e)}{contraire}")
    if not bons:
        print("  Aucun essai connu dans la base.")
    elif any(e["type"] == "culture_associee" for e in bons):
        print("  LER > 1 : il faut moins de terrain qu'en cultivant les deux plantes séparément. Cela ne dit pas laquelle y gagne.")

    print("\n2. PISTES CALCULÉES, à essayer. Aucun essai ne les prouve, et le lien avec le rendement est réel mais faible (valider.py)")
    pistes, pourquoi = calculer_pistes(db, t, toutes, cosinus, exclues={a for a, v in parcours.items() if v})
    if pourquoi:
        print("  " + pourquoi)
    fr2 = noms_fr(db, [x[1] for x in pistes[:limite]])
    aide = auxiliaires(db, t) if pistes else {}
    for _, autre, ratio, cosinus, axes in pistes[:limite]:
        notes = [f"hauteur ×{ratio:.1f}", f"ravageurs communs {cosinus * 100:.0f} %", f"milieu comparé sur {axes} critères"]
        if (azote(db, autre) or "").startswith("oui"):
            notes.append("fixe l'azote")
        if a := aide.get(autre):
            notes.append(f"fleurs visitées par {len(a)} ennemi{'s' if len(a) > 1 else ''} de ses ravageurs")
        if s := envahissante(db, autre):
            notes.append("⚠ " + s)
        elif db.execute("SELECT 1 FROM measurement WHERE taxon_id=? AND trait_id='ALERTE' AND raw_value LIKE '%weed%'", (autre,)).fetchone():
            notes.append("se ressème ou s'étend facilement")
        print(f"  {nom_complet(db, autre, fr2)} — {', '.join(notes)}")

    print("\n3. À ÉVITER OU À SURVEILLER")
    mauvais = sorted((e for e in tous if e["verdict"] == -1 and e["direction"] != "exercé"),
                     key=lambda e: (e["conditions"] not in ("champ", "serre"), -e["etudes"], -e["n"]))
    for e in mauvais[:limite]:
        print(f"  {nom_complet(db, e['autre'], fr)} — {dire(e)}")
    if not mauvais:
        print("  Aucun effet défavorable mesuré dans la base : ce n'est pas une preuve d'innocuité.")
    if any(e["conditions"] == "laboratoire" for e in mauvais[:limite]):
        print("  Un effet de laboratoire (extraits, pots) se retrouve rarement tel quel au jardin.")
    compagnes = db.execute("SELECT compagne_id FROM compagnonnage WHERE taxon_id=? UNION SELECT taxon_id FROM compagnonnage WHERE compagne_id=?", (t, t)).fetchall()
    if compagnes:
        fr3 = noms_fr(db, [c[0] for c in compagnes])
        print("\n4. TRADITION (Permapeople), non vérifiée\n  " + ", ".join(nom_complet(db, c[0], fr3) for c in compagnes[:limite]))


def calculer_pistes(db, t, toutes, cosinus, exclues):
    """Pistes parmi les plantes cultivées seulement : les deux indices n'ont été validés que sur des cultures."""
    hauteurs = valeurs(db, "HAUTEUR")
    if not hauteurs.get(t):
        return [], "Hauteur inconnue : impossible de calculer des pistes."
    if not cosinus:
        return [], "Trop peu de ravageurs connus pour cette plante : impossible de calculer des pistes."
    axes = {a: valeurs(db, a) for a in AXES}
    if sum(t in v for v in axes.values()) < 3 or t not in axes["EIVE-MOISTURE"]:
        return [], "Milieu de vie trop mal connu pour cette plante : impossible de vérifier que les voisines s'y plairaient."
    utiles = {l[0] for l in db.execute(
        "SELECT taxon_id FROM measurement WHERE trait_id='ALIMENT' AND (raw_value LIKE '%alimentation humaine%' OR raw_value LIKE '%alimentation animale%') "
        "INTERSECT SELECT taxon_id FROM measurement WHERE trait_id='CULTIVEE' "
        "OR source_id='ECOCROP' AND trait_id IN ('TEMPERATURE_CULTURE','PLUIE_CULTURE','PH_CULTURE','GEL','DUREE_CULTURE')")}
    france = {l[0] for l in db.execute("SELECT taxon_id FROM repartition WHERE zone_code IN ('FRA','COR') AND eteinte=0 AND douteuse=0")}
    interdites = {l[0] for l in db.execute("SELECT taxon_id FROM envahissante WHERE statut LIKE 'envahissante en France%'")}
    interdites |= {l[0] for l in db.execute("SELECT taxon_id FROM envahissante WHERE source_id='GLONAF' AND statut='envahissante' AND regions>=100")}
    interdites |= {l[0] for l in db.execute(f"SELECT taxon_id FROM taxon_info WHERE name IN ({','.join('?' * len(CONQUERANTES))})", CONQUERANTES)}
    toxiques = {l[0] for l in db.execute("SELECT taxon_id FROM measurement WHERE trait_id='TOXICITE_HUMAINE' AND raw_value LIKE '%very%' OR "
                                         "trait_id='TOXICITE_HUMAINE' AND raw_value LIKE '%strong%'")}
    genre = dict(db.execute("SELECT taxon_id, genus FROM taxon_info"))
    candidates = []
    for autre, c in cosinus.items():
        h = hauteurs.get(autre)
        if not h or autre in exclues or autre in interdites or autre in toxiques or genre[autre] == genre[t]:
            continue
        if not toutes and (autre not in utiles or autre not in france):
            continue
        if not toutes and hauteurs[t] <= 3 < h:
            continue  # pas d'arbre ni de grand arbuste proposé pour une plante basse
        ecarts = {a: abs(v[t] - v[autre]) for a, v in axes.items() if t in v and autre in v}
        if len(ecarts) < 3 or "EIVE-MOISTURE" not in ecarts or any(e > AXES[a][1] for a, e in ecarts.items()):
            continue
        candidates.append((autre, max(h, hauteurs[t]) / min(h, hauteurs[t]), c, len(ecarts)))
    # Rang moyen sur les deux indices validés. L'avantage de hauteur est plafonné à ×5.
    par_h = sorted(-min(x[1], 5) for x in candidates)
    par_c = sorted(x[2] for x in candidates)
    rang_h, rang_c = {}, {}
    for i, v in enumerate(par_h):
        rang_h.setdefault(v, i)
    for i, v in enumerate(par_c):
        rang_c.setdefault(v, i)
    return sorted((rang_h[-min(r, 5)] + rang_c[c], a, r, c, n) for a, r, c, n in candidates), None


def concurrentes(nom, limite):
    db = p.ouvrir()
    t = p.trouver(db, nom)
    print(f"PLANTES CAPABLES DE FREINER {nom_complet(db, t)}")
    tous = [e for e in preuves(db, t) if e["direction"] == "reçu" and e["verdict"] == -1]
    fr = noms_fr(db, {e["autre"] for e in tous})

    def ligne(e):
        s = envahissante(db, e["autre"])
        print(f"  {nom_complet(db, e['autre'], fr)} — {dire(e)}" + (f"  ⚠ {s}" if s else ""))

    for titre, ici in (("1. MESURÉ AU CHAMP OU EN SERRE", ("champ", "serre")), ("2. MESURÉ EN LABORATOIRE SEULEMENT", ("laboratoire", "non precise"))):
        print("\n" + titre)
        groupe = sorted((e for e in tous if e["conditions"] in ici), key=lambda e: (-e["etudes"], -e["n"], e["mediane"]))
        for e in groupe[:limite]:
            ligne(e)
        if not groupe:
            print("  Aucun essai connu dans la base.")
    print("\n3. DOMINENT SOUVENT LES HABITATS OÙ ELLE POUSSE (indice, pas une preuve)")
    lignes = db.execute("""SELECT h.taxon_id, ha.name, max(h.dominance) d, max(m.frequence) f FROM habitat_espece m JOIN habitat_espece h USING(habitat_code)
        JOIN habitat ha ON ha.code=h.habitat_code WHERE m.taxon_id=? AND m.frequence IS NOT NULL AND h.dominance IS NOT NULL AND h.taxon_id<>?
        GROUP BY h.taxon_id, h.habitat_code ORDER BY f DESC, d DESC""", (t, t)).fetchall()
    fr = noms_fr(db, [l[0] for l in lignes])
    for l in lignes[:limite]:
        s = envahissante(db, l[0])
        print(f"  {nom_complet(db, l[0], fr)} — domine {l['d']:g} % des relevés : {l['name']}" + (f"  ⚠ {s}" if s else ""))
    if not lignes:
        print("  Aucune donnée.")
    print("\n4. SES ENNEMIS LES PLUS SPÉCIALISÉS (peu d'autres plantes hôtes connues)")
    specialistes = db.execute(f"""SELECT r.organisme, r.groupe, max(r.observations) o, (SELECT count(DISTINCT taxon_id) FROM relation_vivante x WHERE x.organisme=r.organisme AND x.categorie NOT IN {INFORMATIVES}) n
        FROM relation_vivante r WHERE taxon_id=? AND {NUISIBLES} AND r.organisme LIKE '% %' GROUP BY r.organisme HAVING n<=10 AND o>=3 ORDER BY n, o DESC LIMIT ?""", (t, min(limite, 10))).fetchall()
    for l in specialistes:
        print(f"  {l['organisme']} ({l['groupe']}) — {l['n']} plante(s) hôte(s) connue(s), {l['o']} observations")
    if not specialistes:
        print("  Aucun connu.")
    afficher_allelopathie(db, t)
    print("\nNe plantez jamais une espèce envahissante pour en combattre une autre. Avant d'agir : faucher, couvrir le sol, puis semer"
          "\nune concurrente locale et maîtrisable est la voie la plus sûre. Aucune plante listée n'est garantie efficace.")


def paire(nom_a, nom_b):
    db = p.ouvrir()
    a, b = p.trouver(db, nom_a), p.trouver(db, nom_b)
    if a == b:
        raise SystemExit("C'est la même plante.")
    fr = noms_fr(db, [a, b])
    na, nb = nom_complet(db, a, fr), nom_complet(db, b, fr)
    print(f"{na}  ×  {nb}\n\nEFFETS MESURÉS")
    es = [e for e in preuves(db, a) if e["autre"] == b]
    for e in sorted(es, key=lambda e: (e["conditions"] not in ("champ", "serre"), -e["n"])):
        sens = {"mutuel": "ensemble", "reçu": f"{nb} → {na}", "exercé": f"{na} → {nb}"}[e["direction"]]
        verdict = {1: "favorable", -1: "défavorable", 0: "sans effet net"}[e["verdict"]]
        print(f"  {sens} — {dire(e)} : {verdict}\n      {' | '.join(e['references'][:3])}")
    if not es:
        print("  Aucun essai connu dans la base.")
    print("\nINDICES QUI SUIVENT LE RENDEMENT DES ASSOCIATIONS")
    h = valeurs(db, "HAUTEUR")
    if h.get(a) and h.get(b):
        r = max(h[a], h[b]) / min(h[a], h[b])
        print(f"  Hauteurs : {h[a]:.2g} m et {h[b]:.2g} m (×{r:.1f}) : {'complémentaires' if r >= 2 else 'proches, concurrence pour la lumière possible'}")
    else:
        print("  Hauteurs : inconnues pour au moins une plante")
    ra, rb = ravageurs(db, a), ravageurs(db, b)
    if min(len(ra), len(rb)) >= MIN_RAVAGEURS:
        print(f"  Ravageurs et maladies communs : {len(ra & rb)} sur {len(ra)} et {len(rb)} connus ({len(ra & rb) / math.sqrt(len(ra) * len(rb)) * 100:.0f} %)")
    else:
        print(f"  Ravageurs communs : {len(ra & rb)} connus, mais une des plantes est trop peu étudiée pour conclure")
    if ra & rb:
        print("    dont " + ", ".join(sorted(x for x in ra & rb if " " in x)[:8]))
    print("\nMILIEU DE VIE")
    for axe, (libelle, seuil) in AXES.items():
        v = valeurs(db, axe)
        if a in v and b in v:
            print(f"  {libelle:<12} {v[a]:.1f} et {v[b]:.1f} : {'compatible' if abs(v[a] - v[b]) <= seuil else 'ÉCART IMPORTANT'}")
        else:
            print(f"  {libelle:<12} inconnu pour au moins une plante")
    print("\nAUTRES INFORMATIONS, non prouvées comme prédictives")
    print(f"  Fixation d'azote : {azote(db, a) or 'inconnue'} / {azote(db, b) or 'inconnue'}")
    for x, y, nx, ny in ((a, b, na, nb), (b, a, nb, na)):
        aide = auxiliaires(db, x).get(y, {})
        print(f"  Fleurs de {ny} visitées par {len(aide)} ennemis des ravageurs de {nx}" + (" : " + ", ".join(sorted(aide)[:4]) if aide else ""))
    for x, nx in ((a, na), (b, nb)):
        mol = [l[0] for l in db.execute("SELECT DISTINCT nom FROM plante_compose JOIN compose ON id=compose_id JOIN activite_compose USING(compose_id) "
                                        "WHERE taxon_id=? AND activite IN ('Allelochemic','Allelopathic','Herbicide','Phytotoxic') ORDER BY nom", (x,))]
        print(f"  Molécules dites allélopathiques dans {nx} : {len(mol)}" + (f" ({', '.join(mol[:5])}…)" if mol else ""))


SECTIONS = (
    ("Port et vie", ("HAUTEUR", "LARGEUR", "FORME_VIE", "STRATE", "PORT", "CYCLE", "VITESSE", "FEUILLAGE", "POLLINISATION", "DISPERSION", "MULTIPLICATION", "REJETS", "STOCK_GRAINES", "MASSE_GRAINE", "PARASITE", "EPINES")),
    ("Racines et sol", ("PROFONDEUR_RACINES", "EXTENSION_CLONALE", "TYPE_RACINES", "RESERVES", "AZOTE", "MYCORHIZE", "REPONSE_MYCORHIZE", "FRACTION_RACINES", "LONGUEUR_SPECIFIQUE_RACINES")),
    ("Culture", ("LUMIERE_CULTURE", "LUMIERE_ECOCROP", "EAU_CULTURE", "SOL_CULTURE", "TEXTURE_SOL", "PROFONDEUR_SOL", "FERTILITE_SOL", "DRAINAGE", "SALINITE", "PH_CULTURE", "TEMPERATURE_CULTURE", "PLUIE_CULTURE", "CLIMAT_CULTURE", "ALTITUDE_MAX", "GEL", "GEL_REPOS", "RUSTICITE", "LONGUEUR_JOUR", "DUREE_CULTURE", "RESISTE", "CRAINT")),
    ("Réaction aux perturbations", ("FAUCHE", "PATURAGE", "TRAVAIL_SOL", "PERTURBATION_SEVERITE")),
    ("Usages et sécurité", ("ALIMENT", "PARTIES_COMESTIBLES", "USAGES_ALIMENTAIRES", "USAGES", "MEDICINAL", "TOXICITE_HUMAINE", "TOXICITE_ANIMALE", "PARTIE_TOXIQUE", "ALERTE")),
)


def suite_fiche(db, t):
    """Complète la fiche de plantes.py avec toutes les autres sources."""
    libelles = {l["id"]: l for l in db.execute("SELECT * FROM trait_definition")}
    mesures = defaultdict(list)
    for l in db.execute("SELECT * FROM measurement WHERE taxon_id=? AND source_id<>'ELL'", (t,)):
        mesures[l["trait_id"]].append(l)
    for titre, traits in SECTIONS:
        lignes = []
        for trait in traits:
            vus = {}
            for m in mesures.get(trait, ()):
                unite = f" {m['unit']}" if m["unit"] and "ln(" not in m["unit"] else ""
                vus.setdefault(m["raw_value"] + ("" if not unite or m["raw_value"].endswith(unite.strip()) else unite), []).append(m["source_id"])
            if vus:
                lignes.append(f"  {libelles[trait]['label']} : " + " ; ".join(f"{v} [{', '.join(sorted(set(s)))}]" for v, s in list(vus.items())[:4]))
        if lignes:
            print(f"\n{titre}\n" + "\n".join(lignes))
    n, france = db.execute("SELECT count(*), max(CASE WHEN zone_code='FRA' THEN 1+introduite END) FROM repartition WHERE taxon_id=? AND eteinte=0", (t,)).fetchone()
    print(f"\nRépartition\n  Présente dans {n} zones du monde ; France : " + {1: "indigène", 2: "introduite"}.get(france, "non signalée") + " [WCVP]")
    if s := envahissante(db, t):
        print("  ⚠ " + s)
    print("\nChimie")
    classes = Counter(l[0] for l in db.execute("SELECT classe FROM (SELECT DISTINCT id, classe FROM plante_compose JOIN compose ON id=compose_id WHERE taxon_id=?)", (t,)))
    print(f"  {sum(classes.values())} molécules signalées" + (" : " + ", ".join(f"{c} ({k})" for c, k in classes.most_common(7) if c) if classes else ""))
    print("\nOrganismes liés")
    for categorie, libelle in (("consommation", "S'en nourrissent"), ("hote", "Vivent dessus"), ("maladie", "Maladies"), ("parasite", "Parasites"), ("fleur", "Visitent les fleurs"), ("pollinisation", "Pollinisent"),
                               ("visite", "Vus en visite, sans preuve de pollinisation"), ("vecteur", "Transportent ses graines ou son pollen"),
                               ("mycorhize", "Champignons mycorhiziens"), ("tue", "Peuvent la tuer")):
        ls = db.execute("SELECT organisme, max(etudes) e, sum(observations) o FROM relation_vivante WHERE taxon_id=? AND categorie=? GROUP BY organisme ORDER BY e DESC, o DESC", (t, categorie)).fetchall()
        if ls:
            print(f"  {libelle} : {len(ls)} ({', '.join(l[0] for l in ls[:5])}…)")
    afficher_allelopathie(db, t)
    es = preuves(db, t)
    print(f"\nEffets mesurés avec d'autres plantes : {sum(e['n'] for e in es)} observations, {len({e['autre'] for e in es})} plantes")
    freine = sorted((e for e in es if e["direction"] == "exercé" and e["verdict"] == -1), key=lambda e: (e["conditions"] not in ("champ", "serre"), -e["n"]))
    if freine:
        print("  Elle freine :")
        for e in freine[:6]:
            print(f"    {nom_complet(db, e['autre'])} — {dire(e)}")
    if es:
        print("  Détail : python3 plantes.py associer \"…\" ou concurrentes \"…\"")
