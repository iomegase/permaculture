#!/usr/bin/env python3
"""Fiche illustrée d'une plante, en une seule page HTML, d'après la copie d'essai. Lecture seule.

  python3 fiche_html.py "achillée millefeuille"      écrit database/apercu/fiche-achillea-millefolium.html

La page suit les 13 catégories de fiche_mots.py. Les chiffres viennent de la base, et chaque catégorie contient toutes ses mesures. Les textes français, traduits et relus, viennent de fiches/<nom-latin>.json.
Sans ce fichier, la page se fait quand même : les textes d'origine y restent visibles en anglais, signalés comme tels. Une catégorie sans donnée affiche « No content ».
Aucune photo n'est montrée avant d'avoir été regardée et inscrite dans ce fichier (voir « essai_epdb.py photos »).
Clés possibles du fichier : nom, accroche, aussi, prudence, dangers, culture, multiplication, manger, usages, reputation, habitat, ravageurs, photos, description, references (documents consultés hors de la base : titre, adresse).
"""
import base64
import html
import json
import re
import statistics
import sys
from collections import defaultdict

import conseil
import essai_effets
import essai_epdb
import essai_milieu
import essai_nutrition
import essai_photos
import essai_pladias as e
import plantes as p
from fiche_mots import CATEGORIES, LIBELLES, RANGEMENT, dire, medical, savant

TEXTES = p.ICI / "fiches"
SORTIE = p.RACINE / "database/apercu"
CLES = {"nom", "accroche", "aussi", "prudence", "dangers", "culture", "multiplication", "manger", "usages", "reputation", "habitat", "ravageurs", "photos", "description", "references"}
TOXIQUE = {"toxic": "toxique", "weak toxic": "faiblement toxique", "strong toxic": "très toxique", "very strong toxic": "extrêmement toxique", "toxic (unknown strength)": "toxique, force inconnue", "allergenic": "allergisante",
           "skin-irritating": "irrite la peau", "phototoxic": "phototoxique (brûle la peau au soleil)", "carcinogenic": "cancérogène", "liver toxic": "toxique pour le foie", "infested plants only": "toxique seulement si la plante est malade"}
A_SPORES = {"Polypodiophyta", "Lycopodiophyta", "Bryophyta", "Marchantiophyta", "Anthocerotophyta"}  # ni fleurs ni graines
GRAVES = ("strong toxic", "very strong toxic")
PARTIES = {"Aerial part": "parties aériennes", "Whole plant": "plante entière", "Leaf": "feuilles", "Leaves": "feuilles", "Seed": "graines", "Seeds": "graines", "Root": "racines", "Fruit": "fruits", "Fruits": "fruits", "Flower": "fleurs", "Bark": "écorce", "Bulb": "bulbe", "Stem": "tiges"}
ABEILLES = {"Apidae", "Andrenidae", "Halictidae", "Colletidae", "Megachilidae", "Melittidae"}
# (traits, nom, début et fin d'échelle, bornes, paliers)
BESOINS = [(("ELL-LIGHT", "EIVE-LIGHT"), "Lumière", (1, 9), ("ombre", "plein soleil"), ((3.5, "Ombre"), (5.5, "Mi-ombre"), (6.9, "Lumière, sans excès"), (99, "Plein soleil"))),
           (("ELL-MOISTURE", "EIVE-MOISTURE"), "Eau", (1, 12), ("très sec", "dans l'eau"), ((3, "Sol sec"), (4.8, "Sol sec à frais"), (6.5, "Sol frais"), (8.5, "Sol humide"), (99, "Sol détrempé ou eau"))),
           (("ELL-REACTION", "EIVE-REACTION"), "Acidité du sol", (1, 9), ("très acide", "calcaire"), ((3, "Acide"), (5, "Peu acide"), (6.5, "Peu acide à neutre"), (99, "Neutre à calcaire"))),
           (("ELL-NUTRIENTS", "EIVE-NUTRIENTS"), "Richesse du sol", (1, 9), ("pauvre", "riche"), ((3, "Sol pauvre"), (5, "Peu exigeante"), (6.8, "Sol assez riche"), (99, "Sol riche")))]
VIDE = '<p class="vide">No content</p>'
CONSEILS = {"Lumière": "LUMIERE_CULTURE LUMIERE_ECOCROP", "Eau": "EAU_CULTURE", "Acidité du sol": "PH_CULTURE", "Richesse du sol": "FERTILITE_SOL"}
FAMILLES = {"Asteraceae": "astéracées", "Solanaceae": "solanacées", "Rosaceae": "rosacées", "Fabaceae": "fabacées", "Lamiaceae": "lamiacées", "Poaceae": "poacées", "Brassicaceae": "brassicacées", "Apiaceae": "apiacées", "Cucurbitaceae": "cucurbitacées", "Plantaginaceae": "plantaginacées", "Dennstaedtiaceae": "dennstaedtiacées",
            "Boraginaceae": "boraginacées", "Ranunculaceae": "renonculacées", "Amaryllidaceae": "amaryllidacées", "Asparagaceae": "asparagacées", "Grossulariaceae": "grossulariacées", "Malvaceae": "malvacées", "Urticaceae": "urticacées", "Vitaceae": "vitacées"}
CONTINENTS = {"EUROPE": "Europe", "AFRICA": "Afrique", "ASIA-TEMPERATE": "Asie tempérée", "ASIA-TROPICAL": "Asie tropicale", "AUSTRALASIA": "Australie et Nouvelle-Zélande", "NORTHERN AMERICA": "Amérique du Nord", "SOUTHERN AMERICA": "Amérique centrale et du Sud", "PACIFIC": "Pacifique", "ANTARCTICA": "îles antarctiques"}
MORCEAUX = {"PL": "plante", "LF": "feuille", "SD": "graine", "RT": "racine", "FR": "fruit", "FL": "fleur", "BK": "écorce", "EO": "huile essentielle", "ST": "tige", "SH": "pousses", "BU": "bulbe", "RH": "rhizome", "TU": "tubercule", "PE": "peau", "WD": "bois", "SP": "germes", "PT": "plante"}
GENERALITES = {"water", "carbohydrates", "protein", "fat", "fiber", "ash", "eo", "kilocalories", "nfe", "dry matter", "fiber(crude)", "fiber(dietary)"}
MOLECULES = {"azulene": "azulène", "chamazulene": "chamazulène", "resin": "résines", "camphor": "camphre", "tannin": "tanins", "potassium": "potassium", "calcium": "calcium", "phosphorus": "phosphore", "magnesium": "magnésium", "sodium": "sodium", "iron": "fer", "silicon": "silicium", "ascorbic-acid": "vitamine C", "ascorbic acid": "vitamine C", "sugars": "sucres", "starch": "amidon", "sucrose": "saccharose", "citric-acid": "acide citrique", "malic-acid": "acide malique"}
MOIS = "janv. févr. mars avr. mai juin juil. août sept. oct. nov. déc.".split()
MOIS_LONGS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
x = lambda t: html.escape(str(t), quote=True).replace("'", "’").replace("&#x27;", "’")


def latin(t):
    """Échappe le texte et met en italique les noms scientifiques écrits entre astérisques : *Achillea millefolium*."""
    return re.sub(r"\*([^*<>]+)\*", r"<i>\1</i>", x(t))


def liste(paires, classe="liste"):
    return f'<ul class="{classe}">' + "".join(f"<li><b>{latin(a)}</b> {latin(b)}</li>" for a, b in paires) + "</ul>" if paires else ""


def phrase(t):
    return t[:1].upper() + t[1:]


def nombre(v, unite=""):
    """Trois chiffres significatifs, écriture française, jamais de puissance de dix avant le million."""
    rond = float(f"{v:.3g}")
    return (f"{rond:,.0f}" if 1000 <= abs(rond) < 1e15 else f"{rond:g}").replace(",", " ").replace(".", ",").replace("-", "−") + (f" {unite}" if unite else "")


