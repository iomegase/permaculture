import json,csv,re,html,os
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak,KeepTogether,Flowable,Preformatted
from reportlab.graphics.shapes import Drawing,Rect,String,Line,Circle
from reportlab.lib.utils import simpleSplit
P=Path(__file__).parent
for nm,fn in [('Lato','Lato-Regular.ttf'),('LatoB','Lato-Bold.ttf'),('LatoI','Lato-Italic.ttf')]: pdfmetrics.registerFont(TTFont(nm,'/usr/share/fonts/truetype/lato/'+fn))
pdfmetrics.registerFontFamily('Lato',normal='Lato',bold='LatoB',italic='LatoI',boldItalic='LatoB')
ink=colors.HexColor('#20372F'); green=colors.HexColor('#3D6653'); muted=colors.HexColor('#586D63'); pale=colors.HexColor('#E7EFE9'); line=colors.HexColor('#C2D3C8'); white=colors.white
W,H=A4; M=52; CW=W-2*M
style={
 'eyebrow':ParagraphStyle('eyebrow',fontName='LatoB',fontSize=9,leading=12,textColor=green,spaceAfter=12),
 'cover':ParagraphStyle('cover',fontName='LatoB',fontSize=35,leading=39,textColor=ink,spaceAfter=18),
 'subtitle':ParagraphStyle('subtitle',fontName='Lato',fontSize=16,leading=21,textColor=muted,spaceAfter=18),
 'h1':ParagraphStyle('h1',fontName='LatoB',fontSize=23,leading=28,textColor=ink,spaceAfter=14),
 'h2':ParagraphStyle('h2',fontName='LatoB',fontSize=12,leading=15,textColor=green,spaceBefore=7,spaceAfter=4),
 'body':ParagraphStyle('body',fontName='Lato',fontSize=10.4,leading=14.1,textColor=ink,spaceAfter=6),
 'small':ParagraphStyle('small',fontName='Lato',fontSize=9,leading=12,textColor=muted,spaceAfter=5),
 'cell':ParagraphStyle('cell',fontName='Lato',fontSize=9.4,leading=12,textColor=ink),
 'th':ParagraphStyle('th',fontName='LatoB',fontSize=9.4,leading=12,textColor=white),
 'call':ParagraphStyle('call',fontName='Lato',fontSize=10,leading=14,textColor=ink),
 'toc':ParagraphStyle('toc',fontName='Lato',fontSize=10.8,leading=15,textColor=ink),
 'code':ParagraphStyle('code',fontName='Courier',fontSize=8.5,leading=11,textColor=ink,backColor=pale,borderPadding=7,spaceAfter=8),
}
E=html.escape
story=[]; refs=json.loads((P/'sources.json').read_text()); byid={r['id']:r for r in refs}; s=json.loads((P/'scenario.json').read_text()); result=json.loads((P/'result.json').read_text()); chapters=re.split(r'(?m)^# ',(P/'chapitres.txt').read_text())[1:]; headings=[c.splitlines()[0].split(' | ',1) for c in chapters]
class Anchor(Flowable):
 def __init__(self,key,title): Flowable.__init__(self); self.key=key;self.title=title;self.width=0;self.height=0
 def draw(self): self.canv.bookmarkPage(self.key); self.canv.addOutlineEntry(self.title,self.key,0,False)
def par(t,k='body',raw=False): return Paragraph(t if raw else E(t),style[k])
def add(t,k='body',raw=False): story.append(par(t,k,raw))
def head(k,t): story.append(Anchor(k,t)); add(k,'eyebrow'); add(t,'h1')
def table(rows,widths=None):
 data=[[par(str(v),'th' if i==0 else 'cell') for v in row] for i,row in enumerate(rows)]; t=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT'); t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),green),('ROWBACKGROUNDS',(0,1),(-1,-1),[white,pale]),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)])); story.append(t); story.append(Spacer(1,8))
def call(t):
 x=Table([[par('<b>EXEMPLE / APPLICATION</b><br/>'+E(t),'call',True)]],colWidths=[CW],hAlign='LEFT');x.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),pale),('LEFTPADDING',(0,0),(-1,-1),10),('RIGHTPADDING',(0,0),(-1,-1),10),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),8),('LINEBEFORE',(0,0),(0,0),3,green)]));story.append(x);story.append(Spacer(1,7))
