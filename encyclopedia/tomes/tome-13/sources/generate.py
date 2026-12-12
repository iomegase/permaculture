import json,csv,re,math,html,os
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak,KeepTogether,Flowable
from reportlab.graphics.shapes import Drawing,Rect,String,Line,Polygon
from reportlab.lib.enums import TA_LEFT
ROOT=Path(__file__).parent
p=json.loads((ROOT/'hypotheses.json').read_text());r=json.loads((ROOT/'resultats.json').read_text());sources=json.loads((ROOT/'sources.json').read_text())
OUT=ROOT.parent/'tome-13-ferme-des-amandeches.pdf'
for name,fn in [('DV','DejaVuSans.ttf'),('DVB','DejaVuSans-Bold.ttf')]:pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/truetype/dejavu/'+fn))
pdfmetrics.registerFontFamily('DV',normal='DV',bold='DVB')
ink=colors.HexColor('#24382e'); green=colors.HexColor('#315e4d'); gold=colors.HexColor('#9b6f3a'); muted=colors.HexColor('#59665d'); cream=colors.HexColor('#f2f1e9'); rule=colors.HexColor('#d6ddd4'); pale=colors.HexColor('#e8efe8')
W,H=A4; M=45; CW=W-2*M
styles={
 'h':ParagraphStyle('h',fontName='DVB',fontSize=19,leading=24,textColor=ink,spaceAfter=12),
 'sub':ParagraphStyle('sub',fontName='DVB',fontSize=11.2,leading=15,textColor=green,spaceBefore=9,spaceAfter=5),
 'p':ParagraphStyle('p',fontName='DV',fontSize=11,leading=16.5,textColor=ink,spaceAfter=8),
 'sm':ParagraphStyle('sm',fontName='DV',fontSize=8,leading=11,textColor=muted,spaceAfter=6),
 'cell':ParagraphStyle('cell',fontName='DV',fontSize=9,leading=13,textColor=ink),
 'head':ParagraphStyle('head',fontName='DVB',fontSize=8.8,leading=12,textColor=colors.white),
 'toc':ParagraphStyle('toc',fontName='DV',fontSize=9.5,leading=13.7,textColor=ink),
 'cover':ParagraphStyle('cover',fontName='DVB',fontSize=31,leading=37,textColor=ink,spaceAfter=12),
 'deck':ParagraphStyle('deck',fontName='DV',fontSize=13.2,leading=19,textColor=muted,spaceAfter=14)}

def pp(text,style='p'):return Paragraph(html.escape(str(text)),styles[style])
def raw(text,style='p'):return Paragraph(text,styles[style])
def tbl(rows,widths=None):
    n=len(rows[0]); widths=widths or [CW/n]*n
    t=Table([[pp(c,'head' if i==0 else 'cell') for c in row] for i,row in enumerate(rows)],colWidths=widths,repeatRows=1,hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),green),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,cream]),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('LINEBELOW',(0,0),(-1,0),0.4,green),('LINEBELOW',(0,-1),(-1,-1),0.5,rule)]));return t

def fr(x,d=0):
    if x is None:return '—'
    return f'{x:,.{d}f}'.replace(',',' ').replace('.',',')

class Anchor(Flowable):
    def __init__(self,key,title):Flowable.__init__(self);self.key=key;self.title=title;self.width=0;self.height=0
    def draw(self):self.canv.bookmarkPage(self.key);self.canv.addOutlineEntry(self.title,self.key,0,False)

story=[]; toc=[]
def new(title,key):
    story.append(PageBreak());story.append(Anchor(key,title));story.append(pp(title,'h'))
def par(x):story.append(pp(x))
def small(x):story.append(pp(x,'sm'))
def tab(rows,w=None):story.append(tbl(rows,w));story.append(Spacer(1,10))
def label(x):story.append(pp(x,'sub'))
def add_chapter(body):
    lines=body.splitlines();i=0
    while i<len(lines):
        line=lines[i].strip()
        if line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                cells=[x.strip() for x in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'[:\- ]+',x) for x in cells):rows.append(cells)
                i+=1
            n=len(rows[0]); widths=[CW*.34,CW*.66] if n==2 else ([CW*.25,CW*.23,CW*.52] if n==3 else None)
            tab(rows,widths);continue
        if line:par(line)
        i+=1

