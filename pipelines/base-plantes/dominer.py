#!/usr/bin/env python3
"""Quelles plantes peuvent dominer une plante donnée ? D'après la copie d'essai. Lecture seule.

  python3 dominer.py "fougère aigle"      écrit database/apercu/dominer-pteridium-aquilinum.html

Trois niveaux de preuve, jamais mélangés :
  1. essais de la base où une plante en a freiné une autre ;
  2. études publiées, lues et résumées à la main dans dominations.json ;
  3. pistes calculées : établie en France, non envahissante, plus haute, même milieu, déjà connue pour couvrir le sol.
Les pistes ne sont PAS validées : sur les essais de la base, ni le rapport de hauteur ni l'écart de lumière ne prédisent
l'effet mesuré (corrélations de rang entre -0,2 et 0,2). Elles servent à chercher, pas à décider.
"""
import json
import re
import sys
from collections import defaultdict

import conseil
import essai_pladias as e
import plantes as p
from fiche_html import SORTIE, STYLE, TEXTES, liste, nombre, phrase, pli, taille, x

ETUDES = p.ICI / "dominations.json"
MILIEU = {a: ecart for a, (_, ecart) in conseil.AXES.items() if a != "EIVE-LIGHT"}
COUVRE = 25        # % de relevés où la plante domine, pour dire qu'elle sait couvrir le sol
ENSEMBLE = 10      # % de relevés où la cible pousse aussi
PLUS_HAUTE = 1.5   # fois la hauteur de la cible, pour faire de l'ombre
TRACE = 10         # cm par an : s'étend assez pour disputer le sol
LIMITE = 10


def freins(db, t):
    """Essais où une autre plante freine t, regroupés par plante : (au champ ou en serre, en laboratoire)."""
    tous = [q for q in conseil.preuves(db, t) if q["direction"] == "reçu"]
    contraires = {q["autre"] for q in tous if q["verdict"] == 1 and q["conditions"] in ("champ", "serre")}
    r = defaultdict(list), defaultdict(list)
    for q in tous:
        if q["verdict"] == -1:
            r[q["conditions"] not in ("champ", "serre")][q["autre"]].append(q)
    return [sorted(((a, qs, a in contraires) for a, qs in g.items()), key=lambda y: (-sum(q["etudes"] for q in y[1]), -sum(q["n"] for q in y[1]))) for g in r]


def pistes(db, t):
    """({« arbres » : [...], « arbustes » : [...], « herbes » : [...]}, raison si rien n'est calculable)."""
    hauteurs = conseil.valeurs(db, "LED_HAUTEUR") | conseil.valeurs(db, "PLA_HAUTEUR") | conseil.valeurs(db, "HAUTEUR")
    trace = conseil.valeurs(db, "PLA_EXTENSION") | conseil.valeurs(db, "EXTENSION_CLONALE")
    axes = {a: conseil.valeurs(db, a) for a in conseil.AXES}
    lumiere = axes["EIVE-LIGHT"]
    if not hauteurs.get(t):
        return {}, "Sa hauteur est inconnue : impossible de calculer des pistes."
    if t not in lumiere:
        return {}, "Son besoin en lumière est inconnu : impossible de calculer des pistes."
    genre = dict(db.execute("SELECT taxon_id, genus FROM taxon_info"))
    france = {l[0] for l in db.execute("SELECT taxon_id FROM statut_france WHERE territoire='France métropolitaine' AND statut IN ('P','E','S','I')")}
    france -= {l[0] for l in db.execute("SELECT taxon_id FROM statut_france WHERE territoire='France métropolitaine' AND statut='J'")}
    france -= {l[0] for l in db.execute(f"SELECT taxon_id FROM taxon_info WHERE name IN ({','.join('?' * len(conseil.CONQUERANTES))})", conseil.CONQUERANTES)}
    domine = defaultdict(list)
    for a, code, nom, d in db.execute("SELECT taxon_id, habitat_code, name, dominance FROM habitat_espece JOIN habitat ON code=habitat_code WHERE dominance>=?", (COUVRE,)):
        domine[a].append((code, nom, d))
    tcheque = {l[0] for l in db.execute("SELECT taxon_id FROM measurement WHERE trait_id='PLA_DOMINE'")}
    avec = dict(db.execute("SELECT habitat_code, max(frequence) FROM habitat_espece WHERE taxon_id=? AND frequence IS NOT NULL GROUP BY 1", (t,)))
    ligneuses = {l[0] for l in db.execute("SELECT taxon_id FROM measurement WHERE trait_id='LED_LIGNEUX' AND raw_value LIKE '%ligneuse%' "
                                          "OR trait_id='FORME_VIE' AND (raw_value LIKE '%tree%' OR raw_value LIKE '%shrub%')")}
    r = {"arbres": [], "arbustes": [], "herbes": []}
    for a in france & hauteurs.keys() & lumiere.keys():
        if a == t or genre[a] == genre[t] or (a not in domine and a not in tcheque) or conseil.envahissante(db, a):
            continue
        ensemble = sorted(((avec[c], n, d) for c, n, d in domine[a] if avec.get(c, 0) >= ENSEMBLE), reverse=True)
        ecarts = [abs(axes[k][a] - axes[k][t]) <= m for k, m in MILIEU.items() if a in axes[k] and t in axes[k]]
        if not ensemble and (len(ecarts) < 3 or not all(ecarts)):
            continue
        rapport, ombre = hauteurs[a] / hauteurs[t], lumiere[t] - lumiere[a]
        bois = a in ligneuses
        if rapport >= PLUS_HAUTE and ombre >= .5 and bois:
            sorte = "arbres" if hauteurs[a] >= 8 else "arbustes"
        elif not bois and rapport >= 1.2 and trace.get(a, 0) >= TRACE:
            sorte = "herbes"
        else:
            continue
        r[sorte].append({"plante": a, "hauteur": hauteurs[a], "lumiere": lumiere[a], "trace": trace.get(a), "ensemble": ensemble[:1]})
    for s, ls in r.items():
        # la plus tolérante à l'ombre d'abord : ces plantes font en général l'ombre la plus dense. Herbes : la plus traçante d'abord
        ls.sort(key=lambda y: -y["trace"] if s == "herbes" else y["lumiere"])
    return r, None


