#!/usr/bin/env python3
"""Prépare le site web dans apps/site/.build/ sans jamais modifier les tomes.

Usage : python3 apps/site/build.py && mkdocs build --strict -f apps/site/.build/mkdocs.yml
"""
import html
import json
import re
import shutil
import unicodedata
from pathlib import Path

SITE = Path(__file__).resolve().parent
ROOT = SITE.parents[1]
TOMES = ROOT / "encyclopedia/tomes"
OUT = SITE / ".build"
DOCS = OUT / "docs"

TITRES = {
    1: "Fondements scientifiques de la permaculture",
    2: "Science, biologie et fertilité des sols",
    3: "Physiologie végétale et interactions entre les plantes",
    4: "Design permaculturel, hydrologie et gestion de l’eau",
    5: "Agroforesterie et jardins-forêts",
    6: "Conception scientifique des guildes végétales",
    7: "Maraîchage sur sol vivant, fertilité et amendements",
    8: "Protection naturelle des cultures et biodiversité",
    9: "Semences, multiplication végétale et intégration des animaux",
    10: "Autonomie alimentaire, énergétique et économie",
    11: "Bases de données, modélisation informatique et algorithmes",
    12: "Catalogue botanique, fiches techniques et annexes",
    13: "La Ferme des Amandèches",
}
QUALITE = [("scientific-audit", "Audit scientifique"), ("limitations", "Limites"),
           ("missing-data", "Données manquantes")]
# Figures des PDF que les manuscrits n'appellent pas : page et titre ou paragraphe devant
# lequel les insérer (« avant » nul : en fin de page). Emplacements relevés dans les PDF.
FIGURES = json.loads((SITE / "figures.json").read_text(encoding="utf-8"))
# Dessins des tomes 11 et 13 présents seulement dans les PDF, extraits en SVG.
FIGURES_PDF = SITE / "assets/figures-pdf"
LISTE = re.compile(r"\s*([-*+]|\d+\.)\s")


SEPARATEUR = re.compile(r"\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$")


def recoller_tableaux(lignes):
    """Retire les lignes vides entre les rangées d'un tableau et ajoute le séparateur manquant."""
    sortie, i = [], 0
    while i < len(lignes):
        if not lignes[i].startswith("|"):
            sortie.append(lignes[i])
            i += 1
            continue
        bloc = [lignes[i]]
        i += 1
        while i < len(lignes):
            j = i
            while j < len(lignes) and not lignes[j].strip():
                j += 1
            if j == len(lignes) or not lignes[j].startswith("|"):
                break
            if j > i and len(bloc) > 1:
                # Après une ligne vide, une rangée suivie d'un séparateur ouvre un autre tableau.
                suite = next((x for x in lignes[j + 1:] if x.strip()), "")
                if SEPARATEUR.match(suite) or lignes[j].count("|") != bloc[0].count("|"):
                    break
            bloc.append(lignes[j])
            i = j + 1
        if len(bloc) > 1 and not SEPARATEUR.match(bloc[1]):
            bloc.insert(1, "|" + "---|" * (bloc[0].strip().strip("|").count("|") + 1))
        if sortie and sortie[-1].strip():
            sortie.append("")
        sortie += [*bloc, ""]
    return sortie


def normaliser(texte):
    """Ajoute ou retire les lignes vides dont dépend le rendu des listes et tableaux."""
    sortie = []
    for ligne in recoller_tableaux(texte.lstrip("\ufeff").splitlines()):
        avant = sortie[-1] if sortie else ""
        if LISTE.match(ligne) and avant.strip() and not LISTE.match(avant) and not avant.startswith(" "):
            sortie.append("")
        sortie.append(ligne)
    texte = "\n".join(sortie)
    return re.sub(r"(?<![<(\"\[])(https?://[^\s<>|)\]]*[^\s<>|)\].,;:])", r"<\1>", texte)


def remonter_titres(texte):
    """Fait du premier titre un H1 et décale les autres d'autant."""
    premier = re.search(r"^(#+) ", texte, re.M)
    decalage = len(premier[1]) - 1 if premier else 0
    return re.sub(r"^#{%d}(?=#)" % decalage, "", texte, flags=re.M) if decalage else texte


def titre_de(texte, defaut):
    m = re.search(r"^# (.+)$", texte, re.M)
    return m[1].strip() if m else defaut


def nom_web(nom):
    """Nom de fichier sans accent, sûr dans une adresse."""
    return unicodedata.normalize("NFKD", nom).encode("ascii", "ignore").decode()