# Cover
story.append(Spacer(1,67));story.append(pp('PERMACULTURE','sub'));story.append(pp('ENCYCLOPÉDIE SCIENTIFIQUE, AGRONOMIQUE ET TECHNIQUE','sm'));story.append(Spacer(1,33));story.append(pp('TOME 13','sub'));story.append(pp('La Ferme des\nAmandèches'.replace('\n',' '),'cover'));story.append(pp('Étude de cas • Conception d’une ferme permaculturelle dans le Cantal','deck'))
D=Drawing(CW,145);D.add(Rect(0,0,CW,145,fillColor=cream,strokeColor=None));
for j,(v,l) in enumerate([('13 ha','périmètre déclaré'),('3 000 m²','pilote agricole'),('20 ans','horizon stratégique')]):
    x=17+j*CW/3;D.add(String(x,88,v,fontName='DVB',fontSize=23,fillColor=green));D.add(String(x,65,l,fontName='DV',fontSize=9,fillColor=muted))
D.add(Line(17,45,CW-17,45,strokeColor=rule));D.add(String(17,25,'AVANT-PROJET  •  DÉCEMBRE 2026',fontName='DVB',fontSize=10,fillColor=gold));story.append(D);story.append(Spacer(1,23));par('Application des douze premiers volumes à un projet réel : sols, eau, biodiversité, production, autonomie, bâti, économie et suivi scientifique.');small('Document de conception et de décision. Les plans sont conceptuels ; données de dossier et hypothèses ne constituent ni relevés de terrain ni autorisations.');
# toc
chapters=re.split(r'^## (.+)$',(ROOT/'manuscrit.md').read_text(),flags=re.M);chapters=list(zip(chapters[1::2],chapters[2::2]));
new('Sommaire','sommaire');small('Cliquer sur un chapitre pour y accéder. Les signets PDF reprennent les sections et annexes.')
for title,body in chapters:
    key=title.split(' ')[0];story.append(raw(f'<link href="#{key}" color="#315e4d">{html.escape(title)}</link>','toc'))
story.append(Spacer(1,9))
for k,t in [('A','Budget foncier'),('A2','Schéma des flux'),('B','Stress hydrique et scénarios'),('C','Panier alimentaire'),('D','Fourrage et pâturage'),('E','Économie agricole'),('E2','Sensibilité agrotouristique'),('F','Données, suivi et contrôle'),('REF','Références et provenance')]:story.append(raw(f'<link href="#{k}" color="#315e4d">{k} — {t}</link>','toc'))
for title,body in chapters:
    key=title.split(' ')[0];new(title,key);add_chapter(body)
# Annex A
new('Annexe A — Budget foncier','A');small('Modèle d’allocation de surfaces, sans géométrie cadastrale. Les surfaces humide, infrastructures et ateliers sont des hypothèses modifiables.')
tab([['Occupation hypothétique','m²','ha','Part (%)']]+[[n,fr(a),fr(a/10000,2),fr(a/130000*100,1)] for n,a in p['land']]+[['TOTAL','130 000','13,00','100']],[CW*.58,CW*.15,CW*.12,CW*.15]);
D=Drawing(CW,106);x=0
for a,c in [(30000,'#819d78'),(30000,'#315e4d'),(70000,'#b7a481')]:
    w=CW*a/130000;D.add(Rect(x,50,w,35,fillColor=colors.HexColor(c),strokeColor=None));x+=w