class Plante:
    def __init__(self, db, taxon):
        self.db, self.t = db, taxon
        self.latin, self.famille, groupe = db.execute("SELECT name, family, major_group FROM taxon_info WHERE taxon_id=?", (taxon,)).fetchone()
        self.spores = groupe in A_SPORES
        self.slug = re.sub(r"[^a-z]+", "-", self.latin.lower().replace("×", "x")).strip("-")
        f = TEXTES / f"{self.slug}.json"
        self.fr = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
        if inconnues := set(self.fr) - CLES:
            sys.exit(f"Clés inconnues dans {f.name} : {inconnues}")
        self.nom = self.fr.get("nom") or conseil.noms_fr(db, [taxon]).get(taxon) or self.latin
        self.mesures = defaultdict(list)
        for l in db.execute("SELECT * FROM measurement WHERE taxon_id=? ORDER BY source_id", (taxon,)):
            self.mesures[l["trait_id"]].append(l)
        # les mesures des sous-espèces restent à part : montrées et nommées, jamais mêlées aux médianes de l'espèce
        self.sous = defaultdict(list)
        for l in db.execute("SELECT m.*, i.name AS sous_nom FROM measurement m JOIN taxon_info i ON i.taxon_id=m.taxon_id WHERE i.status='accepted' AND (i.name LIKE ? OR i.name LIKE ?) ORDER BY i.name, m.source_id", (self.latin + " subsp. %", self.latin + " var. %")):
            self.sous[l["trait_id"]].append((l, l["sous_nom"][len(self.latin) + 1:]))
        self.unites = {l[0]: l[1:] for l in db.execute("SELECT id, label, unit, definition FROM trait_definition")}
        self.titres = {i: re.split(r" \(|, ", t)[0] for i, t in db.execute("SELECT id, title FROM source")}
        self.anglais = defaultdict(list)
        for r, texte, reserve in db.execute("SELECT rubrique, texte, reserve FROM texte_epdb JOIN fiche_epdb f ON f.id=fiche_id WHERE taxon_id=? ORDER BY f.id", (taxon,)):
            if not reserve:
                self.anglais[r].append(texte)

    def textes(self, trait):
        return list(dict.fromkeys(l["raw_value"] for l in self.mesures[trait]))

    def milieu(self, trait):
        """Médiane des sources. La valeur centrale donnée par la source passe avant le milieu de son étendue, faussé par les extrêmes."""
        v = []
        for l in self.mesures[trait]:
            if l["value_low"] is not None:
                m = re.match(r"(\d+(?:\.\d+)?)(?! à|\d|\.)", l["raw_value"])
                v.append(float(m[1]) if m and l["value_low"] <= float(m[1]) <= l["value_high"] else (l["value_low"] + l["value_high"]) / 2)
        return statistics.median(v) if v else None

    def en_anglais(self, *rubriques):
        """Textes d'origine, visibles et signalés comme anglais."""
        return "".join(f'<div class="origine"><p><b>{phrase(r)} (en anglais)</b></p>' + "".join(f'<p lang="en">{x(t)}</p>' for t in self.anglais[r]) + "</div>" for r in rubriques if self.anglais[r])


def photos(pl):
    """[(image en base64, légende, crédit)]. Seulement les photos choisies après les avoir regardées : EPDB en contient d'autres plantes, même un pont."""
    if not pl.fr.get("photos"):
        return []
    connues = {}
    for l in pl.db.execute("SELECT fichier, auteur, licence, origine FROM photo WHERE taxon_id=? AND fichier IS NOT NULL ORDER BY fichier", (pl.t,)):
        connues[l["fichier"].rsplit("/", 1)[-1]] = (p.RACINE / l["fichier"], l["auteur"], l["licence"], l["origine"])
    for l in pl.db.execute("SELECT chemin, auteur, licence, origine FROM photo_epdb JOIN fiche_epdb f ON f.id=fiche_id WHERE taxon_id=? ORDER BY chemin", (pl.t,)):
        connues[l["chemin"]] = (None, l["auteur"], l["licence"], l["origine"])
    choix = pl.fr["photos"]
    if manque := [c for c, _ in choix if c not in connues]:
        sys.exit(f"Photos absentes de la base pour cette plante : {manque}")
    toutes, zim, r = None, None, []
    for chemin, legende in choix:
        fichier, auteur, licence, origine = connues[chemin]
        if fichier:
            octets = fichier.read_bytes()
        else:
            if not zim:
                zim = essai_epdb.Zim(essai_epdb.ZIM)
                toutes = dict(zim.entrees())
            octets = zim.contenu(toutes[chemin])
        type_ = "png" if octets[:4] == b"\x89PNG" else "gif" if octets[:3] == b"GIF" else "webp" if octets[8:12] == b"WEBP" else "jpeg"
        r.append((f"data:image/{type_};base64,{base64.b64encode(octets).decode()}", legende, credit(auteur, licence, origine)))
    return r


def credit(auteur, licence, origine):
    auteur = re.sub(r"^\(c\) ", "", auteur or "auteur non précisé").split(", some rights")[0].split(", no rights")[0]
    licence = "CC0" if "publicdomain/zero" in licence else licence.rsplit("(", 1)[-1].rstrip(")")
    licence = re.sub(r"^https?://creativecommons\.org/licenses/([a-z-]+)/([\d.]+).*", r"CC \1 \2", licence)
    if licence.lower().startswith("cc"):
        licence = licence.upper().replace("CC-", "CC ")
    return f"{auteur}, {origine or 'origine non précisée'}, {licence}"


def dangers(pl):
    lignes = [tuple(l) for l in pl.fr.get("dangers", [])]
    tox = [v for v in pl.textes("TOXICITE_HUMAINE") if v not in ("nontoxic", "unknown")]
    if tox:
        parties = [PARTIES.get(v, v) for v in pl.textes("PARTIE_TOXIQUE")]
        dit = ", ".join(TOXIQUE.get(m, m) for v in tox for m in ([v] if v in TOXIQUE else v.split(", ")))
        lignes.append(("Signalée dans une base de plantes toxiques", phrase(dit) + (f" ({', '.join(parties)})." if parties else ".")))
    duke = pl.db.execute("SELECT terme, libelle, count(*) FROM danger_duke WHERE taxon_id=? GROUP BY 1 ORDER BY 3 DESC", (pl.t,)).fetchall()
    if duke:
        lignes.append(("Mentions anciennes, à vérifier", phrase(" ; ".join(f"{a}, {n} mention{'s' if n > 1 else ''}" for a, n in ((medical(q, w), n) for q, w, n in duke)) + ".")))
    reste = "" if pl.fr.get("dangers") else pl.en_anglais("dangers")
    reste += pl.en_anglais("effets toxiques documentés")
    sosies = pl.en_anglais("plantes dangereuses ressemblantes")
    if sosies:
        lignes.append(("Confusion possible avec une plante dangereuse", "Ne cueillez jamais cette plante dans la nature sans identification certaine."))
    if not lignes and not reste:
        return '<p>No content. Cela ne prouve pas que la plante est sans danger.</p>'
    return (liste(lignes) if lignes else "") + reste + sosies


def poison_epdb(pl):
    """Edible Plant Database écrit « Poisonous » parmi les parties mangées, ou « ZZZ » devant le nom : dans les deux cas, pas un aliment."""
    return bool(pl.db.execute("""SELECT 1 FROM fiche_epdb f LEFT JOIN texte_epdb x ON x.fiche_id=f.id AND x.rubrique='parties mangées'
        WHERE f.taxon_id=? AND (f.nom_source LIKE 'ZZZ %' OR x.texte LIKE 'Edible parts:%poisonous%' AND instr(lower(x.texte),'poisonous') < instr(x.texte||char(10),char(10)))""", (pl.t,)).fetchone())


def besoins(pl):
    r = ""
    for traits, nom, (a, b), (gauche, droite), paliers in BESOINS:
        l = next((l for t in traits for l in pl.mesures[t] if l["value_low"] is not None), None)
        if not l:  # pas d'indice : le conseil de culture, sans jauge, ou l'aveu qu'il manque
            conseils = faits(pl, ((nom, CONSEILS.get(nom, "")),))
            dit = f"{x(conseils[0][1])}<small>Conseil de culture, sans indice mesuré</small>" if conseils else "No content"
            r += f'<div class="besoin"><dt>{nom}</dt><dd><p>{dit}</p></dd></div>'
            continue
        bas, haut = l["value_low"], l["value_high"]
        m = float(l["raw_value"]) if re.fullmatch(r"[\d.]+", l["raw_value"]) else (bas + haut) / 2
        dit = next(d for seuil, d in paliers if m < seuil)
        if nom == "Lumière" and m >= 6.9 and any("Partial" in v for v in pl.textes("LUMIERE_CULTURE")):
            dit += ", supporte la mi-ombre"
        lettre = {"Lumière": "L", "Eau": "F", "Acidité du sol": "R", "Richesse du sol": "N"}[nom]
        indice = f"Ellenberg {lettre} = {'indifférente' if l['raw_value'] == 'x' else nombre(round(m, 1))} ({nombre(bas)} à {nombre(haut)}, échelle de 1 à {b})" if l["source_id"] == "ELL" else f"EIVE {lettre} = {nombre(round(m, 1))} (échelle de 0 à 10)"
        pos = lambda v: min(100, max(0, (v - a) / (b - a) * 100))
        g, large = pos(bas), max(5, pos(haut) - pos(bas))
        r += (f'<div class="besoin"><dt>{nom}</dt><dd><span class="reg"><i style="left:{min(g, 95):.0f}%;width:{large:.0f}%"></i></span>'
              f'<span class="bornes"><span>{x(gauche)}</span><span>{x(droite)}</span></span><p>{dit}<small>{indice}</small></p></dd></div>')
    return f'<dl class="besoins">{r}</dl>'


def taille(m):
    """Arrondie : à 10 cm près à partir de 30 cm, puis au dixième de mètre, au mètre dès 10 m."""
    if m < .95:
        return f"{round(m * 10) * 10 if m >= .3 else round(m * 100)} cm"
    return f"{nombre(round(m, 1) if m < 10 else round(m))} m"


def extension(pl):
    """Avancée latérale en cm par an : rhizomes, stolons ou drageons. Ce n'est pas la croissance des racines."""
    return pl.milieu("EXTENSION_CLONALE") or pl.milieu("PLA_EXTENSION")


