#!/usr/bin/env python3
"""Réduit GloBI (2,5 Go) à deux petits fichiers : relations des plantes, et prédateurs ou parasites d'arthropodes.

Long (plusieurs minutes) et à ne lancer qu'une fois : plantes.py relit ensuite les fichiers réduits.
"""
import csv
import gzip
import sys
from collections import Counter, defaultdict
from pathlib import Path

import ecarts

RACINE = Path(__file__).resolve().parents[2]
ENTREE = RACINE / "data/raw/globi/interactions.csv.gz"
PLANTES = RACINE / "database/plantes.globi.csv.gz"
PREDATEURS = RACINE / "database/plantes.auxiliaires.csv.gz"

REGNE_VEGETAL = {"Plantae", "Archaeplastida", "Viridiplantae", "Chloroplastida"}
ARTHROPODES = {"Insecta", "Arachnida"}
# relation : (catégorie, l'organisme qui agit est-il la source ?)
RELATIONS = {
    "eats": ("consommation", True), "eatenBy": ("consommation", False),
    "preysOn": ("consommation", True), "preyedUponBy": ("consommation", False),
    "pathogenOf": ("maladie", True), "hasPathogen": ("maladie", False),
    "parasiteOf": ("parasite", True), "hasParasite": ("parasite", False),
    "endoparasiteOf": ("parasite", True), "hasEndoparasite": ("parasite", False),
    "ectoparasiteOf": ("parasite", True), "hasEctoparasite": ("parasite", False),
    "parasitoidOf": ("parasite", True), "hasParasitoid": ("parasite", False),
    "visitsFlowersOf": ("fleur", True), "flowersVisitedBy": ("fleur", False),
    "pollinates": ("pollinisation", True), "pollinatedBy": ("pollinisation", False),
    "hasHost": ("hote", True), "hostOf": ("hote", False),
    "epiphyteOf": ("epiphyte", True), "hasEpiphyte": ("epiphyte", False),
    "symbiontOf": ("symbiose", True), "mutualistOf": ("symbiose", True), "commensalistOf": ("symbiose", True),
    "laysEggsOn": ("ponte", True), "hasEggsLayedOnBy": ("ponte", False),
    "hasDispersalVector": ("dispersion", False), "dispersalVectorOf": ("dispersion", True),
    # Catégories affichées, mais jamais utilisées pour classer les associations.
    "visits": ("visite", True),  # une visite n'est pas une pollinisation
    "hasVector": ("vecteur", False),  # graines ou pollen : GloBI ne précise pas
    "hasArbuscularMycorrhizalHost": ("mycorhize", True), "arbuscularMycorrhizalHostOf": ("mycorhize", False),
    "hasEctomycorrhizalHost": ("mycorhize", True), "ectomycorrhizalHostOf": ("mycorhize", False),
    "allelopathOf": ("allelopathie", True), "kills": ("tue", True),
    "rootparasiteOf": ("parasite", True), "laysEggsIn": ("ponte", True),
}
# Parasitoïdes : ils n'attaquent que des arthropodes. GloBI ignore souvent leur classification.
PARASITOIDES = {"endoparasitoidOf", "ectoParasitoid"}
# Ces types ne disent pas qui agit sur qui, ni comment.
VAGUES = {"interactsWith", "adjacentTo", "coOccursWith", "ecologicallyRelatedTo", "trophicallyInteractsWith"}
ANIMAUX = {"Animalia", "Metazoa"}
CHAMPS = ["SpeciesName", "KingdomName", "ClassName", "OrderName", "FamilyName", "Name", "Rank"]


def acteur_plausible(categorie, regne):
    """Un vecteur doit être un animal identifié (GloBI note aussi « wind »), un visiteur ne peut être ni plante ni champignon."""
    if categorie == "vecteur":
        return regne in ANIMAUX
    return categorie != "visite" or not regne or regne in ANIMAUX


def lecteur_de(f):
    """GloBI se publie en CSV et en TSV. Le TSV n'a pas de guillemets d'échappement : un « " » y est un caractère comme un autre."""
    return csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE) if ".tsv" in ENTREE.name else csv.reader(f)