for x,v,l in [(0,'3 ha','Agricole brut'),(CW*3/13,'3 ha','Bois'),(CW*6/13,'7 ha','Landes / ouverts')]:D.add(String(x+6,63,v,fontName='DVB',fontSize=12,fillColor=colors.white if l!='Landes / ouverts' else ink));D.add(String(x+6,37,l,fontName='DV',fontSize=8,fillColor=ink))
story.append(D);par('Le périmètre touristique éventuel est un sous-ensemble des landes ; les surfaces de pâturage éventuellement autorisées ne sont pas ajoutées au total.');
new('Annexe A.2 — Schéma des flux','A2');small('Schéma de proximité fonctionnelle, non orienté, non géoréférencé, non à l’échelle. Aucune position cadastrale réelle n’est déduite.')
D=Drawing(CW,420)
boxes=[(10,322,145,72,'Z5  Milieux humides','Conservation / exclusion'),(180,322,145,72,'Z4  Bois et landes','Inventaire / gestion'),(350,322,145,72,'Z3  Pâturage','Conditionnel / séparé'),(10,192,145,72,'Z2  Maraîchage','Planches / petits fruits'),(180,192,145,72,'Z2–3  Jardin-forêt','Pérennes / essais'),(350,192,145,72,'Accueil éventuel','STECAL / OAP'),(10,62,145,72,'Eau / stockage','Réseaux séparés'),(180,62,145,72,'Z0–1  Ferme','Tri, logement, atelier'),(350,62,145,72,'Sorties / marché','Accès / transport')]
for x,y,w,h,t,s in boxes:
    D.add(Rect(x,y,w,h,rx=5,ry=5,fillColor=pale,strokeColor=green,strokeWidth=.7));D.add(String(x+8,y+42,t,fontName='DVB',fontSize=9,fillColor=ink));D.add(String(x+8,y+23,s,fontName='DV',fontSize=7.6,fillColor=muted))
for x1,y1,x2,y2 in [(82,134,82,192),(155,228,180,228),(252,192,252,134),(155,98,180,98),(325,98,350,98),(422,192,422,134),(252,322,252,264)]:
    D.add(Line(x1,y1,x2,y2,strokeColor=gold,strokeWidth=1.5));a=math.atan2(y2-y1,x2-x1);D.add(Polygon([x2,y2,x2-7*math.cos(a-.45),y2-7*math.sin(a-.45),x2-7*math.cos(a+.45),y2-7*math.sin(a+.45)],fillColor=gold,strokeColor=None))
D.add(String(10,22,'Flèches : flux à organiser ; aucune flèche ne valide un raccordement réel.',fontName='DV',fontSize=8,fillColor=muted));story.append(D)
par('Vérifier sur le terrain les distances entre cultures et grange, la différence de niveau eau/cultures, la protection des captages, les accès pompiers et les cheminements du public. Les milieux humides sont exclus des flux d’aménagement.');
new('Annexe B — Stress hydrique','B');small('Hypothèses communes : 85 % efficacité ; source à 0 L/s ; stockage utile 48 m³ ; 20 jours secs. Les besoins humains, animaux et atelier ne sont pas compris.')
tab([['m²','mm/j','m³/j','20 j (m³)','Manque (m³)','Stock (j)']]+[[fr(a),fr(n),fr(d,2),fr(v,1),fr(l,1),fr(j,2)] for a,n,d,s,df,v,l,j in r['water']]);
label('Sensibilité au débit exploitable à 15 000 m² / 3 mm/j');
rows=[['Débit L/s','Apport m³/j','Déficit m³/j','Réserve 20 j','Manque avec 48 m³']]
for q in [0,.1,.2,.4,.6]:
    demand=15000*3/1000/.85; supply=q*86.4; deficit=max(0,demand-supply);rows.append([fr(q,1),fr(supply,2),fr(deficit,2),fr(deficit*20,1),fr(max(0,deficit*20-48),1)])
