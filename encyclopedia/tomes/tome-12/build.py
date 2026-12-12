import csv,json,os,math,collections,shutil,zipfile,html
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor,white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from jsonschema import Draft202012Validator
P=Path(__file__).parent; OUT=P/'tome-12'; OUT.mkdir(exist_ok=True)
for name,file in [('Lato','Lato-Regular.ttf'),('LatoB','Lato-Bold.ttf'),('LatoI','Lato-Italic.ttf')]: pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/truetype/lato/'+file))
pdfmetrics.registerFontFamily('Lato',normal='Lato',bold='LatoB',italic='LatoI',boldItalic='LatoB')
groups={'Fruit':('12.09','Arbres fruitiers et à coque','S12-09 S12-10 S12-12'), 'Forestier':('12.10','Arbres forestiers et pionniers','S12-01 S12-06 S12-08 S12-19'), 'Arbuste':('12.11','Arbustes et petits fruits','S12-11 S12-12'), 'Grimpante':('12.12','Lianes et grimpantes','S12-08 S12-12'), 'Vivace':('12.13','Légumes vivaces et fraisiers','S12-08 S12-12'), 'Potager':('12.14','Cultures potagères','S12-11 S12-12 S12-13'), 'Grain':('12.15','Grains, légumineuses et oléagineux','S12-13 S12-14 S12-15'), 'Couvert':('12.16','Couverts, fourrages et biomasse','S12-14 S12-15 S12-16'), 'Aromatique':('12.17','Plantes aromatiques et PPAM','S12-12 S12-20 S12-21'), 'Fleur':('12.18','Fleurs, PPAM et sentinelles toxiques','S12-16 S12-20 S12-21 S12-30'), 'Aquatique':('12.19','Plantes aquatiques et de berge','S12-17 S12-18 S12-19'), 'Fungi':('12.20','Champignons cultivés et mycorhiziens','S12-25 S12-26 S12-27')}
notes={
'Fruit':'Séparer cultivar, porte-greffe, phénologie et conduite. Ne pas utiliser le nom de l’espèce seul pour fixer la distance de plantation.',
'Forestier':'Prioriser l’inventaire existant, la régénération et la provenance locale. Les gabarits et l’état hydrique exigent des mesures.',
'Arbuste':'Distinguer ramification, drageonnement, pollinisation et surface réelle de récolte. L’accès aux fruits doit être prévu.',
'Grimpante':'Dimensionner les supports à partir de la charge adulte et de la conduite, non du seul nom botanique.',
'Vivace':'Comparer durée d’établissement, durée de vie productive et contrôle des organes de propagation.',
'Potager':'Identifier le groupe cultivé, le cycle, les rotations sanitaires et le rendement comestible. Les calendriers varient selon le site.',
'Grain':'Mesurer les récoltes sèches, le taux de décorticage et les pertes. Séparer production alimentaire et couvert.',
'Couvert':'Évaluer la compétition, la destruction, la biomasse et la nodulation. Aucune fixation ni restitution chiffrée n’est supposée.',
'Aromatique':'Séparer plante fraîche, sèche, extrait et huile essentielle. Aucune indication thérapeutique ni posologie.',
'Fleur':'Une ressource florale ne garantit pas une régulation des ravageurs. Les sentinelles toxiques ne sont pas des recommandations.',
'Aquatique':'Contrôler la provenance, la profondeur, l’hydrologie et le statut local avant toute introduction. Éviter la diffusion hors bassin.',
'Fungi':'Règne distinct des plantes. La souche, le substrat et la maîtrise des contaminations priment sur un rendement théorique.'}
extra={'Castanea sativa':['S12-24'],'Allium ursinum':['S12-22'],'Colchicum autumnale':['S12-22'],'Cucurbita pepo':['S12-23'],'Cucurbita maxima':['S12-23'],'Hypericum perforatum':['S12-28'],'Robinia pseudoacacia':['S12-19'],'Paulownia tomentosa':['S12-19']}
# preserve source order for permanent identifiers, then sort editorially by group
keys=['category','scientific_name','label','family','habit','habitat_candidate','phenology_candidate','propagation_candidate','uses_candidate','risk_notes','priority_measurements']
rows=[]
for i,line in enumerate((P/'catalogue.psv').read_text().splitlines()[1:],1):
    p=line.split('|'); assert len(p)==len(keys),(i,len(p)); r=dict(zip(keys,p)); n=r['scientific_name']; g=r['category']; r.update(id=f'P12-{i:04d}',kingdom='Fungi' if g=='Fungi' else 'Plantae',synthetic=False,review_status='candidate_editorial',accepted_name=None,external_ids={},cultivar=None,rootstock=None,traits={'ph':None,'light':None,'water':None,'height_m':None,'spread_m':None,'minimum_temperature_c':None,'yield_kg_m2_cycle':None},source_leads=sorted(set(groups[g][2].split()+extra.get(n,[]))),engine_eligible=False,regulatory_status=None,interaction_status='not_assessed',source_scope='group_leads_not_field_verification'); rows.append(r)