def dominer(db, t):
    """Tout ce qu'on sait sur ce qui peut dominer la plante t."""
    nom, = db.execute("SELECT name FROM taxon_info WHERE taxon_id=?", (t,)).fetchone()
    champ, labo = freins(db, t)
    calcul, pourquoi = pistes(db, t)
    return {"nom": nom, "champ": champ, "labo": labo, "pistes": calcul, "pourquoi": pourquoi, "lu": json.loads(ETUDES.read_text(encoding="utf-8")).get(nom, {})}


def conclusion(r):
    """La réponse en une phrase, sans jamais promettre une éradication."""
    if r["champ"]:
        n = len(r["champ"])
        return f"{n} plante{'s l’ont' if n > 1 else ' l’a'} freinée dans des essais au champ ou en serre. Aucun essai ne montre qu’une plante l’éradique."
    if r["lu"].get("etudes"):
        return "La base n’a aucun essai au champ ou en serre, mais une étude publiée désigne une plante capable de la dominer."
    if any(r["pistes"].values()):
        return "Aucune preuve au jardin dans nos sources. Il n’y a que des pistes calculées, à vérifier."
    return "Nous ne savons pas quelle plante pourrait la dominer."


def page(db, t):
    r = dominer(db, t)
    ids = {t} | {a for g in (r["champ"], r["labo"]) for a, _, _ in g} | {l["plante"] for ls in r["pistes"].values() for l in ls}
    noms = conseil.noms_fr(db, ids)
    savants = {a: db.execute("SELECT name FROM taxon_info WHERE taxon_id=?", (a,)).fetchone()[0] for a in ids}
    dit = lambda a: f"{phrase(noms[a])} (*{savants[a]}*)" if a in noms else f"*{savants[a]}*"
    fiche = TEXTES / f"{re.sub(r'[^a-z]+', '-', r['nom'].lower()).strip('-')}.json"  # le nom relu de la fiche, s'il existe
    titre = json.loads(fiche.read_text(encoding="utf-8")).get("nom") if fiche.exists() else None
    titre = titre or phrase(noms.get(t, r["nom"]))

    def essais(g):
        lignes = []
        for a, qs, contraire in g:
            alerte = conseil.envahissante(db, a)
            lignes.append((dit(a), " ; ".join(re.sub(r"(\d)\.(\d)", r"\1,\2", conseil.dire(q)) for q in qs) + (". D’autres essais trouvent l’effet inverse" if contraire else "") + (f". Attention : {alerte}" if alerte else "")))
        return lignes

    champ, labo = essais(r["champ"]), essais(r["labo"])
    c1 = liste(champ[:LIMITE]) + pli(f"Les {len(champ) - LIMITE} autres", liste(champ[LIMITE:]) if len(champ) > LIMITE else "") if champ else "<p>Aucun essai dans la base.</p>"
    c1 += '<p class="note">Souvent une seule étude, parfois avec des plantes en pots. Le pourcentage compare la croissance avec et sans la concurrente.</p>' if champ else ""
    c1 += pli(f"En laboratoire seulement ({len(labo)})", "<p>Souvent un extrait de plante versé sur des graines. Cela ne prouve pas un effet au jardin.</p>" + liste(labo) if labo else "")
    c2 = "".join(liste([(f"*{l['plante']}*", l["constat"] + " " + l["limite"])]) + f'<p class="note"><a href="{x(l["url"])}">{x(l["source"])}</a></p>' for l in r["lu"].get("etudes", [])) or "<p>Nous n’avons pas encore cherché d’étude pour cette plante.</p>"

    def piste(l):
        d = f"{taille(l['hauteur'])} de haut ; lumière {nombre(l['lumiere'])} sur 10"
        if l["trace"]:
            d += f" ; s’étend de {nombre(round(l['trace']))} cm par an"
        if l["ensemble"]:
            f, habitat, dom = l["ensemble"][0]
            d += f". Domine {dom:.0f} % des relevés de « {habitat} », où la plante visée reste présente dans {f:.0f} %"
        return dit(l["plante"]), d

    c3 = f"<p>{x(r['pourquoi'])}</p>" if r["pourquoi"] else ""
    for s, t_ in (("arbres", "Des arbres, par l’ombre"), ("arbustes", "Des arbustes, par l’ombre"), ("herbes", "Des herbacées hautes et traçantes")):
        ls = [piste(l) for l in r["pistes"].get(s, [])]
        if ls:
            c3 += f'<div class="sous"><h3>{t_}</h3>' + ("<p>Elles peuvent devenir envahissantes à leur tour.</p>" if s == "herbes" else "") + liste(ls[:LIMITE], "liste deuxcol") + pli(f"Les {len(ls) - LIMITE} autres", liste(ls[LIMITE:]) if len(ls) > LIMITE else "") + "</div>"
    c3 = c3 or "<p>Aucune plante ne remplit toutes les conditions.</p>"
    agir = x(r["lu"]["agir"]) + f' <a href="{x(r["lu"]["url"])}">{x(r["lu"]["source"])}</a>' if r["lu"].get("agir") else "Affaiblissez d’abord la plante en la coupant ou en couvrant le sol. Installez ensuite la concurrente, et aidez-la jusqu’à ce qu’elle prenne le dessus."
    agir = f'<p class="chapo">{agir}</p>'
    if b := r["lu"].get("bacher"):
        agir += f'<h3>Bâcher</h3><p class="chapo">{x(b["texte"])}</p>' + (f'<p class="note">Sources : {" ; ".join(f"""<a href="{x(u)}">{x(n)}</a>""" for n, u in b["sources"])}.</p>' if b["sources"] else "")
    section = lambda n, h, c: f'<section class="page"><h2><span class="num">{n}</span>{h}</h2>{c}</section>'
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Dominer : {x(titre)}</title><style>{STYLE}</style></head><body>
<header class="tete seule"><div class="mots"><h1>Qu’est-ce qui peut dominer : {x(titre)} ?</h1><p class="latin"><i>{x(r['nom'])}</i></p><p>{conclusion(r)}</p><p class="prudence">Freiner ne veut pas dire éradiquer. Ne plantez jamais une espèce envahissante pour en combattre une autre.</p></div></header><main>
{section(1, "Mesuré dans des essais", c1)}{section(2, "Observé dans des études publiées", c2)}
{section(3, "Pistes calculées, non prouvées", '<p class="chapo">Plantes établies en France, plus hautes qu’elle, qui vivent dans le même milieu et savent couvrir le sol. Arbres et arbustes : les plus tolérants à l’ombre d’abord, car leur feuillage est en général plus dense. Comparé aux essais de la base, ce calcul ne prédit presque rien : il donne des idées, pas des preuves.</p>' + c3)}
{section(4, "Comment s’y prendre", agir)}</main>
<footer class="page"><p class="note">Lumière : indice EIVE, de 0 (ombre profonde) à 10 (plein soleil). Les noms de milieux sont ceux de la base, en anglais.</p></footer></body></html>"""


def main(nom):
    p.BASE = e.COPIE
    db = p.ouvrir()
    t = p.trouver(db, nom)
    latin_ = db.execute("SELECT name FROM taxon_info WHERE taxon_id=?", (t,)).fetchone()[0]
    SORTIE.mkdir(exist_ok=True)
    sortie = SORTIE / f"dominer-{re.sub(r'[^a-z]+', '-', latin_.lower()).strip('-')}.html"
    sortie.write_text(page(db, t), encoding="utf-8")
    print(sortie)


if __name__ == "__main__":
    main(sys.argv[1]) if len(sys.argv) == 2 else sys.exit(__doc__)