def diagram(labels):
 d=Drawing(CW,78); n=len(labels); bw=(CW-14*(n-1))/n
 for i,label in enumerate(labels):
  x=i*(bw+14); d.add(Rect(x,19,bw,43,rx=4,ry=4,fillColor=pale,strokeColor=line)); texts=simpleSplit(label,'LatoB',9,bw-10)
  for j,txt in enumerate(texts): d.add(String(x+bw/2,44-(j-(len(texts)-1)/2)*11,txt,fontName='LatoB',fontSize=9,fillColor=ink,textAnchor='middle'))
  if i<n-1:
   x2=x+bw; d.add(Line(x2+2,40,x2+11,40,strokeColor=green));d.add(Line(x2+8,43,x2+11,40,strokeColor=green));d.add(Line(x2+8,37,x2+11,40,strokeColor=green))
 story.append(d)
def br():story.append(PageBreak())
story.append(Spacer(1,86)); add('PERMACULTURE / ENCYCLOPÉDIE SCIENTIFIQUE, AGRONOMIQUE ET TECHNIQUE','eyebrow');story.append(Spacer(1,18));add('TOME 11','eyebrow'); add('Bases de données, modélisation informatique et algorithmes','cover');add('Transformer les connaissances agronomiques en référentiels, règles, modèles et outils de décision reproductibles.','subtitle'); story.append(Spacer(1,14));table([['Périmètre','Contenu'],['Partie 17','22 chapitres : données botaniques, interactions, optimisation, IA et validation.'],['Annexes','Schémas, contrats, calculs reproductibles et prototype exécutable.'],['Édition','Revue documentaire ciblée, scénarios synthétiques et limites explicites.']],[95,CW-95]);story.append(Spacer(1,32)); add('ÉDITION APPROFONDIE · 11 DÉCEMBRE 2026','eyebrow');add('Volume générique : aucune application au cas de la ferme. Les paramètres du démonstrateur ne constituent pas des observations botaniques.','small');br()
head('SOMMAIRE','Organisation du volume'); add('Les renvois ci-dessous sont cliquables. Les chapitres couvrent les axes convenus ; le détail textuel du plan original de la partie 17 n’a pas été retrouvé.','small')
for i,t in headings: add(f'<link href="#{i}"><b>{i}</b>  {E(t)}</link>','toc',True)
for i,t in [('A1','Architecture et dictionnaire de données'),('A2','Sources, import et interactions'),('A3','Calcul de guilde et contrôle spatial'),('A4','Contrats et intégration logicielle'),('A5','Validation, audit et limites'),('BIB','Bibliographie')]: add(f'<link href="#{i}"><b>{i}</b>  {E(t)}</link>','toc',True)
br()
for chapter in chapters:
 lines=chapter.strip().splitlines();i,t=lines[0].split(' | ',1);head(i,t)
 for l in lines[1:]:
  if not l:continue
  if l.startswith('## '):add(l[3:],'h2')
  elif l.startswith('@ EXEMPLE | '): call(l.split(' | ',1)[1])
  elif l.startswith('@ SOURCES | '):
   src=E(l.split(' | ',1)[1]);src=re.sub(r'S11-\d\d',lambda m:f'<link href="#{m.group()}">{m.group()}</link>',src);add('<b>Références / statut :</b> '+src,'small',True)
  else:add(l)
 br()
head('A1','Architecture et dictionnaire de données');add('A1.1 — Flux du référentiel','h2');diagram(['Sources brutes','Staging et contrôle','Référentiel versionné','Moteur de règles','Décision expliquée']);add('Chaque étape conserve la provenance. Les corrections sont versionnées ; les calculs historiques restent reproductibles. La couche de présentation ne doit jamais réécrire les données scientifiques.');add('A1.2 — Modèle relationnel de démonstration','h2');table([['Entité','Clés / relations','Fonction'],['source','id','Origine, droits, version'],['taxon / taxon_name','taxon_id','Concept et noms'],['external_identifier','autorité, identifiant, version','Correspondance externe'],['cultivar','taxon_id','Matériel cultivé'],['trait_definition','id','Définition, unité'],['context','id','Protocole, conditions'],['measurement','taxon, trait, source, contexte','Valeur brute et normalisée'],['interaction','source, cible, contexte, preuve','Assertion directionnelle'],['simulation','version, hash','Entrée et résultat figés']],[130,170,CW-300]);add('A1.3 — Contraintes d’intégrité','h2');add('Le fichier schema.sql crée les dix tables SQLite et trois index explicites. Les clés étrangères et l’ordre des bornes sont contrôlés. Les cycles taxonomiques, la gestion fine des licences et les migrations PostgreSQL nécessitent des contrôles supplémentaires.');br()
head('A2','Sources, import et interactions');table([['Source','Utilisation','Ne démontre pas'],['WFO / POWO','Noms et classification','Rendement local'],['GBIF','Occurrences documentées','Interaction causale'],['TRY','Mesures de traits','Exigence horticole universelle'],['MIAPPE / BrAPI','Métadonnées expérimentales','Validité d’un résultat'],['SoilGrids / ERA5-Land','Contexte régional','Mesure de parcelle'],['AquaCrop / Yield-SAFE','Modèles à paramétrer','Prévision sans calibration']],[126,190,CW-316]);add('A2.1 — Circuit de validation','h2');diagram(['Import brut','Contrôle licence','Résolution du taxon','Unité et contexte','Publication / rejet']);add('A2.2 — Exemple de graphe de preuve','h2');d=Drawing(CW,105)
for x,y,l in [(64,62,'Plante source'),(CW/2,62,'Auxiliaire'),(CW-64,62,'Ravageur')]:
 d.add(Rect(x-58,y-15,116,30,rx=5,ry=5,fillColor=pale,strokeColor=line));d.add(String(x,y-3,l,textAnchor='middle',fontName='LatoB',fontSize=10,fillColor=ink))
