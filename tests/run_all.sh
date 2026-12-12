#!/bin/sh
# Lance les tests livrés avec les tomes, chacun depuis son propre dossier.
root=$(cd "$(dirname "$0")/.." && pwd)
status=0
(cd "$root/encyclopedia/tomes/tome-06/09-models" && python3 -B test_compatibilite.py) || status=1
(cd "$root/encyclopedia/tomes/tome-11" && python3 -B test_engine.py) || status=1
exit $status