def dessins(pl):
    """Dessin schématique : hauteur, profondeur et extension clonale sont à la même échelle, sauf quand elles sortiraient du cadre."""
    h, r = pl.milieu("HAUTEUR") or pl.milieu("PLA_HAUTEUR"), pl.milieu("PROFONDEUR_RACINES")
    bois = "herbacée" not in pl.textes("LED_LIGNEUX") and (h or 0) > 1.5 and any(re.search("tree|shrub|arbre|arbuste|woody|ligneuse", v) for t in ("PORT", "LIGNEUX", "LED_LIGNEUX", "STRATE", "FORME_VIE") for v in pl.textes(t))
    if bois:
        corps = '<path d="M110 240 V120" stroke-width="9"/><path d="M110 170 L80 130 M110 160 L142 124" stroke-width="4"/>'
        plein = '<path d="M110 60 C60 56 34 92 48 124 C56 150 90 148 110 144 C134 150 168 148 174 120 C184 86 156 58 110 60Z" fill="#3F6B3A"/>'
    else:
        corps = '<path d="M110 240 V66"/>'
        plein = "".join(f'<path d="M110 {y} q{s * 18} -30 {s * 52} -26 q{-s * 12} 26 {-s * 52} 26Z" fill="#3F6B3A"/>' for y, s in ((218, 1), (190, -1), (162, 1), (134, -1), (108, 1), (86, -1)))
        plein += '<circle cx="110" cy="62" r="7" fill="#E3A22B"/>'
    ext = extension(pl)
    g = min(96, max(14, ext / 100 / h * 182)) if ext and h else 45 if ext else 0
    if ext:  # la jeune pousse, au bout du rhizome
        corps += f'<path d="M{110 - g:.0f} 240 v-16" stroke-width="2"/>'
        plein += f'<path d="M{110 - g:.0f} 228 q-3 -13 -13 -14 q1 12 13 14 q3 -13 13 -14 q-1 12 -13 14Z" fill="#3F6B3A"/>'
    cote = f'<g class="cote"><path d="M190 58 V240 M185 58 h10"/><text x="198" y="152">{taille(h)}</text></g>' if h else ""
    air = f'<svg class="plante" viewBox="0 0 250 240" width="250" height="240" role="img" aria-label="Hauteur : {taille(h) if h else "inconnue"}"><g fill="none" stroke="#3F6B3A" stroke-width="3" stroke-linecap="round">{corps}</g>{plein}{cote}</svg>'
    f = min(150, max(14, r / h * 182)) if r and h else 60
    racines = "".join(f'<path d="M110 0 Q{110 + d * .3:.0f} {f * .5:.0f} {110 + d} {f * k:.0f}"/>' for d, k in ((-58, .55), (-30, .85), (0, 1), (26, .9), (54, .6)))
    cote = f'<g class="cote clair"><path d="M190 0 V{f:.0f} M185 {f:.0f} h10"/><text x="198" y="{max(14, f / 2 + 4):.0f}">{taille(r)}</text></g>' if r else ""
    bas, dit = f + 8, f"Profondeur moyenne des racines : {taille(r) if r else 'inconnue'}"
    if ext:
        racines += f'<path d="M110 0 C106 12 {110 - g * .5:.0f} 12 {110 - g:.0f} 0" stroke="#E3A22B" stroke-width="4"/>'
        bas, dit = f + 46, dit + f". Extension clonale : {nombre(round(ext, 0 if ext >= 10 else 1))} cm par an"
        cote += f'<g class="cote clair"><path d="M{110 - g:.0f} {f + 14:.0f} H110 M{110 - g:.0f} {f + 9:.0f} v10 M110 {f + 9:.0f} v10"/><text x="{110 - g / 2:.0f}" y="{f + 34:.0f}" text-anchor="middle">{nombre(round(ext, 0 if ext >= 10 else 1))} cm par an</text></g>'
    sol = f'<svg class="plante" viewBox="0 0 250 {bas:.0f}" width="250" height="{bas:.0f}" role="img" aria-label="{dit}"><g fill="none" stroke="#E8D3B5" stroke-width="2" stroke-linecap="round">{racines}</g>{cote}</svg>'
    return air, sol


def sous_terre(pl):
    l = []
    if (v := pl.milieu("PROFONDEUR_RACINES")) is not None:
        l.append(("Racines", f"Environ {taille(v)} de profondeur en moyenne"))
    if (v := pl.milieu("PLA_BOURGEONS_PROFONDEUR")) is not None and any("vivace" in y for y in pl.textes("PLA_FORME_VIE")):
        l.append(("Bourgeons végétatifs enterrés", f"Vers {nombre(round(v))} cm : elle peut repartir après un sarclage"))
    if v := extension(pl):
        l.append(("Extension clonale", f"Environ {nombre(round(v))} cm par an" + (". Prévoyez de la contenir dans une petite planche" if v >= 10 else "") if v >= 1 else "Moins de 1 cm par an"))
    if m := [v for v in pl.textes("MYCORHIZE")]:
        observe = next((re.search(r"\((\d+) observations sur (\d+)\)", v) for v in m if v.startswith(("AM", "EcM", "ErM", "OM"))), None)
        if any(v.startswith(("AM", "EcM", "ErM", "OM")) for v in m):
            l.append(("Symbiose mycorhizienne", ", ".join(dict.fromkeys(phrase(dire("MYCORHIZE", v.split(" (")[0], "GROOT")[0]) for v in m if not v.startswith("NM"))) + (f" ({observe[1]} observations sur {observe[2]})" if observe else "")))
        elif any(v.startswith("NM") for v in m):
            l.append(("Symbiose mycorhizienne", "Ne forme pas de mycorhizes d'après nos sources"))
    a = conseil.azote(pl.db, pl.t)
    l.append(("Azote", {"oui": "Fixe l'azote de l'air", "non": "Ne fixe pas l'azote de l'air"}.get((a or "").split()[0].strip(",;:") if a else "", a or "No content")))
    return liste(l, "")


def floraison(pl):
    if pl.spores:
        f = faits(pl, (("", "PLA_FLORAISON"),))
        return "Pas de fleurs", "<p>Cette plante se reproduit par des spores." + (f" Sporulation notée en République tchèque : {x(f[0][1][:1].lower() + f[0][1][1:])}." if f else "") + "</p>"
    v = dict(pl.db.execute("SELECT mois, observations FROM calendrier_photo WHERE taxon_id=? AND organe='fleur' AND zone=?", (pl.t, essai_photos.ZONES[0])).fetchall())
    total = sum(v.values())
    if total < 20:
        f = pl.textes("PLA_FLORAISON")
        return "Les fleurs", f"<p>Floraison notée en République tchèque : {x(f[0])}.</p>" if f else "<p>Trop peu d’observations pour dire quand elle fleurit.</p>" if total else VIDE
    fort = [m for m in range(1, 13) if v.get(m, 0) >= max(v.values()) * .5]
    suivis = fort == list(range(fort[0], fort[-1] + 1))
    de = lambda m: "d’" if MOIS_LONGS[m - 1][0] in "ao" else "de "
    titre = f"En fleur surtout en {MOIS_LONGS[fort[0] - 1]}" if len(fort) == 1 else f"En fleur surtout {de(fort[0])}{MOIS_LONGS[fort[0] - 1]} à {MOIS_LONGS[fort[-1] - 1]}" if suivis else "En fleur à plusieurs moments de l’année"
    barres = "".join(f'<li><span class="barre" style="height:{max(1, v.get(m, 0) / max(v.values()) * 88):.0f}%"></span><span class="m">{MOIS[m - 1]}</span><span class="sr">{v.get(m, 0)} observations</span></li>' for m in range(1, 13))
    return titre, f'<ul class="cal" aria-label="Observations en fleur par mois">{barres}</ul><p class="note">{total} observations Pl@ntNet en France et autour. Elles montrent quand on la photographie en fleur, pas une mesure de floraison.</p>'


def insectes(pl):
    ls = pl.db.execute("SELECT * FROM visite_fleur WHERE taxon_id=?", (pl.t,)).fetchall()
    if not ls:
        n = pl.db.execute("SELECT count(DISTINCT organisme) FROM relation_vivante WHERE taxon_id=? AND categorie IN ('fleur','pollinisation') AND groupe='insecte'", (pl.t,)).fetchone()[0]
        return f"<p>{n} espèces d’insectes ont été notées sur ses fleurs dans le monde.</p>" if n else VIDE
    GROUPES = (("Syrphes", "Diptera, Syrphidae", lambda l: l["famille"] == "Syrphidae", "Les larves de nombreuses espèces sont aphidiphages : elles mangent des pucerons."), ("Abeilles", "Hymenoptera, Apoidea", lambda l: l["famille"] in ABEILLES, ""),
               ("Papillons", "Lepidoptera", lambda l: l["ordre"] == "Lepidoptera", ""), ("Coléoptères", "Coleoptera", lambda l: l["ordre"] == "Coleoptera", ""), ("Autres diptères", "Diptera", lambda l: l["ordre"] == "Diptera" and l["famille"] != "Syrphidae", ""),
               ("Autres hyménoptères", "Hymenoptera", lambda l: l["ordre"] == "Hymenoptera" and l["famille"] not in ABEILLES, ""))
    quoi, compte = [], {}
    for nom, latin, garder, note in GROUPES:
        g = sorted((l for l in ls if garder(l)), key=lambda l: (l["preuve"] or 9, -l["etudes"], -l["releves"]))
        compte[nom] = len(g)
        if g:
            especes = [l["organisme"] for l in g if " " in l["organisme"]][:4]
            quoi.append((f"{nom} ({latin}) : {len(g)}", (f"{note} " if note else "") + ("Par exemple " + ", ".join(f"*{n}*" for n in especes) + "." if especes else "")))
    syrphes, abeilles = compte["Syrphes"], compte["Abeilles"]
    prouves = sum(l["preuve"] in (1, 2) for l in ls)
    combien = "Beaucoup" if len(ls) >= 100 else "Un bon nombre" if len(ls) >= 30 else "Quelques espèces connues"
    if pl.spores:
        return f"<p>{combien}, d’après les relevés faits en Europe. Cette plante n’a pas de fleurs : ces insectes ont seulement été vus sur elle, ils ne la pollinisent pas.</p>" + liste(quoi)
    return (f"<p>{combien}, d’après les relevés faits en Europe.</p>" + liste(quoi) + f"<details><summary>Les chiffres</summary><p>{len(ls)} espèces d’insectes ou groupes ont été vus sur ses fleurs en Europe, dont {syrphes} syrphes et {abeilles} abeilles. "
            f"Pour {prouves} d’entre eux, des chercheurs ont trouvé du pollen sur l’insecte ou confirmé qu’il pollinise la plante. Les autres ont seulement été vus sur la fleur, ou leur rôle n’est pas précisé.</p></details>")