def main(source_ecarts="GLOBI-extraction"):
    ecartees = Counter()  # (raison, source, relation, cible) : lignes où figure une plante
    plantes, auxiliaires, ignorees, taxons = defaultdict(Counter), defaultdict(Counter), Counter(), {}
    csv.field_size_limit(10**9)
    with gzip.open(ENTREE, "rt", encoding="utf-8", errors="replace", newline="") as f:
        lecteur = lecteur_de(f)
        tete = next(lecteur)
        col = {c: i for i, c in enumerate(tete)}
        src = [col["sourceTaxon" + c] for c in CHAMPS]
        cib = [col["targetTaxon" + c] for c in CHAMPS]
        relation, argument, largeur = col["interactionTypeName"], col["argumentTypeId"], len(tete)
        etude = col["sourceCitation"]
        for n, l in enumerate(lecteur, 1):
            if n % 2_000_000 == 0:
                print(f"{n:,} lignes, {len(plantes):,} relations de plantes", flush=True)
            if len(l) != largeur:
                ignorees["ligne malformée"] += 1
                ecarts.ecarter(source_ecarts, "ligne malformée", {"champs": l})
                continue
            r = RELATIONS.get(l[relation])
            refutee = "refute" in l[argument]
            if l[relation] in PARASITOIDES and not refutee:
                nom_a, nom_h = l[src[0]] or l[src[5]], l[cib[0]] or l[cib[5]]
                if l[src[1]] in ANIMAUX | {""} and (l[cib[2]] in ARTHROPODES or not l[cib[1]]) and " " in nom_a and " " in nom_h:
                    auxiliaires[(nom_h, "parasite", nom_a)][l[etude]] += 1
                    taxons.setdefault(nom_a, tuple(l[i] for i in src[1:5]))
                    continue
            if (refutee or not r) and (l[src[1]] in REGNE_VEGETAL or l[cib[1]] in REGNE_VEGETAL):
                ecartees[("relation réfutée par l'étude" if refutee else "relation vague : ne dit pas qui agit ni comment" if l[relation] in VAGUES
                           else "relation précise, mais que la base n'utilise pas",
                          l[src[0]] or l[src[5]], l[relation], l[cib[0]] or l[cib[5]])] += 1
            if not r:
                ignorees[l[relation]] += 1
                continue
            if refutee:
                ignorees["relation réfutée"] += 1
                continue
            categorie, source_agit = r
            acteur, hote = (src, cib) if source_agit else (cib, src)
            # Nom d'espèce si connu ; sinon le nom donné (genre, famille...).
            nom_a, nom_h = l[acteur[0]] or l[acteur[5]], l[hote[0]] or l[hote[5]]
            if not nom_a or not nom_h or nom_a == nom_h:
                continue
            if l[hote[1]] in REGNE_VEGETAL and not acteur_plausible(categorie, l[acteur[1]]):
                ecartees[("vecteur ou visiteur qui n'est pas un animal identifié", l[src[0]] or l[src[5]], l[relation], l[cib[0]] or l[cib[5]])] += 1
            elif l[hote[1]] in REGNE_VEGETAL:
                cle = (nom_h, categorie, nom_a)
                plantes[cle][l[etude]] += 1
                taxons[nom_a] = tuple(l[i] for i in acteur[1:5])
            elif l[hote[2]] in ARTHROPODES and l[hote[0]] and l[acteur[0]] and categorie in ("consommation", "parasite") \
                    and l[acteur[1]] in ("Animalia", "Metazoa"):
                auxiliaires[(nom_h, categorie, nom_a)][l[etude]] += 1
                taxons[nom_a] = tuple(l[i] for i in acteur[1:5])
            elif l[acteur[1]] in REGNE_VEGETAL:
                ecartees[("la plante agit sur un organisme qui n'est pas une plante connue", l[src[0]] or l[src[5]], l[relation], l[cib[0]] or l[cib[5]])] += 1
    for chemin, donnees in ((PLANTES, plantes), (PREDATEURS, auxiliaires)):
        temporaire = chemin.with_name(chemin.name + ".tmp")
        with gzip.open(temporaire, "wt", encoding="utf-8", newline="") as f:
            e = csv.writer(f)
            e.writerow(["hote", "categorie", "acteur", "regne", "classe", "ordre", "famille", "observations", "etudes"])
            for (hote, categorie, acteur), etudes in donnees.items():
                e.writerow([hote, categorie, acteur, *taxons[acteur], sum(etudes.values()), len(etudes)])
        temporaire.replace(chemin)
        print(f"{chemin.name} : {len(donnees):,} relations", flush=True)
    for (raison, source, type_, cible), k in ecartees.items():
        ecarts.ecarter(source_ecarts, raison, {"source": source, "relation": type_, "cible": cible, "lignes": k})
    ecarts.terminer()
    print("Lignes lues :", n, "· ignorées :", ignorees.most_common(40))


if __name__ == "__main__":
    sys.exit(main())
