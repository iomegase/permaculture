# PERMACULTURE

Encyclopédie scientifique, agronomique et technique en 13 tomes, avec ses données, modèles et sources.

> Version de travail. Les contenus n'ont pas été validés de façon exhaustive : voir `quality/`.

## Organisation

| Dossier | Contenu |
|---|---|
| `encyclopedia/tomes/` | Les 13 tomes, un dossier complet par tome (**fichiers originaux**) |
| `encyclopedia/glossary/`, `appendices/` | Accès aux glossaires et annexes des tomes |
| `encyclopedia/templates/` | À remplir |
| `data/raw/` | Jeux de données téléchargés, non modifiés (exclus de Git) |
| `data/staging/` | Catalogues de plantes candidats, non validés |
| `data/canonical/`, `data/exports/` | À remplir : données validées, puis exports |
| `data/manifests/` | Empreintes SHA-256 des données brutes |
| `media/diagrams/` | Accès aux figures des tomes |
| `media/photos/`, `media/illustrations/` | À remplir |
| `bibliography/` | Accès aux références BibTeX de chaque tome |
| `schemas/`, `database/` | Accès aux schémas JSON, OpenAPI et SQL |
| `pipelines/collecte-photos/` | Script de collecte de photos pour le catalogue |
| `packages/`, `apps/` | À remplir |
| `publications/` | Accès aux 13 PDF |
| `quality/` | Accès aux audits et limites de chaque tome |
| `provenance/` | Archives ZIP d'origine, lot 01 initial, fichiers isolés |
| `tests/` | `run_all.sh` lance les tests des tomes 6 et 11 |
| `docs/` | Accès aux méthodologies des tomes 1 à 9 |

## Règle à retenir

Les « accès » sont des **liens symboliques** vers `encyclopedia/tomes/` (ou `pipelines/`) : rien n'est dupliqué, et modifier le lien modifie l'original.
Chaque tome garde sa structure interne, car ses liens relatifs, manifestes et scripts en dépendent.

## Vérifications

```sh
sh tests/run_all.sh
shasum -a 256 -c data/manifests/raw.sha256
```