def inserer_figures(dossier, nom, texte):
    """Place dans la page les figures absentes du manuscrit, comme dans le PDF."""
    for f in FIGURES:
        if (f"tome-{f['tome']:02}", f["page"]) != (dossier, nom):
            continue
        bloc = f"![{f['legende']}](../05-illustrations/svg/{f['svg']})\n\n"
        if f["avant"] is None:
            texte = texte.rstrip() + "\n\n" + bloc
            continue
        reperes = list(re.finditer("^" + re.escape(f["avant"]), texte, re.M))
        if len(reperes) != 1:
            raise SystemExit(f"{dossier}/{nom} : repère introuvable ou ambigu pour {f['svg']}")
        i = reperes[0].start()
        texte = texte[:i].rstrip() + "\n\n" + bloc + texte[i:]
    return texte


def legender(m):
    """Affiche sous l'image sa légende, que Markdown garde sinon invisible."""
    return f"![{m[1]}](figures/{nom_web(m[2])})\n\n*{m[1]}*\n"


def ecrire(dossier, nom, texte, defaut=""):
    """Écrit une page et renvoie son entrée de menu."""
    texte = remonter_titres(normaliser(inserer_figures(dossier, nom, texte)))
    texte = re.sub(r"^!\[(.*)\]\((?:\.\./)+05-illustrations/svg/([^)]+)\)$", legender, texte, flags=re.M)
    titre = titre_de(texte, defaut).replace(" | ", " — ")
    texte = re.sub(r"^# .+$", lambda _: "# " + titre, texte, count=1, flags=re.M)
    if not re.search(r"^# ", texte, re.M):
        texte = f"# {titre}\n\n{texte}"
    (DOCS / dossier / f"{nom}.md").write_text(texte.rstrip() + "\n", encoding="utf-8")
    return {titre: f"{dossier}/{nom}.md"}


def references(fichier):
    donnees = json.loads(fichier.read_text(encoding="utf-8-sig"))
    if isinstance(donnees, dict):
        donnees = next(v for v in donnees.values() if isinstance(v, list))
    lignes = ["# Références", ""]
    for s in donnees:
        annee = f" ({s['annee']})" if s.get("annee") else ""
        auteurs = f"{s['auteurs']}{annee}. " if s.get("auteurs") else ""
        lignes.append(f"- **{s['id']}** — {auteurs}{s['titre']}. {s.get('url') or ''}")
    return "\n".join(lignes)


def figures(svgs, dossier, textes):
    """Page de toutes les figures, avec les légendes connues dans les chapitres."""
    legendes = {f["svg"]: f["legende"] for f in FIGURES if f"tome-{f['tome']:02}" == dossier}
    for t in textes:
        for alt, nom in re.findall(r"!\[([^\]]*)\]\([^)]*/([^/)]+\.svg)\)", t):
            legendes[nom] = alt
    (DOCS / dossier / "figures").mkdir()
    lignes = ["# Figures", ""]
    for i, svg in enumerate(svgs, 1):
        nom = nom_web(svg.name)
        shutil.copy(svg, DOCS / dossier / "figures" / nom)
        legende = legendes.get(unicodedata.normalize("NFC", svg.name), f"Figure {i}")
        lignes += [f"![{legende}](figures/{nom})", "", f"*{legende}*", ""]
    return "\n".join(lignes)


def tome_en_fichiers(n, src, dossier):
    """Tomes 1 à 9 : un fichier Markdown par chapitre."""
    md = src / "02-markdown"
    fichiers = sorted((md / "chapitres").glob("*.md"))
    textes = [f.read_text(encoding="utf-8-sig") for f in fichiers]
    menu = []
    guildes = []
    for f, t in zip(fichiers, textes):
        cible = guildes if f.stem.startswith("guilde") else menu
        cible.append(ecrire(dossier, f.stem.replace(".", "-"), t, f.stem))
    nb = len(menu)
    if guildes:
        menu.append({"Guildes": guildes})
    annexes = [ecrire(dossier, "annexe-" + f.stem, f.read_text(encoding="utf-8-sig"), f.stem)
               for f in sorted(md.glob("annexes/*.md")) + sorted(md.glob("*.md"))
               if f.stem != f"tome-{n:02}" and not f.stem.startswith("manuscrit-initial")
               and f.stem != "bibliographie"]
    annexes.append(ecrire(dossier, "figures", figures(
        sorted((src / "05-illustrations/svg").glob("*.svg")), dossier, textes)))
    annexes.append(ecrire(dossier, "references", references(src / "03-data/sources.json")))
    for nom, titre in QUALITE:
        f = src / f"08-quality-control/{nom}.md"
        if f.exists():
            page = ecrire(dossier, nom, f.read_text(encoding="utf-8-sig"), titre)
            annexes.append({titre: next(iter(page.values()))})
    return menu, annexes, nb