def associations(pl):
    db, t = pl.db, pl.t
    tous = [q for q in conseil.preuves(db, t) if q["conditions"] in ("champ", "serre")]
    cosinus = conseil.ravageurs_communs(db, t)
    exclues = {q["autre"] for q in tous if q["direction"] != "exercé" and q["verdict"]}
    pistes, pourquoi = conseil.calculer_pistes(db, t, False, cosinus, exclues)
    pistes = pistes[:5]
    trad = [l[0] for l in db.execute("SELECT compagne_id FROM compagnonnage WHERE taxon_id=? UNION SELECT taxon_id FROM compagnonnage WHERE compagne_id=?", (t, t))]
    noms = conseil.noms_fr(db, {q["autre"] for q in tous} | {l[1] for l in pistes} | set(trad))
    scientifique = lambda a: db.execute("SELECT name FROM taxon_info WHERE taxon_id=?", (a,)).fetchone()[0]
    nom = lambda a: f"{noms[a]} (*{scientifique(a)}*)" if a in noms else f"*{scientifique(a)}*"
    par = defaultdict(list)
    for q in tous:
        par[q["autre"]].append(q)
    DIT = {"reçu": {1: "l'aide à pousser", -1: "la freine", 0: "pas d'effet net sur elle"}, "exercé": {1: "en profite", -1: "en souffre", 0: "ne réagit pas nettement"},
           "mutuel": {1: "ensemble, elles demandent moins de terrain que séparées", -1: "ensemble, elles demandent plus de terrain que séparées", 0: "ni gain ni perte de terrain"}}
    mesure = []
    for a, qs in sorted(par.items(), key=lambda y: (-max((q["verdict"] for q in y[1] if q["direction"] != "exercé"), default=-2), -sum(q["n"] for q in y[1]))):
        phrases = []
        for d in ("mutuel", "reçu", "exercé"):
            vs = {q["verdict"] for q in qs if q["direction"] == d}
            if vs:
                phrases.append(DIT[d][vs.pop()] if len(vs) == 1 else {"reçu": "effets contradictoires sur elle", "exercé": "réagit différemment selon les essais", "mutuel": "résultats contradictoires ensemble"}[d])
        chiffres = defaultdict(list)
        for q in qs:
            unite, _, v = conseil.dire(q).split(" : ", 1)[1].split(" (")[0].rpartition(" ") if "%" not in conseil.dire(q) else ("", "", conseil.dire(q).split(" : ", 1)[1].split(" (")[0])
            chiffres[(unite + {"mutuel": "", "reçu": " reçu", "exercé": " exercé"}[q["direction"]]).strip()].append(v.replace(".", ",").replace("-", "−"))
        chiffres = [f"{k} {' et '.join(dict.fromkeys(v))}" for k, v in sorted(chiffres.items(), key=lambda y: "exercé" in y[0])]
        etudes = len({r for q in qs for r in q["references"]})
        lieux = " et ".join(sorted({{"champ": "au champ", "serre": "en serre"}[q["conditions"]] for q in qs}))
        mesure.append((nom(a), f"{phrase(' ; en retour, '.join(phrases))} ({lieux}, {etudes} étude{'s' if etudes > 1 else ''}). {phrase(' ; '.join(chiffres))}"))
    r = '<div class="large"><h3>Mesuré dans des essais</h3>' + (liste(mesure[:10]) + (f'{pli(f"Les {len(mesure) - 10} autres plantes essayées", liste(mesure[10:]))}' if len(mesure) > 10 else "") if mesure else VIDE) + '<p class="note">RII : indice d’interaction, de −1 (forte concurrence) à +1 (forte facilitation). LER : surface équivalente, au-dessus de 1 le mélange économise du terrain. Une valeur en % compare la croissance avec et sans la voisine.</p></div>'
    r += '<div><h3>Pistes calculées, à essayer</h3>'
    if pistes:
        r += '<p class="note">Hauteurs différentes et peu de ravageurs communs. Aucun essai ne les prouve.</p>' + liste([(nom(a), f"L'une est {nombre(round(h, 1))} fois plus haute que l'autre ; {c * 100:.0f} % de ravageurs communs") for _, a, h, c, _ in pistes])
    else:
        r += f"<p>{x(pourquoi or 'Aucune plante ne convient.')}</p>"
    r += '</div><div><h3>Tradition, non vérifiée</h3>'
    r += (f'<p class="note">Associations citées par Permapeople.</p><p>{latin(", ".join(sorted(map(nom, trad), key=lambda n: n.lower().lstrip("*"))))}.</p>' if trad else "" if pl.fr.get("reputation") else VIDE)
    if pl.fr.get("reputation"):
        r += f'<p style="margin-top:12px">{x(pl.fr["reputation"])}</p>'
    return r + "</div>"


def pli(titre, contenu, ouvert=False):
    return f"<details{' open' if ouvert else ''}><summary>{x(titre)}</summary>{contenu}</details>" if contenu else ""


def valeur(l, unite):
    """(texte, entièrement en français ?)"""
    brut, ok = dire(l["trait_id"], l["raw_value"], l["source_id"])
    if not re.fullmatch(r"-?[\d.]+(e-?\d+)?", brut):
        return re.sub(r"(?<![\d.])(\d+)\.(\d+)(?![\d.])", r"\1,\2", savant(l["trait_id"], brut)), ok
    unite = unite if unite and not unite.startswith("indice") and unite != "pH" else ""
    t = nombre(float(brut), unite)
    bas, haut = l["value_low"], l["value_high"]
    return t + (f" (de {nombre(bas)} à {nombre(haut)})" if bas is not None and haut is not None and nombre(bas) != nombre(haut) else ""), True


def tableau(pl, n):
    """Toutes les mesures de la catégorie n, sans exception. Les valeurs identiques sont réunies."""
    lignes = []
    for trait in RANGEMENT.get(n, "").split():
        groupes = defaultdict(list)
        for l in pl.mesures[trait]:
            groupes[valeur(l, pl.unites[trait][1])].append(pl.titres[l["source_id"]] + (" (groupe d'espèces proches)" if l["context_id"] else ""))
        for l, nom in pl.sous[trait]:
            texte, ok = valeur(l, pl.unites[trait][1])
            groupes[(f"{texte} ({nom})", ok)].append(pl.titres[l["source_id"]])
        for (texte, ok), sources_ in groupes.items():
            lignes.append(f'<tr><th scope="row">{x(LIBELLES.get(trait, pl.unites[trait][0]))}<small>{x(pl.unites[trait][2])}</small></th><td{"" if ok else " lang=en"}>{x(texte)}</td><td>{x(", ".join(dict.fromkeys(sources_)))}</td></tr>')
    if not lignes:
        return ""
    return pli(f"Toutes les mesures ({len(lignes)})", f'<div class="defile"><table><thead><tr><th>Donnée</th><th>Valeur</th><th>Source</th></tr></thead><tbody>{"".join(lignes)}</tbody></table></div>', any(" lang=en>" in l for l in lignes))


def faits(pl, paires):
    """Un fait simple par titre, tiré du premier caractère renseigné : en français si possible, sinon dans la langue d'origine. Les autres valeurs sont dans « Toutes les mesures »."""
    def espece(traits, francais):
        for trait in traits:
            # la valeur donnée sous le nom exact de la plante passe avant celle d'un synonyme
            for l in sorted(pl.mesures[trait], key=lambda l: "(sous le nom " in l["raw_value"] and f"(sous le nom {pl.latin})" not in l["raw_value"]):
                t, ok = valeur(l, pl.unites[trait][1])
                if ok == francais and "non précisée" not in t:
                    t = re.sub(r" \(sous le nom [^)]*\)", "", t)
                    t = re.split(r" \(\d+\)", t)[0] if trait.startswith("LED_") else t  # la réponse la plus fréquente
                    return phrase(t + (" m" if trait == "PLA_HAUTEUR" else "") + ("" if ok else " (en anglais)"))

    def sous_especes(traits, francais):
        for trait in traits:
            dits = defaultdict(list)
            for l, nom in pl.sous[trait]:
                t, ok = valeur(l, pl.unites[trait][1])
                if ok == francais:
                    dits[t + (" m" if trait == "PLA_HAUTEUR" else "")].append(nom)
            if dits:
                return phrase(" ; ".join(f"{t} ({', '.join(noms)})" for t, noms in dits.items()) + ("" if francais else " (en anglais)"))

    r = []
    for titre, traits in paires:
        traits = traits.split()
        if t := espece(traits, True) or sous_especes(traits, True) or espece(traits, False) or sous_especes(traits, False):
            r.append((titre, t))
    return r


