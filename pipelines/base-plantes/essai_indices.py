#!/usr/bin/env python3
"""Les nouveaux caractères prévoient-ils mieux les effets déjà mesurés entre plantes ? Lecture seule, sur la copie.

  python3 essai_indices.py

RÈGLES FIXÉES AVANT DE VOIR LES RÉSULTATS
Cinq caractères : masse des graines, surface foliaire spécifique, hauteur du feuillage, propagation clonale, survie des graines dans le sol.
Deux questions :
  A. rendement des cultures associées (LER) : un écart plus grand entre les deux plantes va-t-il avec un LER différent ?
  B. concurrence mesurée : une plante dont la valeur dépasse celle de sa voisine la freine-t-elle davantage ? Comparaison à l'intérieur de chaque étude.
Hasard simulé en redistribuant les valeurs entre ESPÈCES, car une même espèce revient dans plusieurs couples.
Un caractère est retenu si, à la fois : p corrigé (Holm, sur tous les tests possibles) < 0,05 ; même signe en retirant n'importe quelle espèce ;
et, pour A, même signe et p < 0,05 une fois ôté ce que disent déjà les deux indices actuels.
Moins de 30 couples ou de 10 espèces, ou pour B moins de 3 études : trop peu de données pour conclure.
"""
import math
import random
import re
import sqlite3
import statistics
from collections import defaultdict

import conseil
import plantes as p
from essai_effets import COPIE
from valider import correlation, rangs

TIRAGES, MIN_COUPLES, MIN_ESPECES, MIN_ETUDES, MIN_PAR_ETUDE = 2000, 30, 10, 3, 5


def medianes(db, trait):
    """{taxon: médiane}. Elle est écrite en tête du texte ; les bornes ne donnent que l'étendue."""
    v = defaultdict(list)
    for t, brut in db.execute("SELECT taxon_id, raw_value FROM measurement WHERE trait_id=?", (trait,)):
        if m := re.match(r"[\d.]+(e[+-]?\d+)?", brut):
            if (x := float(m[0])) > 0:
                v[t].append(x)
    return {t: statistics.median(x) for t, x in v.items()}


def fusionner(*tables):
    """Médiane des sources, en logarithme."""
    v = defaultdict(list)
    for table in tables:
        for t, x in table.items():
            if x > 0:
                v[t].append(x)
    return {t: math.log(statistics.median(x)) for t, x in v.items()}


def caracteres(db):
    masse = conseil.valeurs(db, "MASSE_GRAINE")
    surfacique = conseil.valeurs(db, "MASSE_SURFACIQUE_FEUILLE")   # g/m2 ; surface spécifique en mm2/mg = 1000 / g/m2
    return {
        "Masse des graines": fusionner(masse, medianes(db, "LED_MASSE_GRAINE"), medianes(db, "SID_MASSE")),
        "Surface foliaire spécifique": fusionner(medianes(db, "LED_SURFACE_FEUILLE"), {t: 1000 / x for t, x in surfacique.items() if x > 0}),
        "Hauteur du feuillage": fusionner(medianes(db, "LED_HAUTEUR")),
        "Propagation clonale": conseil.valeurs(db, "PLA_INDICE_CLONAL"),
        "Survie des graines au sol": conseil.valeurs(db, "LED_STOCK"),
    }


def associations(db):
    """[(a, b, LER médian, indice hauteur, indice ravageurs)] ; les indices valent None s'ils sont inconnus."""
    essais = defaultdict(list)
    for a, b, v in db.execute("SELECT acteur_id, cible_id, valeur FROM effet WHERE type='culture_associee'"):
        essais[tuple(sorted((a, b)))].append(v)
    h = conseil.valeurs(db, "HAUTEUR")
    r = {t: conseil.ravageurs(db, t) for t in {x for c in essais for x in c}}
    lignes = []
    for (a, b), v in sorted(essais.items()):
        ih = min(max(h[a], h[b]) / min(h[a], h[b]), 5) if h.get(a) and h.get(b) else None
        ir = -len(r[a] & r[b]) / math.sqrt(len(r[a]) * len(r[b])) if min(len(r[a]), len(r[b])) >= conseil.MIN_RAVAGEURS else None
        lignes.append((a, b, statistics.median(v), ih, ir))
    return lignes


def concurrences(db):
    """{étude et mesure: [(acteur, cible, effet médian)]}. Plus l'effet est bas, plus l'acteur freine la cible."""
    g = defaultdict(lambda: defaultdict(list))
    for a, c, v, reference, mesure, source in db.execute("SELECT acteur_id, cible_id, valeur, reference, mesure, source_id FROM effet WHERE type='concurrence'"):
        g[(source, reference, mesure)][(a, c)].append(v)
    return {k: [(a, c, statistics.median(v)) for (a, c), v in sorted(x.items())] for k, x in sorted(g.items())}


def residus(y, *xs):
    """Rangs de y, une fois ôtée la part expliquée par les rangs de chaque x (moindres carrés successifs sur x orthogonalisés)."""
    def centrer(v):
        m = statistics.mean(v)
        return [i - m for i in v]
    base = []
    for x in xs:
        x = centrer(rangs(x))
        for b in base:
            k = sum(i * j for i, j in zip(x, b)) / sum(j * j for j in b)
            x = [i - k * j for i, j in zip(x, b)]
        if sum(i * i for i in x) > 1e-9:
            base.append(x)
    y = centrer(rangs(y))
    for b in base:
        k = sum(i * j for i, j in zip(y, b)) / sum(j * j for j in b)
        y = [i - k * j for i, j in zip(y, b)]
    return y


