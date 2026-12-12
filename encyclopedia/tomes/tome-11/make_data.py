import json,csv,re,itertools
from pathlib import Path
from engine import solve
p=Path(__file__).parent
s=json.loads((p/'scenario.json').read_text()); r=solve(s)
interval={'anyOf':[{'type':'null'},{'type':'array','minItems':2,'maxItems':2,'items':{'type':'number'}}]}
num={'type':'number','minimum':0}
traits={'type':'object','required':['ph','light','water'],'properties':{'ph':{'anyOf':[{'type':'null'},{'type':'array','minItems':2,'maxItems':2,'items':{'type':'number','minimum':0,'maximum':14}}]},**{k:{'anyOf':[{'type':'null'},{'type':'array','minItems':2,'maxItems':2,'items':{'type':'number','minimum':0,'maximum':1}}]} for k in ['light','water']}},'additionalProperties':False}
profile={'type':'object','required':['id','label','synthetic','traits','roles','area','cost','water','blocked'],'properties':{'id':{'type':'string','minLength':1},'label':{'type':'string'},'synthetic':{'const':True},'traits':traits,'roles':{'type':'array','items':{'type':'string'},'uniqueItems':True},'area':num,'cost':num,'water':num,'blocked':{'type':'boolean'}},'additionalProperties':False}
keys=['ph','light','water']; positive={'type':'number','exclusiveMinimum':0}; frac={'type':'number','minimum':0,'maximum':1};
obj=lambda fields:{'type':'object','required':list(fields),'properties':fields,'additionalProperties':False}
site=obj({k:{'anyOf':[{'type':'null'},{'type':'number','minimum':0,'maximum':14 if k=='ph' else 1}]} for k in keys})
scenario=obj({'version':{'const':'synthetic-1'},'site':site,'weights':obj({k:positive for k in keys}),'margins':obj({k:positive for k in keys}),'critical':{'type':'array','uniqueItems':True,'items':{'enum':keys}},'min_score':frac,'min_coverage':frac,'budgets':obj({k:num for k in ['area','cost','water']}),'required_roles':{'type':'array','items':{'type':'string'},'uniqueItems':True},'conflicts':{'type':'array','items':{'type':'array','minItems':2,'maxItems':2,'uniqueItems':True,'items':{'type':'string'}}},'candidates':{'type':'array','maxItems':18,'items':profile}})
scenario={'$schema':'https://json-schema.org/draft/2020-12/schema',**scenario}; profile={'$schema':'https://json-schema.org/draft/2020-12/schema',**profile}
for name,d in [('scenario.schema.json',scenario),('plant-profile.schema.json',profile)]: (p/name).write_text(json.dumps(d,ensure_ascii=False,indent=2))
import jsonschema
jsonschema.Draft202012Validator.check_schema(scenario); jsonschema.validate(s,scenario)
for v in s['candidates']: jsonschema.validate(v,profile)
api={'openapi':'3.1.0','info':{'title':'Permaculture – prototype documentaire','version':'0.1.0'},'paths':{'/v1/guilds/solve':{'post':{'summary':'Résolution synthétique (contrat, non déployé)','requestBody':{'required':True,'content':{'application/json':{'schema':{'$ref':'./scenario.schema.json'}}}},'responses':{'200':{'description':'Solution ou infaisabilité','content':{'application/json':{'schema':{'type':'object','required':['engine','version','status','scenario_hash','result','scores','limitations'],'properties':{'status':{'enum':['optimal_demo','infeasible_demo']},'result':{'type':['object','null']}}}}}},'422':{'description':'Entrée invalide'}}}}}}
(p/'openapi.json').write_text(json.dumps(api,ensure_ascii=False,indent=2))
with (p/'candidate-scores.csv').open('w',newline='') as f:
 w=csv.writer(f); w.writerow(['id','status','score','coverage','conservative','missing']);
 for i,v in r['scores'].items(): w.writerow([i,v['status'],v['score'],v['coverage'],v['conservative'],';'.join(v['missing'])])