for x1,x2,lab in [(122,CW/2-58,'Attraction ?'),(CW/2+58,CW-122,'Prédation ?')]:
 d.add(Line(x1,62,x2,62,strokeColor=green));d.add(Line(x2-5,66,x2,62,strokeColor=green));d.add(Line(x2-5,58,x2,62,strokeColor=green));d.add(String((x1+x2)/2,80,lab,textAnchor='middle',fontName='Lato',fontSize=8,fillColor=muted))
d.add(String(CW/2,17,'Effet sur la culture : à mesurer séparément',textAnchor='middle',fontName='LatoB',fontSize=10,fillColor=green));story.append(d);add('Schéma conceptuel : aucune espèce, interaction ni efficacité réelle n’est affirmée. Chaque flèche nécessite sa propre preuve et son contexte.','small');br()
head('A3','Calcul de guilde et contrôle spatial');add('A3.1 — Résultats du scénario synthétique','h2');add('Budgets : 26 m², 100 €, 15 unités d’eau abstraites. Quatre rôles requis. A et F sont incompatibles dans ce jeu fictif ; E a une donnée critique manquante, G est bloqué.');rows=[['Candidat','État','Score','Couverture']];
for k,v in result['scores'].items():rows.append([k,v['status'],f"{v['score']:.3f}" if v['score'] is not None else '—',f"{v['coverage']:.2f}"])
table(rows,[80,165,110,CW-355]);add('A3.2 — Alternatives admissibles','h2'); alt=list(csv.reader((P/'alternatives.csv').open()));table([['Sélection','m²','€','Eau*','Objectif ↓']]+[[r[0],r[1],r[2],r[3],f'{float(r[4]):.4f}'] for r in alt[1:]],[120,70,70,70,CW-330]);call('A+C+D minimise l’objectif (2,0474) parmi les trois sous-ensembles admissibles. L’emprise additive ne valide pas leur placement. *Les unités d’eau sont fictives.');add('A3.3 — Contrôle de distance','h2');d=Drawing(CW,100);d.add(Circle(95,50,37,fillColor=pale,strokeColor=green));d.add(Circle(169,50,28,fillColor=pale,strokeColor=green));d.add(Line(95,50,169,50,strokeColor=ink));d.add(String(132,55,'4 m',fontName='LatoB',fontSize=9,textAnchor='middle'));d.add(String(95,12,'r = 2 m',fontName='Lato',fontSize=9,textAnchor='middle'));d.add(String(169,12,'r = 1,5 m',fontName='Lato',fontSize=9,textAnchor='middle'));d.add(String(230,62,'Marge : 0,5 m',fontName='LatoB',fontSize=10,fillColor=ink));d.add(String(230,45,'Distance ≥ somme des rayons + marge',fontName='Lato',fontSize=9,fillColor=muted));story.append(d);br()
head('A4','Contrats et intégration logicielle');add('A4.1 — Exécution locale','h2');story.append(Preformatted('python engine.py\npython -m unittest -v test_engine\npython make_data.py  # nécessite jsonschema',style['code']));add('L’exécutable Python ne nécessite aucune connexion réseau. Les JSON Schema sont validés séparément ; le moteur applique également des contrôles métier. Les fichiers de résultat et le hash du scénario permettent de reproduire l’essai.');add('A4.2 — Extrait du profil JSON','h2');story.append(Preformatted('''{
  "id": "A", "synthetic": true,
  "traits": {"ph": [6, 7], "light": [0.5, 1], "water": [0.4, 0.7]},
  "roles": ["canopy", "food"],
  "area": 12, "cost": 35, "water": 5, "blocked": false
}''',style['code']));add('A4.3 — Proposition de contrat API','h2');table([['Champ','Sens / contrainte'],['version','Version du référentiel'],['site','pH, lumière, eau ; null si inconnu'],['weights / margins','Paramètres explicites et positifs'],['budgets','Surface, coût, eau'],['required_roles','Fonctions obligatoires'],['candidates / conflicts','Profils et conflits attestés ou synthétiques'],['result / scores','Sélection, statut, critères et couverture']],[155,CW-155]);add('Le contrat openapi.json décrit POST /v1/guilds/solve. Il ne contient ni serveur HTTP ni authentification. Pour la production : connecter la base, intégrer une validation côté serveur, contrôler l’accès et adapter les migrations.');br()
head('A5','Validation, audit et limites');add('A5.1 — Résultats des vérifications','h2');table([['Contrôle','Résultat'],['Moteur Python','25 tests unitaires réussis'],['Optimum','3 alternatives vérifiées ; A+C+D'],['Contrats JSON','7 profils et 1 scénario validés'],['SQLite','10 tables créées ; clés étrangères testées'],['Sources','24 références identifiées'],['Programme','22 chapitres ; plan détaillé reconstitué']],[190,CW-190]);add('A5.2 — Limites et portée','h2');add('La revue est ciblée, non systématique. Les notices et pages institutionnelles ne constituent pas un audit complet des textes intégraux. Les niveaux de preuve proposés exigent une évaluation par assertion ; quatre exemples structurés figurent dans scientific-claims.json. Aucun essai agronomique n’a été réalisé. Les règles et coefficients illustratifs ne sont pas validés en plein champ.');add('A5.3 — Périmètre du code','h2');add('Le prototype est limité à 18 candidats, à des emprises additives et à un contrôle géométrique circulaire. Il ne télécharge pas de données réelles et ne contient pas une application Next.js déployée. Le moteur ne valide pas directement tous les champs du contrat JSON. Les modèles de croissance et de rendement sont pédagogiques. Aucun benchmark de production à 5 000 taxons n’est revendiqué.');add('A5.4 — Conditions de passage en production','h2');add('Acquisition autorisée et taxonomie revue ; données de traits contextualisées ; contrôle des licences et de sécurité ; validation sur des sites indépendants ; tests de charge, de restauration et d’accès ; revue métier des recommandations à fort impact. Un catalogue botanique et une étude de terrain restent des livrables distincts des tomes 12 et 13.');br()
head('BIB','Bibliographie et documentation');add('Les références sont des points d’entrée documentaires, consultés au niveau des notices ou des pages publiques. Elles ne constituent pas une revue exhaustive. Les identifiants sont réutilisés dans le manuscrit, la matrice et les fichiers structurés.','small')
for i,r in enumerate(refs):
 if i==12:br();add('BIBLIOGRAPHIE · SUITE','eyebrow')
 title=f"<a name='{r['id']}'/><b>{r['id']} · {E(r['author'])}</b> — {E(r['title'])}. <link href='{E(r['url'],quote=True)}' color='#3D6653'>Ouvrir la référence</link>."
 add(title,'body',True);add(r['verification'],'small')
