import json
from pathlib import Path
from jsonschema import Draft202012Validator
p=Path(__file__).parent
rows=json.loads((p/'catalogue.json').read_text())
sources={x['id'] for x in json.loads((p/'sources.json').read_text())}
schema=json.loads((p/'catalogue.schema.json').read_text())
v=Draft202012Validator(schema)
assert len(rows)==len({r['id'] for r in rows})==len({r['scientific_name'] for r in rows})
for r in rows:
    v.validate(r)
    assert set(r['source_leads']) <= sources
    assert not r['engine_eligible'] and not r['synthetic']
    assert all(x is None for x in r['traits'].values())
for o in json.loads((p/'traits-observations.json').read_text()):
    assert o['taxon_id'] in {r['id'] for r in rows} and o['source_id'] in sources
    assert o['value_min'] <= o['value_max']
print(f'{len(rows)} profils validés structurellement; aucune recommandation activée.')