tab(rows);par('La règle de décision est de calculer la surface maximale à partir du débit fiable et du stockage réellement disponible. Avec débit nul et 48 m³ sur 20 jours à 3 mm/j, la surface maximale théorique vaut 680 m² (avant usages prioritaires). Un débit de 0,6 L/s n’est pas constaté sur le terrain.');
new('Annexe C — Panier alimentaire','C');small('Simulation pour deux adultes ; densités nutritionnelles indicatives non extraites de Ciqual. Fraction utile inclut pertes et, selon culture, transformation. Les quantités produites ne démontrent pas un régime équilibré.')
tab([['Culture','m²','kg utiles','kcal/an','Prot. g','Lip. g']]+[[x[0],fr(x[1]),fr(x[7],1),fr(x[8]),fr(x[9]),fr(x[10])] for x in r['food']]+[['TOTAL',fr(r['food_totals'][0]),fr(r['food_totals'][1],1),fr(r['food_totals'][2]),fr(r['food_totals'][3]),fr(r['food_totals'][4])]],[CW*.30,CW*.10,CW*.13,CW*.17,CW*.15,CW*.15]);
label('Couverture énergétique en sensibilité au rendement');D=Drawing(CW,125)
for i,(factor,c) in enumerate([(0.75,'#ad8b64'),(1,'#315e4d'),(1.25,'#819d78')]):
    pct=r['food_totals'][2]*factor/1606000; y=90-i*35;D.add(String(0,y+7,f'{factor*100:.0f} % du rendement',fontName='DV',fontSize=8.5,fillColor=ink));D.add(Rect(125,y,260,20,fillColor=cream,strokeColor=None));D.add(Rect(125,y,min(1.15,pct)*260/1.15,20,fillColor=colors.HexColor(c),strokeColor=None));D.add(String(397,y+6,fr(pct*100,1)+' %',fontName='DVB',fontSize=10,fillColor=ink))
D.add(Line(125+260/1.15,14,125+260/1.15,115,strokeColor=gold,strokeDashArray=[3,3]));story.append(D);par('Repère annuel : 1 606 000 kcal. Compléter le modèle par saison, besoins individuels, acides aminés, acides gras essentiels et micronutriments.');
new('Annexe D — Bilan fourrager','D');tab([['Animal','Effectif','kg MS/j/ind.','kg MS/an']]+[[n,fr(a),fr(d,1),fr(t)] for n,a,d,t in r['animals']]+[['TOTAL','6','—','4 891'],['Objectif +20 %','—','—',fr(r['forage_target_kg'],1)]]);label('Surface productive selon rendement et fraction utilisable');tab([['Rendement t MS/ha','Fraction utilisable','ha nécessaires']]+[[fr(y,1),fr(u*100)+' %',fr(a,2)] for y,u,a in r['forage']]);par('La surface productive doit être distinguée de la surface clôturée. La fraction utilisable tient compte des refus, des pertes et de la nécessité de préserver la repousse ; le modèle n’établit pas une ration ni un chargement autorisé.');label('Hiver : exemple de stock');par('À 13,4 kg MS/j pour 180 jours, stock consommé = 2 412 kg MS. Si le foin contient 85 % MS et qu’une perte additionnelle de 10 % du stock brut est retenue, il faut 2 412 / (0,85 × 0,90) ≈ 3 153 kg de foin brut. Ne pas additionner cette réserve au bilan annuel sans vérifier la période et les pertes déjà intégrées.');
new('Annexe E — Économie agricole sur cinq ans','E');small('Simulation hors tourisme, fiscalité, cotisations, dette, travail rémunéré, prix foncier et restauration complète du logement. € constants, sans inflation. Le flux partiel n’est pas une trésorerie bancaire.')
tab([['An','m²','CA frais','CA transfo.','CA total','Charges']]+[[str(x[0]),fr(x[1]),fr(x[3]),fr(x[4]),fr(x[5]),fr(x[6])] for x in r['economy']]);tab([['An','Surplus','Capex','Flux partiel','Cumul','h travail']]+[[str(x[0]),fr(x[7]),fr(x[8]),fr(x[9]),fr(x[10]),fr(x[11])] for x in r['economy']]);
D=Drawing(CW,152);base=130;D.add(Line(50,base,CW-8,base,strokeColor=rule));D.add(String(5,base-3,'0 €',fontName='DV',fontSize=8,fillColor=muted));pts=[]
for i,x in enumerate(r['economy']):
    xx=75+i*95;yy=base+x[10]/80000*100;pts.append((xx,yy));D.add(Rect(xx-13,yy,26,base-yy,fillColor=colors.HexColor('#9b6f3a'),strokeColor=None));D.add(String(xx-25,yy-12,fr(x[10]/1000,1)+' k€',fontName='DV',fontSize=8,fillColor=ink));D.add(String(xx-9,3,'A'+str(x[0]),fontName='DV',fontSize=8,fillColor=muted))