def identite(pl):
    db, t = pl.db, pl.t
    fr = [l[0] for l in db.execute("SELECT DISTINCT name FROM vernacular_name WHERE taxon_id=? ORDER BY source_id='T12' DESC, rowid", (t,))]
    syn = [l[0] for l in db.execute("SELECT DISTINCT name FROM taxon_name WHERE taxon_id=? AND status='synonym' ORDER BY name", (t,))]
    var = db.execute("SELECT id, nom FROM variete WHERE taxon_id=? ORDER BY nom", (t,)).fetchall()
    l = [("Nom scientifique", f"*{pl.latin}*"), ("Famille", phrase(FAMILLES.get(pl.famille, pl.famille))), ("Noms français", ", ".join(fr) or "No content")]
    if pl.textes("CULTIVEE"):
        l.append(("Cultivée", "Oui, d'après Kew"))
    l.append(("Variétés cultivées", f"{len(var)} décrites" if var else "No content"))
    details = "".join(f"<li><b>{x(nom)}</b> " + x(" ; ".join(f"{a} : {b}" for a, b in db.execute("SELECT caractere, valeur FROM variete_valeur WHERE variete_id=?", (i,)))) + "</li>" for i, nom in var)
    return liste(l, "liste deuxcol") + pli(f"Autres noms scientifiques ({len(syn)})", f"<p><i>{x(', '.join(syn))}</i></p>" if syn else "") + pli("Détail des variétés, en partie en anglais", f'<ul class="liste">{details}</ul>' if details else "", True)


def categorie_photos(pl, images):
    galerie = "".join(f'<figure><img src="{i}" alt="{x(l or pl.nom)}"><figcaption>{x(l)}<small>{x(c)}</small></figcaption></figure>' for i, l, c in images)
    r = f'<div class="galerie">{galerie}</div>' if galerie else "<p>Les photos disponibles n’ont pas encore été vérifiées : elles ne sont pas affichées.</p>" if pl.db.execute("SELECT 1 FROM photo WHERE taxon_id=? UNION ALL SELECT 1 FROM photo_epdb JOIN fiche_epdb f ON f.id=fiche_id WHERE f.taxon_id=?", (pl.t, pl.t)).fetchone() else VIDE
    liens = pl.db.execute("SELECT organe, url, auteur, licence FROM photo WHERE taxon_id=? AND url LIKE 'https://%' AND organe IS NOT NULL ORDER BY organe, url", (pl.t,)).fetchall()
    r += pli(f"Liens vers {len(liens)} autres photos, non vérifiées", '<ul class="liste">' + "".join(f'<li><a href="{html.escape(u, quote=True)}" rel="noreferrer">{x(phrase(o))}</a> {x(a or "auteur non précisé")}, {x(li)}</li>' for o, u, a, li in liens) + "</ul>" if liens else "")
    titre, cal = floraison(pl)
    return r + f'<div class="sous"><h3>{titre}</h3><div class="etroit">{cal}</div></div>'


def graines(pl):
    l = []
    if (v := pl.milieu("SID_MASSE") or pl.milieu("LED_MASSE_GRAINE") or pl.milieu("MASSE_GRAINE")) is not None:
        l.append(("Poids", f"Environ {nombre(v, 'mg')} par graine" + (f", soit {nombre(1000 / v)} graines par gramme" if v else "")))
    l += faits(pl, (("Germination en laboratoire", "SID_GERMINATION"), ("Comportement à la conservation", "SID_STOCKAGE")))
    if s := re.match(r"plus d'un an dans (\d+) % de (\d+) essais", (pl.textes("LED_STOCK") or [""])[0]):
        l.append(("Banque de graines du sol", f"Encore vivantes après un an dans {s[1]} % de {s[2]} essais"))
    else:
        l += faits(pl, (("Banque de graines du sol", "STOCK_GRAINES LED_LONGEVITE"),))
    if g := [m for m in pl.mesures["LED_GRAINES"] if m["value_high"]]:
        bas, haut = (f"{g[0][k]:,.0f}".replace(",", " ") for k in ("value_low", "value_high"))
        l.append(("Nombre", (f"Environ {haut}" if bas == haut else f"De {bas} à {haut}") + (" spores" if pl.spores else " graines") + " par plante"))
    l += faits(pl, (("Dissémination", "PLA_DISPERSION DISPERSION SID_DISPERSION LED_DISPERSION"),))
    return liste(l, "liste deuxcol") if l else ""


def vivants(pl):
    db, t = pl.db, pl.t
    NOMS = {"nuisible": "La mangent, la parasitent ou la rendent malade", "bénéfique": "L'aident, surtout en la pollinisant", "inconnu": "Vus avec elle, effet inconnu"}
    r = '<div class="deux"><div><h3>Les insectes qu’elle attire</h3>' + insectes(pl) + "</div><div><h3>Ravageurs et maladies</h3>"
    nuisibles = db.execute("SELECT groupe, organisme, max(etudes) n FROM relation_vivante WHERE taxon_id=? AND effet='nuisible' GROUP BY 1,2 ORDER BY 1, n DESC, 2", (t,)).fetchall()
    if pl.fr.get("ravageurs"):
        r += f"<p>{latin(pl.fr['ravageurs'])}</p>"
    elif nuisibles:
        tete = sorted((l for l in nuisibles if " " in l[1]), key=lambda l: -l[2])[:8]
        r += f"<p>Les plus souvent signalés dans le monde : <i>{x(', '.join(l[1] for l in tete))}</i>. Ils ne sont pas forcément présents chez vous.</p>"
    else:
        r += VIDE
    ennemis = db.execute("SELECT count(DISTINCT a.organisme) FROM auxiliaire a JOIN (SELECT DISTINCT organisme FROM relation_vivante WHERE taxon_id=? AND effet='nuisible') n ON n.organisme=a.proie", (t,)).fetchone()[0]
    if ennemis:
        r += f"<p><b>Ennemis naturels :</b> la base connaît {ennemis} espèces qui s’attaquent à ses ravageurs.</p>"
    r += "</div></div>"
    par = defaultdict(list)
    for g, o, _ in nuisibles:
        par[g].append(o)
    r += pli(f"Tous les ravageurs et maladies signalés ({len(nuisibles)})", liste([(f"{phrase(g)} ({len(v)})", ", ".join(v)) for g, v in par.items()]) if par else "")
    eppo = db.execute("SELECT organisme, group_concat(DISTINCT statut) FROM hote_eppo WHERE taxon_id=? GROUP BY 1 ORDER BY 1", (t,)).fetchall()
    r += pli(f"Organismes surveillés par l’EPPO ({len(eppo)})", "<p>" + x(", ".join(f"{o} ({s})" for o, s in eppo)) + "</p>" if eppo else "")
    visites = db.execute("SELECT coalesce(ordre, 'ordre non précisé'), organisme FROM visite_fleur WHERE taxon_id=? ORDER BY ordre IS NULL, ordre, organisme", (t,)).fetchall()
    ordres = defaultdict(list)
    for o, n in visites:
        ordres[o].append(n)
    r += pli(f"Tous les visiteurs {'' if pl.spores else 'des fleurs '}relevés en Europe ({len(visites)})", liste([(f"{o} ({len(v)})", ", ".join(v)) for o, v in ordres.items()]) if ordres else "")
    for effet, titre in (("bénéfique", "Organismes signalés comme bénéfiques"), ("inconnu", "Organismes vus avec elle, effet inconnu")):
        noms = defaultdict(list)
        for g, o in db.execute("SELECT DISTINCT groupe, organisme FROM relation_vivante WHERE taxon_id=? AND effet=? ORDER BY 1, 2", (t, effet)):
            noms[g].append(o)
        r += pli(f"{titre} ({sum(map(len, noms.values()))})", liste([(f"{phrase(g)} ({len(v)})", ", ".join(v)) for g, v in noms.items()]) if noms else "")
    tous = db.execute("SELECT effet, groupe, count(DISTINCT organisme) n FROM relation_vivante WHERE taxon_id=? GROUP BY 1,2 ORDER BY 1, n DESC", (t,)).fetchall()
    bilan = defaultdict(list)
    for effet, g, n in tous:
        bilan[effet].append(f"{g} : {n}")
    return r + pli("Tous les êtres vivants liés à cette plante, en nombres", liste([(NOMS[k], " ; ".join(v)) for k, v in bilan.items()]) if bilan else "")