def pearson(x, y):
    mx, my = statistics.mean(x), statistics.mean(y)
    s = math.sqrt(sum((i - mx) ** 2 for i in x) * sum((j - my) ** 2 for j in y))
    return sum((i - mx) * (j - my) for i, j in zip(x, y)) / s if s else 0.0


def stat_a(lignes, v):
    return correlation([abs(v[l[0]] - v[l[1]]) for l in lignes], [l[2] for l in lignes])


def stat_a_partielle(lignes, v):
    """Corrélation restante après les deux indices actuels."""
    actuels = [[l[3] for l in lignes], [l[4] for l in lignes]]
    return pearson(residus([abs(v[l[0]] - v[l[1]]) for l in lignes], *actuels), residus([l[2] for l in lignes], *actuels))


def stat_b(groupes, v):
    """Moyenne des corrélations de chaque étude, pondérée par son nombre de couples."""
    haut = bas = 0
    for g in groupes:
        if len(g) >= MIN_PAR_ETUDE:
            n = len(g) - 1
            haut += n * correlation([v[a] - v[c] for a, c, _ in g], [y for *_, y in g])
            bas += n
    return haut / bas if bas else 0.0


def hasard(stat, donnees, v, especes):
    """p bilatéral, en redistribuant les valeurs entre espèces."""
    vu, especes = stat(donnees, v), sorted(especes)
    valeurs, plus = [v[e] for e in especes], 0
    for _ in range(TIRAGES):
        random.shuffle(valeurs)
        plus += abs(stat(donnees, dict(zip(especes, valeurs)))) >= abs(vu) - 1e-12
    return vu, (plus + 1) / (TIRAGES + 1)


def holm(p_, total):
    """p corrigés. « total » compte aussi les tests qui n'ont pas pu être faits."""
    corriges, maxi = {}, 0
    for i, (k, x) in enumerate(sorted(p_.items(), key=lambda c: c[1])):
        maxi = max(maxi, min(1, x * (total - i)))
        corriges[k] = maxi
    return corriges


def main():
    random.seed(1)
    p.BASE = COPIE
    db = p.ouvrir()
    traits, paires, etudes = caracteres(db), associations(db), concurrences(db)
    print(f"{len(paires)} associations mesurées ; {sum(len(g) for g in etudes.values())} couples en concurrence dans {len(etudes)} études et mesures\n")
    # Contrôle : la méthode retrouve-t-elle les indices actuels et un effet attendu, la hauteur en concurrence ?
    h = {t: math.log(x) for t, x in conseil.valeurs(db, "HAUTEUR").items() if x > 0}
    r, p_ = {}, {}
    for nom, v in (*traits.items(), ("(témoin) Hauteur actuelle", h)):
        a = [l for l in paires if l[0] in v and l[1] in v]
        ea = {e for l in a for e in l[:2]}
        g = {k: [x for x in x_ if x[0] in v and x[1] in v] for k, x_ in etudes.items()}
        g = {k: x for k, x in g.items() if len(x) >= MIN_PAR_ETUDE}
        eb = {e for x in g.values() for l in x for e in l[:2]}
        b = list(g.values())
        if len(a) >= MIN_COUPLES and len(ea) >= MIN_ESPECES:
            rho, hasard_ = hasard(stat_a, a, v, ea)
            sans = [stat_a([l for l in a if e not in l[:2]], v) for e in ea]
            c = [l for l in a if l[3] is not None and l[4] is not None]
            ec = {e for l in c for e in l[:2]}
            reste = hasard(stat_a_partielle, c, v, ec) if len(c) >= MIN_COUPLES and len(ec) >= MIN_ESPECES else None
            r[("A", nom)] = (len(a), len(ea), None, rho, hasard_, min(sans), max(sans), reste, len(c))
        else:
            r[("A", nom)] = (len(a), len(ea), None)
        nb = sum(map(len, b))
        refs = {k[:2] for k in g}
        if nb >= MIN_COUPLES and len(eb) >= MIN_ESPECES and len(refs) >= MIN_ETUDES:
            rho, hasard_ = hasard(stat_b, b, v, eb)
            sans = [stat_b([[l for l in x if e not in l[:2]] for x in b], v) for e in eb]
            r[("B", nom)] = (nb, len(eb), len(refs), rho, hasard_, min(sans), max(sans), None, 0)
        else:
            r[("B", nom)] = (nb, len(eb), len(refs))
    p_ = {k: x[4] for k, x in r.items() if len(x) > 3 and "témoin" not in k[1]}
    corriges = holm(p_, 2 * len(traits))
    for question, titre in (("A", "A. Rendement des cultures associées"), ("B", "B. Concurrence (négatif : la plante à la valeur la plus haute freine plus)")):
        print(titre)
        for (q, nom), x in r.items():
            if q != question:
                continue
            taille = f"{x[0]} couples, {x[1]} espèces" + (f", {x[2]} études" if x[2] is not None else "")
            if len(x) == 3:
                print(f"  {nom:<30} trop peu de données ({taille})")
                continue
            _, _, _, rho, brut, bas, haut, reste, nc = x
            stable = bas * haut > 0
            suite = f" ; après les deux indices actuels {reste[0]:+.2f} (p={reste[1]:.3f}, {nc} couples)" if reste else ""
            if "témoin" in nom:
                verdict = "témoin"
            else:
                ok = corriges[(q, nom)] < .05 and stable and (q == "B" or bool(reste) and reste[0] * rho > 0 and reste[1] < .05)
                verdict = "RETENU" if ok else "non retenu"
            c = f", corrigé {corriges[(q, nom)]:.3f}" if (q, nom) in corriges else ""
            print(f"  {nom:<30} {rho:+.2f} (p={brut:.3f}{c}) ; de {bas:+.2f} à {haut:+.2f} sans une espèce{suite} ; {taille} → {verdict}")
        print()


if __name__ == "__main__":
    main()
