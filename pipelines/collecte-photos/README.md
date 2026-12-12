# PERMACULTURE — enrichissement photographique du tome 12 V2

Le catalogue contient 1 531 fiches (1 525 entrées végétales et 6 champignons). Le fichier index-recherche.csv fournit des liens de recherche, PAS des liens d'images validés. Aucune photo n'a été récupérée à ce stade : les appels HTTPS aux API échouent par résolution DNS dans l'environnement de création. Le script est testé avec réponses simulées, pas avec les API réelles.

## Exécution sur un ordinateur connecté
Python 3.10+ ; aucune dépendance externe.

```bash
python3 collect_photos.py --limit 10
python3 collect_photos.py --download
```

La première commande teste dix fiches ; la deuxième poursuit la récupération sur tout le corpus et télécharge les fichiers image. Relancer la même commande reprend les résultats déjà enregistrés. Pour retenter les fiches sans correspondance exacte : `--retry-missing`. Les appels sont séquentiels, espacés et soumis à une stratégie de réessai. En cas de panne répétée, la collecte s'interrompt. Ne pas supprimer le checkpoint pour reprendre.

## Sorties
- photos.json et photos.csv : URLs effectivement retournées, taxon, source, attribution, licence si connue et état de traitement.
- catalogue-enrichi.json : copie du catalogue avec données photos.
- photos/ : fichiers téléchargés (option --download) nommés par ID de fiche.
- checkpoint.jsonl : journal de reprise.

Le script ne filtre pas les résultats en fonction de la licence. La provenance reste conservée ; les droits de republication doivent être vérifiés avant diffusion publique. Une photo n'est associée automatiquement qu'en cas de correspondance nominale stricte avec le rang et le règne. Les 79 agrégats et 4 sections exigent un traitement manuel pour éviter de présenter une espèce membre comme l'ensemble du groupe. Les synonymes non résolus ne sont pas assimilés automatiquement. Une correspondance taxonomique API ne garantit pas la qualité ou l'identification visuelle de l'image. Le fichier index-recherche.csv permet une recherche manuelle pour chaque fiche.

Sources : https://api.inaturalist.org/v1/docs/ ; https://techdocs.gbif.org/en/openapi/ ; https://commons.wikimedia.org/wiki/Commons:Machine-readable_data