def concurrence(pl):
    l = []
    if v := extension(pl):
        l.append(("Extension clonale", f"D'environ {nombre(round(v))} cm par an" + (". Prévoyez de la contenir dans une petite planche" if v >= 10 else "") if v >= 1 else "Moins de 1 cm par an"))
    l += faits(pl, (("Après une coupe ou un feu", "REJETS"), ("Multiplication végétative", "MULTIPLICATION"), ("Organe clonal", "PLA_ORGANE LED_PROPAGATION"), ("Alerte", "ALERTE")))
    if (v := pl.milieu("PLA_ICS")) is not None:
        l.append(("Indice de succession (ICS)", f"{'Très fréquente' if v >= 7 else 'Assez fréquente' if v >= 4 else 'Rare'} parmi les plantes qui recolonisent ({v:.0f} sur 9)"))
    l += faits(pl, (("Domine souvent", "PLA_DOMINE"),))
    e_ = [q for q in conseil.preuves(pl.db, pl.t) if q["direction"] == "exercé" and q["conditions"] in ("champ", "serre")]
    if e_:
        l.append(("Concurrence mesurée", f"Sur {len({q['autre'] for q in e_})} plantes essayées : {len({q['autre'] for q in e_ if q['verdict'] == -1})} freinées, {len({q['autre'] for q in e_ if q['verdict'] == 1})} favorisées dans au moins un essai"))
    return liste(l, "liste deuxcol") if l else ""


def traditions(pl):
    usages = pl.db.execute("SELECT famille, terme, libelle, count(*) n FROM usage_traditionnel WHERE taxon_id=? AND famille IS NOT 'danger' GROUP BY 1,2 ORDER BY 1 IS NULL, 1, n DESC", (pl.t,)).fetchall()
    par = defaultdict(list)
    for f, terme, l, n in usages:
        par[f or "en anglais"].append(f"{medical(terme, l)} : {n}")
    return pli(f"Usages traditionnels dans le monde ({len(usages)})", "<p>Ce que des gens ont fait de cette plante, avec le nombre de mentions. Cela ne prouve ni l’efficacité ni l’absence de danger.</p>" + liste([(phrase(f), " ; ".join(v)) for f, v in par.items()]) if par else "", True)


def composition(pl):
    db, t = pl.db, pl.t
    freres = [l[0] for l in db.execute("SELECT taxon_id FROM taxon_info WHERE taxon_id=? OR status='accepted' AND (name LIKE ? OR name LIKE ?)", (t, pl.latin + " subsp. %", pl.latin + " var. %"))]
    etats = defaultdict(list)
    for l in db.execute(f"SELECT id, nom, etat FROM aliment WHERE taxon_id IN ({','.join('?' * len(freres))}) ORDER BY nom", freres):
        etats[l["etat"]].append(l)
    r = '<div class="deux"><div><h3>Valeurs nutritionnelles</h3>'
    if etats:
        etat = next(k for k in ("cru", "séché", "non précisé", "cuit", "transformé") if k in etats)
        v, unite = defaultdict(list), {}
        ids = [a["id"] for a in etats[etat]]
        for c, u, q in db.execute(f"SELECT n.commun, n.unite, t.valeur FROM teneur t JOIN nutriment n ON n.id=t.nutriment_id WHERE n.commun IS NOT NULL AND t.operateur='=' AND t.aliment_id IN ({','.join('?' * len(ids))})", ids):
            v[c].append(q)
            unite[c] = u
        lignes = "".join(f"<tr><th scope=row>{x(nom)}</th><td>{nombre(statistics.median(v[k]), unite[k])}</td></tr>" for k, (_, _, nom) in essai_nutrition.COMMUNS.items() if v[k])
        r += f"<p>Pour 100 g, état « {etat} » : {x(', '.join(a['nom'] for a in etats[etat][:3]))}{'…' if len(ids) > 3 else ''}.</p><table><tbody>{lignes}</tbody></table>"
    else:
        r += VIDE
    r += "</div><div><h3>Molécules signalées</h3>"
    noms = db.execute("SELECT c.nom, c.classe, max(pc.teneur_max_ppm) m, group_concat(DISTINCT pc.partie) FROM plante_compose pc JOIN compose c ON c.id=pc.compose_id WHERE pc.taxon_id=? GROUP BY c.id ORDER BY c.nom COLLATE NOCASE", (t,)).fetchall()
    if noms:
        doses = sorted((l for l in noms if l[2] and l[0].lower() not in GENERALITES), key=lambda l: -l[2])[:10]
        r += f"<p>{len(noms)} molécules ou constituants, dont {sum(l[2] is not None for l in noms)} dosés. Leur présence ne dit rien d’un effet sur la santé.</p>"
        # la thuyone porte plusieurs noms et n'a souvent pas de teneur : sans ceci elle n'apparaîtrait que dans la liste complète
        thuyone = db.execute("SELECT count(DISTINCT pc.source_id), max(pc.teneur_max_ppm) FROM plante_compose pc JOIN compose c ON c.id=pc.compose_id WHERE pc.taxon_id=? AND c.nom LIKE '%thujone%'", (t,)).fetchone()
        if thuyone[0]:
            combien = f"jusqu'à {nombre(thuyone[1] / 1000)} g par kg" if thuyone[1] else "sans teneur dans la base"
            r += liste([("À surveiller : thuyone", f"Monoterpène neurotoxique à forte dose. Signalée par {thuyone[0]} source{'s' if thuyone[0] > 1 else ''}, {combien}." + (" Voir les précautions." if pl.fr.get("dangers") else ""))])
        toxiques = [l[0] for l in db.execute("SELECT DISTINCT c.nom FROM plante_compose pc JOIN compose c ON c.id=pc.compose_id WHERE pc.taxon_id=? AND pc.source_id='TPPT' ORDER BY 1", (t,))]
        if toxiques:
            r += liste([("Composés recensés dans la base de phytotoxines TPPT", ", ".join(MOLECULES.get(n.lower(), n) for n in toxiques) + ". Une présence ne donne pas la dose.")])
        if doses:
            r += "<p>Les plus abondants, teneur la plus haute trouvée :</p>" + liste([(phrase(MOLECULES.get(a.lower(), a)), f"{nombre(m / 1000)} g par kg ({', '.join(MORCEAUX.get(q, q) for q in parties.split(',') if q) or 'partie non précisée'})") for a, _, m, parties in doses])
    else:
        r += VIDE
    r += "</div></div>"
    actes = defaultdict(set)
    for n, a in db.execute("SELECT c.nom, a.activite FROM plante_compose pc JOIN compose c ON c.id=pc.compose_id JOIN activite_compose a ON a.compose_id=c.id WHERE pc.taxon_id=?", (t,)):
        actes[n].add(a)
    lues = "<p>Activités de chaque molécule isolée, souvent à forte dose ou en laboratoire. Elles ne décrivent pas l'effet de la plante.</p><div lang=en>" + liste([(n, ", ".join(sorted(v, key=str.lower))) for n, v in sorted(actes.items(), key=lambda q: q[0].lower())]) + "</div>" if actes else ""
    r += pli(f"Activités biologiques signalées ({len(actes)} molécules), en anglais", lues, True)
    return r + pli(f"Toutes les molécules ({len(noms)}), noms internationaux", f"<p lang=en>{x(' ; '.join(l[0] for l in noms))}</p>" if noms else "")


def lieux(pl):
    db, t = pl.db, pl.t
    l = [("Son milieu", pl.fr["habitat"])] if pl.fr.get("habitat") else []
    s = db.execute("SELECT libelle FROM statut_france WHERE taxon_id=? AND territoire='France métropolitaine' ORDER BY nom_source=? DESC", (t, pl.latin)).fetchone()
    if s:
        l.append(("En France métropolitaine", phrase(s[0])))
    monde = db.execute("SELECT continent, sum(introduite=0), sum(introduite) FROM repartition JOIN zone ON code=zone_code WHERE taxon_id=? AND eteinte=0 AND douteuse=0 GROUP BY 1 ORDER BY 2 DESC, 3 DESC", (t,)).fetchall()
    if monde:
        l.append(("Dans le monde", " ; ".join(f"{CONTINENTS.get(c, c)} : " + ", ".join(y for y in (f"d'origine dans {a} régions" if a else "", f"introduite dans {b}" if b else "") if y) for c, a, b in monde)))
    env = dict(db.execute("SELECT source_id||statut, regions FROM envahissante WHERE taxon_id=?", (t,)).fetchall())
    if e_ := conseil.envahissante(db, t):
        l.append(("Envahissante ailleurs" if "régions" in e_ else "Envahissante", phrase(e_.lower())))
    elif env:
        l.append(("Hors de chez elle", f"Installée dans {max(env.values())} régions du monde"))
    r = liste(l) if l else ""
    outre = db.execute("SELECT territoire, libelle FROM statut_france WHERE taxon_id=? AND territoire<>'France métropolitaine' AND nom_source=? ORDER BY 1", (t, pl.latin)).fetchall()
    r += pli("Outre-mer", liste(outre) if outre else "")
    milieux = db.execute("SELECT h.code, h.name, max(frequence) f FROM habitat_espece JOIN habitat h ON h.code=habitat_code WHERE taxon_id=? GROUP BY 1 ORDER BY f DESC", (t,)).fetchall()
    r += pli(f"Milieux naturels en Europe ({len(milieux)}), noms anglais", '<ul class="liste">' + "".join(f"<li lang=en>{x(n)}{f' <span lang=fr>(dans {f:.0f} % des relevés)</span>' if f else ''}</li>" for _, n, f in milieux) + "</ul>" if milieux else "", True)
    amies = e.compagnes(db, t)
    noms = [a[0] for a in amies]
    return r + pli("Plantes souvent trouvées avec elle", f"<p><i>{x(', '.join(noms))}</i>. Pousser ensemble ne prouve pas qu’elles s’aident.</p>" if noms else "")


