#!/usr/bin/env python3
"""Mesure ce que valent les indices de conseil.py face aux rendements réels de cultures associées (LER).

Corrélation de rang ; p par permutation. Les couples partagent des espèces : ils ne sont pas indépendants, et p est optimiste.
Limite de fond : un LER élevé dit que le terrain est mieux utilisé, pas que les deux plantes s'entraident.
"""
import math
import random
import statistics
from collections import defaultdict

import conseil
import plantes as p


def rangs(x):
    ordre, r, i = sorted(range(len(x)), key=x.__getitem__), [0.0] * len(x), 0
    while i < len(ordre):
        j = i
        while j + 1 < len(ordre) and x[ordre[j + 1]] == x[ordre[i]]:
            j += 1
        for k in range(i, j + 1):
            r[ordre[k]] = (i + j) / 2
        i = j + 1
    return r


def correlation(x, y):
    a, b = rangs(x), rangs(y)
    ma, mb = statistics.mean(a), statistics.mean(b)
    s = math.sqrt(sum((i - ma) ** 2 for i in a) * sum((j - mb) ** 2 for j in b))
    return sum((i - ma) * (j - mb) for i, j in zip(a, b)) / s if s else 0.0


def main():
    random.seed(1)
    db = p.ouvrir()
    essais = defaultdict(list)
    for a, b, v in db.execute("SELECT acteur_id, cible_id, valeur FROM effet WHERE type='culture_associee'"):
        essais[tuple(sorted((a, b)))].append(v)
    h = conseil.valeurs(db, "HAUTEUR")
    r = {t: conseil.ravageurs(db, t) for t in {x for c in essais for x in c}}
    lignes = []
    for (a, b), v in essais.items():
        if h.get(a) and h.get(b) and min(len(r[a]), len(r[b])) >= conseil.MIN_RAVAGEURS:
            lignes.append((a, b, min(max(h[a], h[b]) / min(h[a], h[b]), 5), -len(r[a] & r[b]) / math.sqrt(len(r[a]) * len(r[b])), statistics.median(v)))
    y = [l[4] for l in lignes]
    combine = [i + j for i, j in zip(rangs([l[2] for l in lignes]), rangs([l[3] for l in lignes]))]
    print(f"{len(essais)} associations mesurées, {len(lignes)} comparables")
    for nom, x in (("Hauteurs différentes", [l[2] for l in lignes]), ("Peu de ravageurs communs", [l[3] for l in lignes]), ("Les deux ensemble", combine)):
        rho, melange, plus = correlation(x, y), list(y), 0
        for _ in range(2000):
            random.shuffle(melange)
            plus += abs(correlation(x, melange)) >= abs(rho)
        sans = [correlation(*zip(*[(i, l[4]) for i, l in zip(x, lignes) if e not in l[:2]])) for e in {e for l in lignes for e in l[:2]}]
        print(f"  {nom:<26} corrélation {rho:+.2f} (p={(plus + 1) / 2001:.3f}) ; de {min(sans):+.2f} à {max(sans):+.2f} en retirant une espèce")
    ordre = sorted(zip(combine, y))
    tiers = len(ordre) // 3
    print(f"  LER médian : {statistics.median(v for _, v in ordre[-tiers:]):.2f} pour le meilleur tiers, {statistics.median(v for _, v in ordre[:tiers]):.2f} pour le moins bon")


if __name__ == "__main__":
    main()