def tome_d_un_bloc(n, src, dossier):
    """Tomes 10 à 13 : un seul manuscrit, découpé à chaque titre de chapitre."""
    textes = src / "sources" if n == 13 else src
    texte = (textes / ("manuscrit.md" if n == 13 else f"tome-{n}.md")).read_text(encoding="utf-8-sig")
    parties = re.split(r"^(?=#{1,2} (?:%d\.\d\d\b|Annexes|Bibliographie))" % n, texte, flags=re.M)
    menu, annexes = [], []
    for p in parties[1:]:
        m = re.match(r"#+ (\d+)\.(\d+)", p)
        if m:
            menu.append(ecrire(dossier, f"{m[1]}-{m[2]}", p))
        else:
            nom = re.match(r"#+ (\w+)", p)[1].lower()
            annexes.append(ecrire(dossier, nom, p))
    nb = len(menu)
    if (src / "annexes-detaillees.md").exists():
        annexes.append(ecrire(dossier, "annexes-detaillees",
                              (src / "annexes-detaillees.md").read_text(encoding="utf-8-sig"), "Annexes détaillées"))
    svgs = sorted((src / "figures").glob("*.svg")) + sorted(FIGURES_PDF.glob(f"figure-{n}-*.svg"))
    if svgs:
        annexes.append(ecrire(dossier, "figures", figures(svgs, dossier, [])))
    if n == 13:
        annexes.append(ecrire(dossier, "references", references(textes / "sources.json")))
    page = ecrire(dossier, "scientific-audit",
                  (textes / "scientific-audit.md").read_text(encoding="utf-8-sig"), "Audit scientifique")
    annexes.append({"Audit scientifique": next(iter(page.values()))})
    return menu, annexes, nb


def liens(entrees, prefixe=""):
    for e in entrees:
        for titre, cible in e.items():
            if isinstance(cible, list):
                yield f"{prefixe}- {titre}"
                yield from liens(cible, prefixe + "    ")
            else:
                yield f"{prefixe}- [{titre}]({cible.split('/')[-1]})"


def verifier_figures():
    """Arrête la construction si une figure n'apparaît dans aucun chapitre."""
    for dossier in sorted(DOCS.glob("tome-*")):
        pages = "".join(p.read_text(encoding="utf-8") for p in dossier.glob("*.md") if p.stem != "figures")
        oubliees = [f.name for f in sorted(dossier.glob("figures/*.svg")) if f"(figures/{f.name})" not in pages]
        if oubliees:
            raise SystemExit(f"{dossier.name} : figures absentes des chapitres : {', '.join(oubliees)}")


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    (DOCS / "assets").mkdir(parents=True)
    shutil.copy(SITE / "assets/site.css", DOCS / "assets/site.css")
    (OUT / "overrides").mkdir()
    (OUT / "overrides/main.html").write_text(
        '{% extends "base.html" %}\n{% block announce %}<strong>Version de travail.</strong> '
        "Ces contenus n’ont pas été validés de façon exhaustive : vérifiez les sources "
        "avant toute application.{% endblock %}\n", encoding="utf-8")

    nav, cartes = [{"Accueil": "index.md"}], []
    for n, titre in TITRES.items():
        dossier, src = f"tome-{n:02}", TOMES / f"tome-{n:02}"
        (DOCS / dossier).mkdir()
        menu, annexes, nb = (tome_en_fichiers if n < 10 else tome_d_un_bloc)(n, src, dossier)
        pdf = next(p for d in (src / "01-pdf", src) for p in sorted(d.glob(f"{dossier}*.pdf")))
        shutil.copy(pdf, DOCS / dossier / pdf.name)
        mo = f"{pdf.stat().st_size / 1e6:.1f}".replace(".", ",")
        page = [f"# Tome {n} — {titre}", "", f"[Télécharger le PDF ({mo} Mo)]({pdf.name}){{ .md-button }}",
                "", "## Chapitres", "", *liens(menu), "", "## Annexes et sources", "", *liens(annexes), ""]
        (DOCS / dossier / "index.md").write_text("\n".join(page), encoding="utf-8")
        nav.append({f"{n}. {titre}": [f"{dossier}/index.md", *menu, {"Annexes et sources": annexes}]})
        cartes.append(f'<li><span class="num">{n}</span><span><a class="titre" href="{dossier}/">'
                      f'{html.escape(titre)}</a><span class="infos">{nb} chapitres · '
                      f'<a href="{dossier}/{pdf.name}">PDF, {mo} Mo</a></span></span></li>')
    verifier_figures()
    (DOCS / "index.md").write_text(
        "---\nhide: [toc]\n---\n# Permaculture\n\nUne encyclopédie scientifique, agronomique et technique. "
        "Choisissez un tome, ou cherchez un mot dans l’ensemble du texte avec la barre de recherche.\n\n"
        '<ol class="tomes">\n' + "\n".join(cartes) + "\n</ol>\n", encoding="utf-8")
    # JSON est du YAML valide : pas de dépendance supplémentaire.
    base = (SITE / "mkdocs.yml").read_text(encoding="utf-8")
    (OUT / "mkdocs.yml").write_text(base + "nav: " + json.dumps(nav, ensure_ascii=False) + "\n", encoding="utf-8")
    print(len(list(DOCS.rglob("*.md"))), "pages préparées")


if __name__ == "__main__":
    main()