rows.sort(key=lambda r:(list(groups).index(r['category']),r['label'].casefold()))
assert len(rows)==len({r['scientific_name'] for r in rows})==120
sources=[]
for l in (P/'sources.psv').read_text().splitlines():
    a,b,c,d,e=l.split('|'); sources.append(dict(id=a,author=b,title=c,url=d,scope=e,access_date='2026-12-12',consultation='web results / notices; not systematic full-text review'))
source_ids={s['id'] for s in sources}; assert all(set(r['source_leads'])<=source_ids for r in rows)
methods=[]
for line in (P/'methodes.txt').read_text().splitlines():
    if line.startswith('12.') and '|' in line: a,b=line.split('|',1); methods.append([a,b,[]])
    else: methods[-1][2].append(line)
# numerical source-specific records: named rootstock and size interval, not generic species trait
obs=[]
for root,lo,hi in [('M27',1.2,1.8),('M9',1.8,2.4)]:
    obs.append({'id':'OBS12-'+root,'taxon_id':next(r['id'] for r in rows if r['scientific_name']=='Malus domestica'),'trait':'reported_tree_height_range','value_min':lo,'value_max':hi,'unit':'m','rootstock':root,'context':'RHS horticultural guidance, mature tree trained as bush; cultivar and conditions affect size','source_id':'S12-10','status':'documented_guidance','sample_size':None,'license':'check source terms before reuse'})