story.append(D);par('Le creux cumulé est 73 880 € avant dépenses non modélisées. Ajouter fonds de roulement, TVA, financement, charges sociales, rémunérations privées et aléas avant de déterminer un besoin de financement complet.');
new('Annexe E.2 — Sensibilité agrotouristique','E2');small('Simulation conditionnelle. 365 jours disponibles par unité, 30 % de charges variables, 2 000 € fixes/unité/an, 16 000 €/unité + 20 000 € de dépenses partagées. Hors travail, dette et impôts.')
tab([['Unités','Occup.','€/nuit','Nuits','CA €','Surplus €','Retour brut (ans)']]+[[fr(n),fr(o*100)+' %',fr(pr),fr(nights,1),fr(ca),fr(m),fr(ret,2)] for n,o,pr,nights,ca,m,ret in r['tourism']]);par('Le retour simple divise les dépenses initiales par le surplus annuel simulé. Il ignore la montée en charge, les renouvellements, la saisonnalité et le coût du capital ; il ne constitue donc pas une rentabilité financière. Le modèle sans recettes touristiques reste le scénario de référence.');
label('Sensibilité agricole en année 5');par('À 69 000 € de CA, charges variables 35 % et charges fixes 20 000 €, surplus 24 850 €. Une baisse de CA de 25 % donne 13 637,50 € avant travail. Pour couvrir 20 000 € de fixes et 63 000 € de travail à 15 €/h avec 35 % de charges variables, il faudrait environ 127 692 € de CA annuel, hors dette, impôts et renouvellement. Ce seuil est une simulation de gestion, pas une cible de vente garantie.');
new('Annexe F — Données à acquérir et audit','F');tab([['Donnée','Méthode / provenance','Priorité'] ,['Surfaces et zonage','Acte, polygones, plans opposables et OAP','P0'],['Débit de source et puits','Mesures sur cycle hydrologique et essai professionnel','P0'],['Humidité et habitats','Délimitation par expert, relevés SIG','P0'],['Sol et géologie','Analyses laboratoire, profils et carte IGN/BRGM','P0'],['Bâti, réseaux, ANC','Diagnostics, devis et SPANC','P0'],['Climat et irradiation','Stations, capteurs, PVGIS','P1'],['Rendement et travail','Lots, planches, heures et ventes','P1'],['Statuts, débouchés et prix','Conseillers, entretiens, contrats/devis','P1']],[CW*.29,CW*.55,CW*.16]);
par('La présente édition repose sur une revue documentaire ciblée, deux dossiers historiques du projet et des informations communiquées par le porteur. Les références scientifiques sont des notices/résumés, et non une revue systématique. Aucune mesure in situ, série météo extraite, carte cadastrale géoréférencée, analyse de sol, devis contractuel, étude hydrogéologique ou autorisation finale n’a été obtenue. Les informations privées sont conservées au niveau nécessaire au projet.');
par('Le code Python et les CSV de calcul permettent de reproduire les scénarios. Six assertions de base contrôlent les sommes foncières, besoins hydriques, fourrage, nuits et identités comptables. Ces contrôles ne valident pas les hypothèses, les procédures réglementaires ou les résultats agronomiques. Le registre de données distingue les déclarations, les sources officielles et les hypothèses.');
# References flow split across pages as needed
new('Références et provenance','REF');small('Sources consultées le 12 décembre 2026. Pour les sources web, le lien ouvre la notice ou le document officiel. Les sources réglementaires doivent être revérifiées avant décision.')
for s in sources:
    title=html.escape(s['titre']); typ=html.escape(s['type']); usage=html.escape(s['usage']); link= f' <link href="{html.escape(s["url"],quote=True)}" color="#315e4d">Consulter la source</link>.' if s['url'] else ''
    story.append(KeepTogether([raw(f'<b>{s["id"]}</b> — {title}.{link}','p'),raw(f'{typ}. {usage}.','sm')]))
