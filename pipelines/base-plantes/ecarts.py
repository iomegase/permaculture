"""Garde une copie JSON de chaque donnée écartée pendant la construction, avec la raison.

Un fichier par source dans database/plantes.ecartees/, une donnée par ligne, et un résumé dans _resume.json.
Les champs vides de la ligne d'origine sont omis. Les données brutes ne sont jamais modifiées.
"""
import json
from collections import Counter, defaultdict
from pathlib import Path

DOSSIER = Path(__file__).resolve().parents[2] / "database/plantes.ecartees"
HORS_PERIMETRE = [
    "Lignes sans rapport avec la base, non recopiées ici : animaux de TAXREF, organismes non végétaux de LOTUS, rangs au-dessus de l'espèce, "
    "synonymes de Kew, caractères ou colonnes que la base n'utilise pas (AusTraits, Permapeople...). Elles restent dans data/raw.",
    "GRooT : les mesures individuelles, déjà résumées par espèce. WCFP : les codes de recherche et la répartition, tirée de Kew, que la base a déjà.",
    "GloBI : les relations sans aucune plante, comme celles entre animaux.",
    "Valeurs absentes dans la source : il n'y a rien à garder.",
]

_fichiers, _comptes = {}, defaultdict(Counter)


def ligne_json(raison, donnee, **plus):
    utile = {k: v for k, v in donnee.items() if v not in (None, "", "NA")}
    return json.dumps({"raison": raison, **{k: v for k, v in plus.items() if v}, "donnee": utile}, ensure_ascii=False)


def ecarter(source, raison, donnee, **plus):
    f = _fichiers.get(source)
    if not f:
        DOSSIER.mkdir(exist_ok=True)
        f = _fichiers[source] = open(DOSSIER / f"{source}.json.part", "w", encoding="utf-8")
        f.write(f'{{"source": {json.dumps(source)}, "donnees": [\n')
    f.write((",\n" if _comptes[source] else "") + ligne_json(raison, donnee, **plus))
    _comptes[source][raison] += 1


def terminer():
    """Ferme les fichiers, remplace ceux de la construction précédente et écrit le résumé. Renvoie le nombre de données."""
    for source, f in _fichiers.items():
        raisons = dict(_comptes[source].most_common())
        f.write(f'\n], "nombre": {sum(raisons.values())}, "raisons": {json.dumps(raisons, ensure_ascii=False)}}}\n')
        f.close()
        Path(f.name).replace(DOSSIER / f"{source}.json")
    _fichiers.clear()
    # L'extraction de GloBI et la construction se lancent séparément : chacune met à jour sa part du résumé.
    chemin = DOSSIER / "_resume.json"
    resume = json.loads(chemin.read_text(encoding="utf-8"))["sources"] if chemin.exists() else {}
    resume |= {s: {"nombre": sum(c.values()), "raisons": dict(c.most_common())} for s, c in _comptes.items()}
    total = sum(r["nombre"] for r in resume.values())
    resume = dict(sorted(resume.items(), key=lambda x: -x[1]["nombre"]))
    chemin.write_text(json.dumps({"total": total, "sources": resume, "non_recopie": HORS_PERIMETRE},
                                 ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    _comptes.clear()
    return total