with (p/'alternatives.csv').open('w',newline='') as f:
 w=csv.writer(f); w.writerow(['ids','area_m2','cost_eur','water_units','objective']);
 for ids in [('A','B','C'),('A','C','D'),('A','B','C','D')]:
  a=[v for v in s['candidates'] if v['id'] in ids]; totals={k:sum(v[k] for v in a) for k in s['budgets']}; o=sum(totals[k]/s['budgets'][k] for k in totals)+sum(1-r['scores'][i]['conservative'] for i in ids); w.writerow(['+'.join(ids),*totals.values(),o])
refs=[]
for line in (p/'sources.tsv').read_text().splitlines():
 i,author,title,url,typ=line.split('\t'); refs.append(dict(id=i,author=author,title=title,url=url,access='2026-12-11',verification=typ))
(p/'sources.json').write_text(json.dumps(refs,ensure_ascii=False,indent=2))
(p/'references.bib').write_text('\n\n'.join('@misc{'+x['id']+',\n  author = {'+x['author']+'},\n  title = {'+x['title']+'},\n  url = {'+x['url']+'},\n  note = {'+x['verification']+'; consulté le 11 décembre 2026}\n}' for x in refs))
chapters=re.split(r'(?m)^# ',(p/'chapitres.txt').read_text())[1:]
with (p/'coverage-matrix.csv').open('w',newline='') as f:
 w=csv.writer(f); w.writerow(['chapter','topic','status','sources','limits']);
 for ch in chapters:
  heading=ch.splitlines()[0]; i,t=heading.split(' | ',1); src=re.search(r'(?m)^@ SOURCES \| (.+)$',ch).group(1); w.writerow([i,t,'rédigé',src,'revue ciblée ; modèle ou proposition à valider localement'])
(p/'observation-template.csv').write_text('observation_id,site_id,block_id,treatment_id,plant_id,taxon_id,cultivar_id,protocol_id,date,trait_id,value,unit,uncertainty,source_id,notes\n')
claims=[{'id':'C11-01','statement':'Les cooccurrences ne suffisent pas à établir une interaction causale.','sources':['S11-12'],'status':'documented','chapter':'11.07'},{'id':'C11-02','statement':'Les données SoilGrids de 250 m ne constituent pas une analyse de sol locale.','sources':['S11-13'],'status':'documented_with_inference','chapter':'11.09'},{'id':'C11-03','statement':'La validation par blocs tient compte des dépendances spatiales ou temporelles.','sources':['S11-17'],'status':'documented','chapter':'11.20'},{'id':'C11-04','statement':'La sélection synthétique A+C+D est optimale selon le modèle illustratif.','sources':[],'status':'computed_synthetic','chapter':'11.11'}]
(p/'scientific-claims.json').write_text(json.dumps(claims,indent=2,ensure_ascii=False))
concepts=[{'id':'T11-'+str(i+1).zfill(2),'label':l,'definition':d} for i,(l,d) in enumerate([('Taxon','Concept de classification versionné.'),('Cultivar','Matériel cultivé nommé, distinct du concept taxonomique.'),('Trait','Caractéristique définie avec méthode et unité.'),('Assertion','Proposition contextualisée associée à une source.'),('Provenance','Historique de l’origine et des transformations.'),('Couverture','Fraction pondérée des critères connus.'),('Guilde','Assemblage de plantes visant des fonctions explicites.'),('Contrainte forte','Condition non compensable.'),('Pareto','Ensemble de solutions non dominées.'),('Validation externe','Évaluation sur des données non utilisées pour le réglage.'),('Cooccurrence','Présence conjointe observée, sans causalité présumée.'),('Scénario','Jeu versionné de paramètres et hypothèses.')])]
(p/'concepts.json').write_text(json.dumps(concepts,indent=2,ensure_ascii=False))
print('JSON Schema validés; fiches:',len(s['candidates']),'chapitres:',len(chapters),'sources:',len(refs))