# Footer
class Doc(SimpleDocTemplate):pass

def footer(canv,doc):
    pg=doc.page
    if pg==1:
        canv.setFillColor(green);canv.rect(0,H-11,W,11,fill=1,stroke=0)
    else:
        canv.setStrokeColor(rule);canv.line(M,H-30,W-M,H-30);canv.setFont('DVB',7.4);canv.setFillColor(green);canv.drawString(M,H-21,'PERMACULTURE / TOME 13');canv.setFont('DV',7.4);canv.drawRightString(W-M,H-21,'FERME DES AMANDÈCHES')
    canv.setStrokeColor(rule);canv.line(M,34,W-M,34);canv.setFont('DV',8);canv.setFillColor(muted);canv.drawString(M,21,'Édition de conception • Décembre 2026');canv.drawRightString(W-M,21,str(pg));
doc=Doc(str(OUT),pagesize=A4,leftMargin=M,rightMargin=M,topMargin=49,bottomMargin=47,title='Tome 13 — La Ferme des Amandèches',author='PERMACULTURE',allowSplitting=1)
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print(OUT)
# Registers and bibliographic export
reg=[['parcelle','surface_m2_declaree','role','statut']]
for name,a,role in [('AH0078',5590,'Agricole'),('AH0079',11955,'Agricole'),('0F0113',None,'Bâti'),('0F0114',None,'Agricole et zone humide'),('0F0063',5600,'Milieux naturels'),('0F0065',5870,'Milieux naturels'),('0F0066',7420,'Milieux naturels'),('0F0067',400,'Milieux naturels'),('0F0069',6450,'Milieux naturels'),('0F0070',1010,'Milieux naturels'),('0F0071',5430,'Milieux naturels'),('0F0072',5960,'Milieux naturels'),('0F0073',12770,'Milieux naturels'),('0F0074',41500,'Périmètre STECAL 5000 m² demandé inclus'),('0F0085',None,'Milieux naturels'),('0F0112',None,'Milieux naturels')]:reg.append([name,a,role,'déclaré à vérifier'])
with (ROOT/'parcelles.csv').open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(reg)
for name,headers in {'observations-climat':['date','station_id','temperature_min_C','temperature_max_C','pluie_mm','vent_m_s','commentaire'],'observations-eau':['date','point_id','volume_L','duree_s','debit_L_s','niveau_m','stock_m3','meteo','statut'],'observations-sol':['date','unite_id','profondeur_cm','methode','pH','C_organique_pct','densite_t_m3','P_mg_kg','K_mg_kg','commentaire'],'suivi-cultures':['date','planche_id','taxon','cultivar','surface_nette_m2','kg_brut','kg_marchand','eau_m3','temps_h','CA_EUR'],'suivi-animaux':['date','animal_id','espece','poids_kg','note_etat_corporel','fourrage_kg_MS','observations'],'suivi-arbres':['date','individu_id','taxon','cultivar','survie','hauteur_m','diametre_mm','kg_recolte','commentaire'],'suivi-financier':['date','atelier','categorie','montant_EUR','nature_flux','justificatif','statut']}.items():
    with (ROOT/f'{name}.csv').open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerow(headers)
with (ROOT/'coverage-matrix.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f);w.writerow(['chapitre','sujet','statut','limite']);w.writerows([[t.split(' ')[0],t.split(' — ',1)[1],'rédigé','avant-projet ; données locales à vérifier'] for t,b in chapters])
with (ROOT/'references.bib').open('w') as f:
    for s in sources:
        if s['url']:f.write('@misc{'+s['id']+',\n  title = {'+s['titre']+'},\n  url = {'+s['url']+'},\n  note = {'+s['type']+' ; consulté 2026-12-12}\n}\n\n')