# write data
for f,data in [('catalogue.json',rows),('sources.json',sources),('traits-observations.json',obs)]: (OUT/f).write_text(json.dumps(data,ensure_ascii=False,indent=2))
def csvwrite(name,fields,items):
    with (OUT/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(items)
flat=[{**r,'source_leads':';'.join(r['source_leads']),**r['traits']} for r in rows]
csvwrite('catalogue.csv',['id']+keys+['kingdom','synthetic','review_status','accepted_name','cultivar','rootstock','ph','light','water','height_m','spread_m','minimum_temperature_c','yield_kg_m2_cycle','source_leads','source_scope','engine_eligible','regulatory_status','interaction_status'],flat)
csvwrite('taxon-review.csv',['id','scientific_name','family','kingdom','accepted_name','external_id','review_status','reviewer','date'],rows)
csvwrite('coverage-matrix.csv',['category','chapter','profiles','editorial_profiles','verified_taxonomic_ids','engine_eligible','numeric_observations'],[dict(category=g,chapter=v[0],profiles=sum(r['category']==g for r in rows),editorial_profiles=sum(r['category']==g for r in rows),verified_taxonomic_ids=0,engine_eligible=0,numeric_observations=len(obs) if g=='Fruit' else 0) for g,v in groups.items()])
csvwrite('traits-observations.csv',list(obs[0]),obs)
csvwrite('traits-observations-template.csv',['observation_id','taxon_id','cultivar_id','rootstock_id','trait_id','value','value_min','value_max','unit','organ','stage','method','site','date','sample_size','dispersion','source_id','source_record_id','license','review_status'],[])
csvwrite('interactions-template.csv',['id','source_taxon_id','target_taxon_id','mechanism','organ','treatment','control','context','duration','effect_value','unit','uncertainty','source_id','evidence_level','review_status'],[])
csvwrite('phenology-template.csv',['taxon_id','cultivar','site','year','event','start_date','end_date','method','observer','source_id'],[])
props={k:{'type':'string','minLength':1} for k in keys};props.update(id={'type':'string','pattern':'^P12-[0-9]{4}$'},kingdom={'enum':['Plantae','Fungi']},synthetic={'const':False},review_status={'const':'candidate_editorial'},accepted_name={'type':['null','string']},external_ids={'type':'object'},cultivar={'type':['null','string']},rootstock={'type':['null','string']},traits={'type':'object','required':list(rows[0]['traits']),'properties':{k:{'type':['number','null']} for k in rows[0]['traits']},'additionalProperties':False},source_leads={'type':'array','items':{'enum':sorted(source_ids)},'minItems':1,'uniqueItems':True},engine_eligible={'const':False},regulatory_status={'type':['null','string']},interaction_status={'const':'not_assessed'},source_scope={'const':'group_leads_not_field_verification'})
schema={'$schema':'https://json-schema.org/draft/2020-12/schema','title':'Catalogue candidate v1','type':'object','required':list(props),'properties':props,'additionalProperties':False}; (OUT/'catalogue.schema.json').write_text(json.dumps(schema,ensure_ascii=False,indent=2))
for r in rows: Draft202012Validator(schema).validate(r)
(OUT/'references.bib').write_text('\n\n'.join('@misc{'+s['id']+',\n  author = {{'+s['author']+'}},\n  title = {{'+s['title']+'}},\n  url = {'+s['url']+'},\n  note = {Consultation documentaire : 2026-12-12}\n}' for s in sources))
(OUT/'README.md').write_text('''# PERMACULTURE / Tome 12\n\nCatalogue de préconception de 120 entrées (114 plantes, 6 champignons). Les fiches sont des repères éditoriaux à valider, et non des données de traits vérifiées individuellement. Les deux observations numériques sont des repères horticoles RHS liés au porte-greffe, non des mesures de terrain.\n\n- `catalogue.json` et `catalogue.csv` : mêmes entrées, identifiants internes stables.\n- `catalogue.schema.json` : schéma du catalogue candidat, distinct du modèle synthétique du tome 11.\n- `traits-observations.json` : observations contextuelles de démonstration documentée; aucun transfert automatique dans les profils.\n- `sources.json`, `references.bib` : liens vers les sources et périmètre de consultation.\n- `taxon-review.csv`, `coverage-matrix.csv`, modèles de suivi : enrichissement et audit.\n- `validate.py`, `staging.sql` : contrôle local et proposition de stockage de préproduction.\n\nExécuter `python validate.py` après installation de jsonschema. Ne pas importer dans le moteur du tome 11 sans validation des traits, risques et paramètres du scénario. Aucun enregistrement n'est éligible.\n''')
(OUT/'validate.py').write_text('''import json\nfrom pathlib import Path\nfrom jsonschema import Draft202012Validator\np=Path(__file__).parent\nrows=json.loads((p/'catalogue.json').read_text())\nsources={x['id'] for x in json.loads((p/'sources.json').read_text())}\nschema=json.loads((p/'catalogue.schema.json').read_text())\nv=Draft202012Validator(schema)\nassert len(rows)==len({r['id'] for r in rows})==len({r['scientific_name'] for r in rows})\nfor r in rows:\n    v.validate(r)\n    assert set(r['source_leads']) <= sources\n    assert not r['engine_eligible'] and not r['synthetic']\n    assert all(x is None for x in r['traits'].values())\nfor o in json.loads((p/'traits-observations.json').read_text()):\n    assert o['taxon_id'] in {r['id'] for r in rows} and o['source_id'] in sources\n    assert o['value_min'] <= o['value_max']\nprint(f'{len(rows)} profils validés structurellement; aucune recommandation activée.')\n''')
(OUT/'staging.sql').write_text('''-- PostgreSQL, proposition non exécutée sur une base réelle.\nCREATE TABLE IF NOT EXISTS botanical_catalogue_staging (\n  id text PRIMARY KEY,\n  scientific_name text NOT NULL,\n  kingdom text NOT NULL CHECK (kingdom IN ('Plantae','Fungi')),\n  payload jsonb NOT NULL,\n  engine_eligible boolean NOT NULL DEFAULT false CHECK (NOT engine_eligible),\n  review_status text NOT NULL DEFAULT 'candidate_editorial',\n  imported_at timestamptz NOT NULL DEFAULT now(),\n  CHECK (payload->>'id'=id),\n  CHECK (payload->>'engine_eligible'='false')\n);\n-- Import via transaction et requêtes paramétrées. Pas de publication automatique.\n''')
# PDF design: paginated fixed layouts, all paragraphs measured
W,H=A4; M=45; CW=W-2*M; GREEN='#24483F'; DARK='#20302E'; MUTED='#586B65'; LIGHT='#E7EEE9'; GOLD='#AD7845'; PAPER='#FAFAF6'
style=lambda n=10.4,lead=14.2,color=DARK,font='Lato':ParagraphStyle('x',fontName=font,fontSize=n,leading=lead,textColor=HexColor(color),spaceAfter=0,allowWidows=0,allowOrphans=0)
def esc(s): return html.escape(str(s))
path=OUT/'tome-12.pdf'; c=canvas.Canvas(str(path),pagesize=A4); c.setTitle('Tome 12 — Catalogue botanique, fiches techniques et annexes'); c.setAuthor('PERMACULTURE — Encyclopédie scientifique et technique')
page=0; toc=[]; pmap={}; bounds=[]
def base(section,chapter=None):
    global page
    page+=1; c.setFillColor(HexColor(PAPER));c.rect(0,0,W,H,fill=1,stroke=0);c.setFillColor(HexColor(GREEN));c.rect(0,H-8,W,8,fill=1,stroke=0)
    c.setFont('LatoB',9);c.drawString(M,H-28,'PERMACULTURE  /  TOME 12');c.setFont('Lato',9);c.drawRightString(W-M,H-28,section.upper());c.setStrokeColor(HexColor(LIGHT));c.line(M,42,W-M,42);c.setFont('Lato',8.5);c.setFillColor(HexColor(MUTED));c.drawString(M,28,'Édition approfondie • Décembre 2026  |  Catalogue de préconception');c.drawRightString(W-M,28,str(page))
    if chapter: c.bookmarkPage(chapter);c.addOutlineEntry(section,chapter,level=0)
    return H-57
def para(txt,y,size=10.4,lead=14.2,color=DARK,font='Lato',x=M,width=CW):
    p=Paragraph(txt,style(size,lead,color,font)); _,h=p.wrap(width,1000);p.drawOn(c,x,y-h);bounds.append((page,y-h));return y-h
def title(num,txt,y):
    y=para(esc(num),y,11,14,GOLD,'LatoB')-6;return para(esc(txt),y,23,27,GREEN,'LatoB')-15
def end(): c.showPage()
# compute TOC: cover + TOC + methods 8, group pages 3 per page, annexes 1+1+2+3 index
pg=3
for num,head,ps in methods: toc.append((num,head,pg));pg+=1
for g,(num,head,_) in groups.items(): toc.append((num,head,pg));pg+=math.ceil(sum(r['category']==g for r in rows)/3)
for num,head,count in [('12.21','Repères chiffrés et modèle d’observation',1),('12.22','Dictionnaire de données et audit',2),('12.23','Bibliographie et ressources',3),('12.24','Index alphabétique',3)]:toc.append((num,head,pg));pg+=count
# cover
page+=1;c.setFillColor(HexColor(GREEN));c.rect(0,0,W,H,fill=1,stroke=0);c.setFillColor(HexColor('#C9D8CA'));c.setFont('LatoB',13);c.drawString(M,H-83,'ENCYCLOPÉDIE SCIENTIFIQUE, AGRONOMIQUE ET TECHNIQUE');c.setFillColor(white);c.setFont('LatoB',55);c.drawString(M,H-183,'PERMACULTURE');c.setFont('LatoB',25);c.drawString(M,H-240,'TOME 12');y=para('Catalogue botanique,<br/>fiches techniques<br/>et annexes',H-283,37,44,'#FFFFFF','LatoB');y=para('Référentiel de préconception pour les jardins-forêts,<br/>cultures nourricières et écosystèmes agricoles.',y-23,14,20,'#D9E5D9');
for x,num,lab in [(M,'120','entrées'),(M+175,'12','groupes'),(M+345,'30','références')]: c.setFillColor(HexColor('#E2C49A'));c.setFont('LatoB',29);c.drawString(x,165,num);c.setFont('Lato',12);c.drawString(x,146,lab)
c.setFont('LatoB',10);c.setFillColor(white);c.drawString(M,55,'ÉDITION APPROFONDIE  /  DÉCEMBRE 2026');end()
y=base('Sommaire','toc');y=title('','Sommaire',y)
for num,head,p in toc:
    c.setFont('LatoB',10);c.setFillColor(HexColor(GOLD));c.drawString(M,y-11,num);c.setFont('Lato',10.7);c.setFillColor(HexColor(DARK));c.drawString(M+52,y-11,head);c.drawRightString(W-M,y-11,str(p));c.linkRect('',num,(M,y-15,W-M,y+2),relative=0,thickness=0);y-=23
end()
for num,head,ps in methods:
    y=base(head,num);y=title(num,head,y)
    for t in ps:y=para(esc(t),y,11.4,16.3)-11
    end()
for g,(num,head,refs) in groups.items():
    rr=[r for r in rows if r['category']==g]
    npg=math.ceil(len(rr)/3)
    for i in range(npg):
        start=i*len(rr)//npg; stop=(i+1)*len(rr)//npg
        y=base(head,num if i==0 else None);y=title(num if i==0 else num+' / suite',head,y)
        y=para(esc(notes[g]),y,10,13,MUTED)-11
        for r in rr[start:stop]:
            pmap[r['id']]=page;c.bookmarkHorizontalAbsolute(r['id'],y)
            c.setFillColor(HexColor(LIGHT));c.roundRect(M,y-31,CW,31,5,fill=1,stroke=0);c.setFillColor(HexColor(GREEN));c.setFont('LatoB',13);c.drawString(M+9,y-14,r['label']);c.setFont('LatoI',10);c.drawString(M+9,y-26,r['scientific_name']);c.setFont('Lato',8);c.drawRightString(W-M-8,y-15,r['id']);y-=38
            for label,val in [('Famille / forme',r['family']+' · '+r['habit']),('Milieu / saison',r['habitat_candidate']+' ; '+r['phenology_candidate']),('Multiplication',r['propagation_candidate']),('Usages candidats',r['uses_candidate']),('Vigilance',r['risk_notes']),('À mesurer',r['priority_measurements'])]:
                y=para('<b>'+label+' :</b> '+esc(val),y,10.6,13.7,x=M+8,width=CW-16)-1.4
            y=para('Pistes documentaires : '+', '.join(r['source_leads'])+' · Profil candidat, non vérifié champ par champ.',y,8.5,11,MUTED,x=M+8,width=CW-16)-12
        end()
y=base('Repères chiffrés','12.21');y=title('12.21','Repères chiffrés et modèle d’observation',y)
y=para('Le catalogue ne propose pas de seuils universels de rusticité, de pH ou de rendement. Les quelques chiffres ci-dessous illustrent la différence entre un descripteur documenté dans un contexte et une simulation.',y)-14
for o in obs:
    y=para('<b>Pommier / '+o['rootstock']+'</b> — hauteur rapportée : '+str(o['value_min']).replace('.',',')+' à '+str(o['value_max']).replace('.',',')+' m. Source S12-10, guide horticole RHS, arbre conduit en buisson; dépend du greffon, du sol et de la conduite. Taille de l’échantillon non indiquée.',y)-10
y=para('<b>Exemple géométrique (hypothétique).</b> Une couronne de 3 × 4 m occupe 9,42 m² projetés. À 4 m d’espacement sur une grille carrée, la densité théorique est 625 arbres/ha avant allées et bordures. Ce ne sont pas des recommandations de plantation.',y)-12
y=para('<b>Exemple de rendement (hypothétique).</b> 40 kg récoltés − 6 kg triés − 4 kg perdus = 30 kg utilisables. Sur 20 m² nets : 1,50 kg/m²; sur 35 m² bruts : 0,86 kg/m². Pour des champignons, 1,2 kg frais sur 2 kg de substrat sec représente une efficacité biologique de 60 %, non une valeur attendue pour une espèce.',y)-12
y=para('<b>Exemple de germination (hypothétique).</b> 82 graines germées sur 100 : 82 %. Enregistrer la température, la durée, le lot et le critère de germination. Ne pas généraliser à d’autres lots.',y)-12
y=para('<b>Règle d’import :</b> conserver séparément source, unité, cultivar/porte-greffe, site, stade, méthode et incertitude. Les valeurs d’exemple ne sont pas exportées comme traits de taxons.',y);end()
fields=[('id','identifiant interne stable'),('scientific_name','nom saisi, non nécessairement accepté'),('accepted_name','nom réconcilié; null ici'),('kingdom / family','règne et famille; famille à vérifier'),('category / habit','groupe éditorial et forme biologique'),('label','nom vernaculaire français'),('cultivar / rootstock','matériel horticole; null si inconnu'),('habitat_candidate','milieu qualitatif à documenter'),('phenology_candidate','saison indicative, non un calendrier fixe'),('propagation_candidate','méthodes candidates'),('uses_candidate','fonctions et usages potentiels'),('risk_notes','vigilances non exhaustives'),('priority_measurements','champs à mesurer en priorité'),('traits.ph / light / water','seuils non estimés; null'),('traits.height_m / spread_m','dimensions en mètres; null'),('traits.minimum_temperature_c','température de référence à contextualiser'),('traits.yield_kg_m2_cycle','rendement par cycle, à qualifier'),('source_leads / source_scope','pistes de sources, pas preuve individuelle'),('external_ids','identifiants de référentiels, vides ici'),('regulatory_status','statut à vérifier selon juridiction'),('interaction_status','non évalué'),('review_status','candidat éditorial'),('synthetic / engine_eligible','false / false : entrées réelles à valider')]
y=base('Dictionnaire de données','12.22');y=title('12.22','Dictionnaire de données',y)
for a,b in fields:
    y=para('<b>'+esc(a)+'</b> — '+esc(b),y,9.8,12.5)-5
end()
y=base('Audit et limites');y=title('12.22 / suite','Audit scientifique et technique',y)
for t in ['120 entrées uniques : 114 plantes et 6 champignons; 12 groupes éditoriaux. Chaque profil contient un nom scientifique saisi, une famille, une forme biologique, des repères de milieu et de phénologie, un mode de multiplication, des usages candidats, des vigilances et des mesures prioritaires.','30 références et portails identifiés. La consultation porte essentiellement sur des pages de synthèse, notices et résultats de recherche. Les affirmations de chaque profil n’ont pas été reliées individuellement à une source primaire. Aucun identifiant taxonomique externe n’a été résolu.','Le catalogue ne constitue pas un atlas d’identification, une pharmacopée, un guide de cueillette, une liste réglementaire ni une validation des guildes. Aucun seuil numérique générique n’est inventé. Les deux observations horticoles de taille sont conditionnelles au porte-greffe et ne sont pas injectées dans les profils.','Le schéma JSON est vérifié sur l’ensemble des entrées. Les identifiants sont uniques, les pistes de sources pointent vers des références existantes et aucun profil n’est éligible au moteur. Les modèles CSV sont des gabarits vides, pas des observations manquantes déguisées. Le SQL est une proposition de staging non exécutée.','Le détail exhaustif du programme initial du tome 12 n’a pas été retrouvé. Le plan est reconstruit à partir du titre, des thèmes convenus et du tome 11. L’objectif futur de 5 000 références est distinct de cette livraison; 120/5 000 = 2,4 % en nombre d’entrées, non en couverture de traits validés.','Avant publication opérationnelle : réconcilier la taxonomie et les statuts locaux; vérifier chaque champ critique et les droits des données; recueillir les mesures par cultivar et milieu; contrôler les conflits et faire relire les usages alimentaires et médicinaux par des spécialistes. Renvois : tomes 3, 5, 6, 8, 9, 10 et 11.']:
    y=para(esc(t),y,10.8,15)-14
end()
for i in range(0,len(sources),10):
    y=base('Bibliographie', '12.23' if i==0 else None);y=title('12.23' if i==0 else '12.23 / suite','Bibliographie et ressources',y)
    for s in sources[i:i+10]:
        y=para('<b>'+s['id']+' · '+esc(s['author'])+'</b> — '+esc(s['title']),y,10,12.4)-2
        y=para(esc(s['scope'])+' · <link href="'+esc(s['url'])+'" color="#24483F"><u>Consulter la source</u></link>',y,9,11.3,MUTED)-10
    end()
idx=sorted(rows,key=lambda r:r['label'].casefold())
for i in range(0,len(idx),40):
    y=base('Index alphabétique','12.24' if i==0 else None);y=title('12.24' if i==0 else '12.24 / suite','Index alphabétique',y)
    for r in idx[i:i+40]:
        c.setFont('LatoB',9.4);c.setFillColor(HexColor(DARK));c.drawString(M,y-10,r['label']);c.setFont('LatoI',9);c.drawString(M+225,y-10,r['scientific_name']);c.setFont('Lato',9);c.drawRightString(W-M,y-10,str(pmap[r['id']]));c.linkRect('',r['id'],(M,y-13,W-M,y+1),relative=0,thickness=0);y-=15
    bounds.append((page,y));end()
c.save();assert min(v for p,v in bounds)>44,sorted(bounds,key=lambda a:a[1])[:10]
# markdown complete text and index
md=['# Tome 12 — Catalogue botanique, fiches techniques et annexes']
for num,head,ps in methods: md.extend(['\n## '+num+' — '+head,*ps])
for g,(num,head,refs) in groups.items():
    md.extend(['\n## '+num+' — '+head,notes[g]])
    for r in rows:
        if r['category']!=g:continue
        md.append('\n### '+r['id']+' — '+r['label']+' (*'+r['scientific_name']+'*)')
        md.extend([f'- {k}: {r[k]}' for k in keys if k not in ['label','scientific_name','category']]);md.append('Pistes : '+', '.join(r['source_leads']))
md.extend(['\n## Bibliographie',*[f'- {s["id"]} — {s["author"]}. {s["title"]}. {s["url"]} — {s["scope"]}' for s in sources]])
(OUT/'tome-12.md').write_text('\n\n'.join(md))
(OUT/'scientific-audit.md').write_text(f'# Audit du tome 12\n\n- {len(rows)} profils candidats (114 plantes, 6 champignons), {len(groups)} groupes, {len(sources)} sources générales identifiées.\n- {page} pages générées.\n- 120 validations JSON Schema; identifiants uniques, références de sources existantes.\n- 0 identifiant externe résolu; 0 profil vérifié champ par champ; 0 profil éligible au moteur.\n- {len(obs)} repères horticoles contextuels. Les valeurs d’exemple ne sont pas importées.\n- Revue documentaire ciblée, pas de validation indépendante, ni de vérification individuelle de toutes les assertions.\n- SQL non exécuté sur PostgreSQL. Plan reconstruit à partir des thèmes connus.\n')
shutil.copy(P/'build.py',OUT/'build.py');shutil.copy(P/'catalogue.psv',OUT/'catalogue.psv');shutil.copy(P/'sources.psv',OUT/'sources.psv');shutil.copy(P/'methodes.txt',OUT/'methodes.txt')
print('pages',page,'min bottom',min(v for p,v in bounds),'groups',collections.Counter(r['category'] for r in rows),'file',path)