# Convert source text into Markdown, including annex notes / bibliography.
md='# Tome 11 — Bases de données, modélisation informatique et algorithmes\n\n'+(P/'chapitres.txt').read_text().replace('@ EXEMPLE | ','**Exemple :** ').replace('@ SOURCES | ','**Références :** ')
md+='\n\n## Annexes\n\nVoir les contrats JSON, schéma SQL, moteur Python, scénarios et résultats dans l’archive.\n\n## Bibliographie\n'+'\n'.join(f"- {r['id']} — {r['author']}. [{r['title']}]({r['url']}). {r['verification']}." for r in refs)
(P/'tome-11.md').write_text(md)
def decor(c,d):
 c.saveState();c.setStrokeColor(line);c.setLineWidth(.5);c.line(M,42,W-M,42);c.setFont('Lato',8);c.setFillColor(muted);c.drawString(M,29,'PERMACULTURE / TOME 11 · ÉDITION APPROFONDIE');c.drawRightString(W-M,29,str(d.page));
 if d.page>1:c.setFont('LatoB',8);c.setFillColor(green);c.drawString(M,H-30,'PERMACULTURE / TOME 11');c.drawRightString(W-M,H-30,'DONNÉES · MODÈLES · ALGORITHMES')
 c.restoreState()
out=P/'tome-11.pdf';doc=SimpleDocTemplate(str(out),pagesize=A4,leftMargin=M,rightMargin=M,topMargin=49,bottomMargin=54,title='Tome 11 — Bases de données, modélisation informatique et algorithmes',author='PERMACULTURE');doc.build(story,onFirstPage=decor,onLaterPages=decor)
