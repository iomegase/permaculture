"""Prépare un lot de staging, sans activer le moteur ni se connecter à une base."""
import json
from pathlib import Path
from jsonschema import Draft202012Validator
p=Path(__file__).parent
rows=json.loads((p/'catalogue.json').read_text())
v=Draft202012Validator(json.loads((p/'catalogue.schema.json').read_text()))
with (p/'staging.jsonl').open('w',encoding='utf-8') as f:
    for r in rows:
        v.validate(r)
        assert r['engine_eligible'] is False
        f.write(json.dumps({'id':r['id'],'scientific_name':r['scientific_name'],'kingdom':r['kingdom'],'payload':r,'engine_eligible':False,'review_status':r['review_status']},ensure_ascii=False)+'\n')
print(f'{len(rows)} profils préparés pour revue, aucune recommandation active.')