def commune(pl):
    db = pl.db
    ls = db.execute("SELECT count(*), min(substr(date,1,4)), max(substr(date,1,4)) FROM observation_locale WHERE taxon_id=?", (pl.t,)).fetchone()
    lieu = re.sub(r" [(][0-9]+[)]$", "", essai_milieu.LIEU[0])
    l = [(f"Vue à {lieu}", f"{ls[0]} observation{'s' if ls[0] > 1 else ''}" + (f", {'en ' + ls[1] if ls[1] == ls[2] else 'entre ' + ls[1] + ' et ' + ls[2]}" if ls[1] else "") if ls[0] else "Aucune observation dans notre extrait. Cela ne prouve pas son absence")]
    ph, c = essai_milieu.sol(db, "phh2o"), essai_milieu.stations(db)
    for titre, trait, v, dit in (("Acidité du sol", "PH_CULTURE", ph[1], f"pH d'environ {nombre(ph[1])}"), ("Chaleur en été", "TEMPERATURE_CULTURE", c["ETE"]["valeur"], f"{nombre(c['ETE']['valeur'])} °C en moyenne sur les trois mois les plus chauds")):
        m = next((m for m in pl.mesures[trait] if m["source_id"] == "ECOCROP" and " à " in m["raw_value"]), None)
        avis = {"optimal": "Cela lui convient", "supporté": "Elle le supporte, sans que ce soit l'idéal", "hors plage": "C'est en dehors de ce qu'elle supporte en culture"}[essai_milieu.accord(v, m["raw_value"], m["value_low"], m["value_high"])] if m else ""
        l.append((titre, dit + (f". {avis}, d'après EcoCrop" if avis else "")))
    l += [("Froid en hiver", f"{nombre(c['MIN_HIVER']['valeur'])} °C de minimum moyen le mois le plus froid"), ("Pluie", f"{c['PLUIE']['valeur']:,.0f} mm par an".replace(",", "\u202f")), ("Terre", f"{essai_milieu.sol(db, 'clay')[1]:.0f} % d'argile, {essai_milieu.sol(db, 'silt')[1]:.0f} % de limon, {essai_milieu.sol(db, 'sand')[1]:.0f} % de sable")]
    return liste(l, "liste deuxcol") + '<p class="note">Climat : mesures de Météo-France, moyennes 1991-2020. Pluie : station de la commune, à ' + f"{c['PLUIE']['altitude']:.0f} m" + '. Températures : station de Saignes, à ' + f"{c['ETE']['distance_km']:.0f} km et {c['ETE']['altitude']:.0f} m" + ' d’altitude, car celle de la commune ne les mesure pas ; plus haut, il fait plus froid. Sol : estimation de modèle pour toute la commune, pas une analyse de votre jardin.</p>'


STYLE = """.vide{opacity:.7;font-style:italic}.origine{margin-top:18px}.origine [lang=en]{white-space:pre-line;overflow-wrap:anywhere}:root{--air:#E6EDF0;--feuille:#24452B;--tige:#3F6B3A;--etamine:#E3A22B;--terre:#4B3527;--encre:#1D2A20;--blanc:#FBFCFA}
*{box-sizing:border-box}body{margin:0;background:var(--air);color:var(--encre);font:17px/1.55 "Avenir Next",Avenir,"Segoe UI",sans-serif}
h1,h2,h3{font-family:Optima,Candara,"Gill Sans",sans-serif;font-weight:600;line-height:1.12;margin:0;text-wrap:balance}p,ul,dl,dd,figure{margin:0}p+p{margin-top:10px}ul{padding:0;list-style:none}
.page{max-width:1080px;margin:0 auto;padding-left:28px;padding-right:28px}.tete{display:grid;grid-template-columns:1.05fr .95fr;min-height:560px;background:var(--feuille);color:var(--blanc)}.tete.seule{grid-template-columns:1fr;min-height:0}
.tete .mots{padding:56px 48px 48px max(28px,calc((100vw - 1080px)/2 + 28px));display:flex;flex-direction:column;justify-content:center;gap:18px}h1{font-size:clamp(2.5rem,5.4vw,4.5rem);letter-spacing:-.015em;overflow-wrap:anywhere}.latin{font-size:1.25rem;color:#C9DBC4}.tete p{max-width:46ch;margin:0}.aussi{color:#C9DBC4;font-size:.95rem}
.tete .ph{position:relative;min-height:340px}.tete img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.prudence{background:var(--etamine);color:#2b1c00;padding:14px 18px;border-radius:3px;max-width:48ch!important}.prudence a{color:inherit}
section.page{padding-top:64px}html{scroll-behavior:smooth}nav.page{padding-top:30px}.sommaire{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px 22px}.sommaire a{text-decoration:none;display:block;padding:5px 0}.sommaire a:hover{text-decoration:underline}.num{display:inline-block;min-width:1.5em;margin-right:.35em;color:var(--tige);font-weight:600;font-variant-numeric:tabular-nums}.sol .num{color:#E3A22B}h2{font-size:2rem;margin-bottom:14px;color:var(--feuille)}.chapo{max-width:62ch;margin-bottom:26px}h3{font-size:1.22rem;margin-bottom:8px}
.galerie{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:18px;padding-top:6px}.galerie+details{margin-top:24px}.galerie img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block}figcaption{font-size:.92rem;padding-top:8px;line-height:1.4}figcaption small{display:block;color:#4b5a4e;font-size:.78rem;overflow-wrap:anywhere}
.danger{background:#F6E3B8;border-left:8px solid var(--etamine);padding:26px 28px}.sous{margin-top:40px}.etroit{max-width:620px}.danger{margin-bottom:34px}.danger h3{font-size:1.5rem}.deuxcol{columns:2;column-gap:52px}table{border-collapse:collapse;width:100%;font-size:.92rem}th,td{text-align:left;vertical-align:top;padding:9px 14px 9px 0;border-top:1px solid #B9C8CB;overflow-wrap:anywhere}th{font-weight:600;min-width:150px}th small{display:block;font-weight:400;font-size:.8rem;opacity:.78}thead th{border-top:0}.defile{overflow-x:auto;margin-top:10px}.sol details{margin-top:18px;border-color:#8a6f5a}.sol th,.sol td{border-color:#6d5442}details a{overflow-wrap:anywhere}.danger h2{color:#4a3000}.danger .liste li{border-color:#DDBF7C}
.deux{display:grid;grid-template-columns:1.25fr 1fr;gap:52px}.cal{display:flex;height:190px;gap:6px}.cal li{flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;min-width:0;height:100%}.barre{width:100%;background:var(--blanc);border-bottom:3px solid var(--etamine)}.m{font-size:.78rem;padding-top:6px}
.note{font-size:.88rem;color:#4b5a4e;margin:8px 0;max-width:60ch}.sr{position:absolute;clip-path:inset(50%);width:1px;height:1px;overflow:hidden}
.coupe{margin-top:60px}.coupe .rang{display:grid;grid-template-columns:250px 1fr;gap:52px}.air .rang{align-items:end}.plante{display:block}.cote path{stroke:#1D2A20;stroke-width:1;fill:none}.cote text{font-size:13px;fill:#1D2A20}.clair path{stroke:#E8D3B5}.clair text{fill:#F5E9D8}
.besoins{display:grid;grid-template-columns:1fr 1fr;gap:26px 40px;padding-bottom:34px}dt{font-weight:600}.reg{display:block;height:9px;background:#C4D2D4;position:relative;margin-top:7px;border-radius:5px;overflow:hidden}.reg i{position:absolute;top:0;bottom:0;background:var(--tige);border-radius:5px}.besoin small{display:block;font-size:.82rem;color:#4b5a4e}.bornes{display:flex;justify-content:space-between;font-size:.8rem;color:#4b5a4e}
.sol{background:var(--terre);color:#F5E9D8;padding-bottom:44px}.sol h2{color:#fff}.sol .txt{padding-top:30px;min-width:0}.sol ul{columns:2;column-gap:40px}.sol li{break-inside:avoid;margin-bottom:12px}.sol li b,.liste b{display:block}
.liste li{padding:11px 0;border-top:1px solid #B9C8CB;break-inside:avoid}.preuves{display:grid;grid-template-columns:repeat(2,1fr);gap:44px 52px}.preuves .large{background:var(--blanc);padding:26px 28px;grid-column:1/-1}.large ul{columns:2;column-gap:48px}
p+.liste{margin-top:10px}main a{color:inherit}details{border-top:1px solid #B9C8CB;padding:14px 0}summary{cursor:pointer;font-weight:600}summary:focus-visible,a:focus-visible{outline:3px solid var(--etamine);outline-offset:3px}details p{margin-top:8px;max-width:75ch;white-space:pre-line}footer.page{padding-top:44px;padding-bottom:60px}
@media(max-width:760px){.tete,.deux,.preuves,.besoins{grid-template-columns:1fr}.tete .mots{padding:38px 20px}.tete .ph{order:-1}.page{padding-left:20px;padding-right:20px}.coupe .rang{grid-template-columns:1fr;gap:24px}.coupe .air .plante{order:2}.air .besoins{padding-bottom:0}.sol ul,.large ul,.deuxcol{columns:1}.m{font-size:.64rem}.cal{gap:3px}.galerie{grid-template-columns:1fr 1fr;gap:14px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}@media print{details::details-content{content-visibility:visible}.coupe,.danger{print-color-adjust:exact}}"""


def page(pl):
    fr, images = pl.fr, photos(pl)
    h = pl.milieu("HAUTEUR") or pl.milieu("PLA_HAUTEUR")
    accroche = fr.get("accroche") or (f"Environ {taille(h)} de haut." if h else "")
    tox = pl.textes("TOXICITE_HUMAINE")
    grave = any(v in GRAVES for v in tox) or pl.db.execute("SELECT 1 FROM danger_duke WHERE taxon_id=? AND terme LIKE 'Fatality%'", (pl.t,)).fetchone()
    risque = grave or tox or pl.anglais["dangers"] or pl.db.execute("SELECT 1 FROM danger_duke WHERE taxon_id=?", (pl.t,)).fetchone()
    aliment = pl.db.execute("SELECT 1 FROM aliment WHERE taxon_id=?", (pl.t,)).fetchone()  # vendue comme aliment : pomme de terre, manioc…
    mortelle = grave and not aliment
    ecartee = not mortelle and not aliment and poison_epdb(pl)
    risque = risque or ecartee
    prudence = fr.get("prudence") or ("Plante signalée comme très toxique ou mortelle. Ne la consommez pas." if mortelle else "Plante notée comme toxique ou déconseillée par une source. Ne la consommez pas." if ecartee else "Certaines parties sont signalées comme très toxiques. Lisez les précautions." if grave else "Des dangers sont signalés. Lisez les précautions avant de l'utiliser." if risque else "")
    air, sol = dessins(pl)
    tete = f'<div class="ph"><img src="{images[0][0]}" alt="{x(images[0][1] or pl.nom)}"></div>' if images else ""
    cultiver = "".join(f"<div><h3>{t}</h3>{liste(fr[k])}</div>" for k, t in (("culture", "Au jardin"), ("multiplication", "La multiplier")) if fr.get(k)) or pl.en_anglais("culture")
    jardin = pl.db.execute("SELECT conseil, group_concat(DISTINCT valeur) FROM jardinage WHERE taxon_id=? GROUP BY 1", (pl.t,)).fetchall()
    manger = "<p><b>Ne pas consommer.</b> Cette plante est signalée comme très toxique ou mortelle.</p>" if mortelle else "<p><b>Ne pas consommer.</b> L’Edible Plant Database la note comme toxique ou la met à l’écart.</p>" if ecartee else f"<p>{x(fr['manger'])}</p>" if fr.get("manger") else pl.en_anglais("parties mangées") or liste(faits(pl, (("Parties comestibles", "PARTIES_COMESTIBLES"), ("Usages alimentaires", "USAGES_ALIMENTAIRES"))))
    if manger and risque and not mortelle and not ecartee:
        manger = '<p><b>Lisez d’abord les <a href="#precautions">précautions</a>.</b></p>' + manger
    utiliser = liste(fr["usages"]) if fr.get("usages") else pl.en_anglais("autres usages", "usages médicinaux") or liste(faits(pl, (("Usages", "USAGES"), ("Usage médicinal", "MEDICINAL"))))
    vie = faits(pl, (("Forme biologique", "PLA_FORME_VIE LED_FORME_VIE FORME_VIE PORT"), ("Durée de vie", "LED_VIE CYCLE"), ("Hauteur à maturité", "PLA_HAUTEUR LED_HAUTEUR"), ("Sporulation" if pl.spores else "Floraison", "PLA_FLORAISON"), ("Première sporulation" if pl.spores else "Première floraison", "LED_AGE_FLEUR"), ("Croissance", "VITESSE"), ("Tiges", "LED_TIGE"),
                     ("Feuilles", "LED_FEUILLES FEUILLAGE"), ("Épines", "EPINES"), ("Système de reproduction", "PLA_REPRODUCTION POLLINISATION")))
    if fr.get("description"):
        vie.insert(0, ("Description botanique", fr["description"]))
    corps = {1: identite(pl) + pl.en_anglais("autres noms", "résumé", "notes", "autres informations"), 2: categorie_photos(pl, images), 3: (liste(vie, "liste deuxcol") if vie else "") + ("" if fr.get("description") else pl.en_anglais("description")),
             4: f'<div class="{"deux" if fr.get("culture") and fr.get("multiplication") else ""}">{cultiver}</div>' * bool(cultiver) + pl.en_anglais("production") + pli("Autres conseils de jardinage, en partie en anglais", liste(jardin) if jardin else "", True),
             6: graines(pl), 7: vivants(pl), 8: f'<p class="chapo">Les informations sont rangées par solidité. Seule la première partie vient d’expériences.</p><div class="preuves">{associations(pl)}</div>', 9: concurrence(pl),
             10: f'<div class="danger" id="precautions"><h3>Précautions</h3>{dangers(pl)}</div><div class="deux"><div><h3>À manger</h3>{manger or VIDE}</div><div><h3>Autres usages</h3>{utiliser or VIDE}</div></div>' + traditions(pl),
             11: composition(pl) + pl.en_anglais("nutrition"), 12: lieux(pl) + ("" if fr.get("habitat") else pl.en_anglais("où elle pousse")), 13: commune(pl)}
    origine = "".join(f"<h3>{phrase(k)}</h3>" + "".join(f'<p lang="en">{x(v)}</p>' for v in vs) for k, vs in pl.anglais.items() if vs)
    origine = pli("Textes d'origine complets de l'Edible Plant Database, en anglais", origine) if origine else ""
    references = f'<p class="note"><b>Documents consultés en plus :</b> ' + " ; ".join(f'<a href="{x(u)}">{x(n)}</a>' for n, u in fr["references"]) + ".</p>" if fr.get("references") else ""
    titre = lambda n: f'<h2><span class="num">{n}</span>{x(CATEGORIES[n - 1])}</h2>'
    section = lambda n: f'<section class="page" id="c{n}">{titre(n)}{(corps[n] + tableau(pl, n)) or VIDE}</section>'
    sommaire = "".join(f'<li><a href="#c{n}"><span class="num">{n}</span>{x(c)}</a></li>' for n, c in enumerate(CATEGORIES, 1))
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{x(pl.nom)}</title><style>{STYLE}</style></head><body>
<header class="tete{'' if images else ' seule'}"><div class="mots"><h1>{x(pl.nom)}</h1><p class="latin"><i>{x(pl.latin)}</i>, famille des {x(FAMILLES.get(pl.famille, pl.famille))}</p>{f'<p>{x(accroche)}</p>' if accroche else ''}{f'<p class="aussi">{x(fr["aussi"])}</p>' if fr.get("aussi") else ''}{f'<p class="prudence">{x(prudence)} <a href="#precautions">Voir les précautions</a></p>' if prudence else ''}</div>{tete}</header>
<main><nav class="page" aria-label="Les 13 catégories"><ol class="sommaire">{sommaire}</ol></nav>
{section(1)}{section(2)}{section(3)}{section(4)}
<div class="coupe"><div class="air"><div class="page rang">{air}<div><h3>Ses besoins en un coup d’œil</h3>{besoins(pl)}</div></div></div><div class="sol" id="c5"><div class="page rang">{sol}<div class="txt">{titre(5)}{sous_terre(pl)}{tableau(pl, 5)}</div></div></div></div>
{"".join(section(n) for n in range(6, 14))}</main>
<footer class="page">{origine}{references}<p class="note"><b>Données :</b> {x(', '.join(sources(pl)))}. Dessin schématique : seules les dimensions écrites comptent. Usage personnel et non commercial : plusieurs sources ne permettent pas la vente.</p></footer></body></html>"""


def sources(pl):
    r = {l["source_id"] for ls in pl.mesures.values() for l in ls}
    for table in ("relation_vivante", "visite_fleur", "compagnonnage", "usage_traditionnel", "calendrier_photo", "observation_locale", "statut_france", "plante_compose", "variete", "fiche_epdb"):
        r |= {l[0] for l in pl.db.execute(f"SELECT DISTINCT source_id FROM {table} WHERE taxon_id=?", (pl.t,))}
    r |= {l[0] for l in pl.db.execute("SELECT source_id FROM effet WHERE acteur_id=? UNION SELECT source_id FROM effet WHERE cible_id=?", (pl.t, pl.t))}
    return sorted({re.split(r" \(|, ", pl.db.execute("SELECT title FROM source WHERE id=?", (s,)).fetchone()[0])[0] for s in r})


def main(nom):
    p.BASE, conseil.NUISIBLES = e.COPIE, essai_effets.NUISIBLES_ESSAI
    db = p.ouvrir()
    pl = Plante(db, p.trouver(db, nom))
    SORTIE.mkdir(exist_ok=True)
    sortie = SORTIE / f"fiche-{pl.slug}.html"
    sortie.write_text(page(pl), encoding="utf-8")
    print(sortie, "" if pl.fr else "(textes pas encore traduits)")


if __name__ == "__main__":
    main(sys.argv[1]) if len(sys.argv) == 2 else sys.exit(__doc__)
