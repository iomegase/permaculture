import csv,json,math,calendar,pathlib
D=pathlib.Path(__file__).parent
# Inputs deliberately illustrative, not measured nor copied from Ciqual.
raw=[('Céréales sèches',600,.40,.85,1,3400,110,20),('Légumineuses sèches',400,.18,.85,1,3400,230,15),('Pommes de terre',250,2.50,.80,1,770,20,1),('Oléagineux → huile',500,.20,.95,.40*.70*.95,9000,0,1000),('Légumes divers',350,2,.80,1,350,15,2),('Fruits frais',250,1.20,.80,1,500,5,2),('Noix décortiquées',250,.15,.75,1,6500,150,650)]
rows=[]
for n,a,y,f,g,e,p,l in raw:
    m=a*y*f*g;rows.append([n,a,y,f,g,e,p,l,m,m*e,m*p/1000,m*l/1000])
area=sum(r[1] for r in rows); energy=sum(r[9] for r in rows); protein=sum(r[10] for r in rows); fat=sum(r[11] for r in rows)
headers=['produit','surface_nette_m2','rendement_brut_kg_m2','fraction_utile','coefficient_transformation','kcal_kg_final','proteines_g_kg_final','lipides_g_kg_final','masse_finale_kg','energie_kcal','proteines_kg','lipides_kg']
scenarios=[]
for n in [1,2,4]:
 for target in [.25,.5,.75,1]:
  k=n*2200*365*target/energy
  scenarios.append([n,target,k*area,k*area/.70,k*energy,k*protein,k*fat,.7*target,1.2*target])
# Store simulation: fixed 12 months and identifiable local stock, no purchases.
months=['Jan','Fév','Mar','Avr','Mai','Juin','Juil','Août','Sep','Oct','Nov','Déc']
days=[31,28,31,30,31,30,31,31,30,31,30,31]
food=[];s=100
for i,harv in enumerate([0,0,0,0,0,0,0,0,100,150,0,0]):
 loss=s*.02; need=25; use=min(need,s-loss+harv); end=s-loss+harv-use;food.append([months[i],s,harv,loss,need,use,need-use,end]);s=end
# Water monthly bucket aggregated: inflow before demand assumption, may underestimate deficits and overestimate overflow.
rain=[65,55,60,55,65,50,35,40,55,80,85,75]; irr=[0,0,0,10,25,45,65,60,25,5,0,0];water=[];s=10; cap=20
for i,(p,demand) in enumerate(zip(rain,irr)):
 inflow=p*150*.8/1000; overflow=max(0,s+inflow-cap);avail=min(cap,s+inflow);used=min(avail,demand);end=avail-used;water.append([months[i],p,s,inflow,demand,used,demand-used,overflow,end]);s=end
# Electricity monthly upper bound ignoring submonthly mismatch; no battery carried between months
spec=[45,65,95,115,130,140,145,130,100,80,50,45];pv=[]
for i,v in enumerate(spec):
 gen=3*v;load=8*days[i];used=min(gen,load);pv.append([months[i],days[i],v,gen,load,used,max(0,load-gen),max(0,gen-load)])
# Economic model, fictional amounts; fixed 12k costs + 5k amort + 18k owner labour = 35k
fin=[]
for label,rev,rate in [('Bas',42000,.30),('Central',60000,.30),('Haut',72000,.30),('Choc conjoint',42000,.38)]:
 var=rev*rate; fin.append([label,rev,rate,var,12000,5000,18000,rev-var-12000,rev-var-35000])
# cash flow example 60000 receipts 18000 variable + 12000 fixed + 18000 drawings + 4000 principal = 8000 net cash
receipts=[1000,1500,2000,3500,5500,7000,8000,8000,7500,6500,5500,4000]
assert sum(receipts)==60000
variable=[1800,2200,2400,2200,1800,1500,1200,1100,1000,900,900,1000];assert sum(variable)==18000
cash=[];s=6000
for i,(r,v) in enumerate(zip(receipts,variable)):
 principal=1000 if i in [2,5,8,11] else 0; end=s+r-v-1000-1500-principal;cash.append([months[i],s,r,v,1000,1500,principal,end]);s=end
sets={
 'panier':(headers,rows), 'scenarios':(['equivalents_adultes','taux_cible','surface_nette_m2','surface_fonciere_m2','kcal','proteines_kg','lipides_kg','couverture_bas','couverture_haut'],scenarios),
 'stock':(['mois','stock_debut_kg','recolte_kg','pertes_kg','demande_kg','servi_kg','deficit_kg','stock_fin_kg'],food),
 'eau':(['mois','pluie_mm','stock_debut_m3','collecte_m3','demande_m3','servi_m3','deficit_m3','debordement_m3','stock_fin_m3'],water),
 'pv':(['mois','jours','productible_kwh_kwc','generation_kwh','demande_kwh','usage_local_max_kwh','deficit_min_kwh','surplus_min_kwh'],pv),
 'economie':(['scenario','ca_eur','taux_variable','charges_variables_eur','charges_fixes_eur','amortissement_eur','travail_valorise_eur','excedent_avant_travail_amort_eur','resultat_economique_eur'],fin),
 'tresorerie':(['mois','solde_debut_eur','encaissement_eur','charges_variables_eur','charges_fixes_eur','prelevement_foyer_eur','principal_eur','solde_fin_eur'],cash)}
for name,(h,r) in sets.items():
 with (D/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f: w=csv.writer(f);w.writerow(h);w.writerows(r)
# Invariants / numerical checks
assert all(abs(r[1]+r[2]-r[3]-r[5]-r[7])<1e-8 for r in food)
assert all(abs(r[2]+r[3]-r[5]-r[7]-r[8])<1e-8 for r in water)
assert all(abs(r[3]-r[5]-r[7])<1e-8 and abs(r[4]-r[5]-r[6])<1e-8 for r in pv)
assert all(abs(r[1]+r[2]-sum(r[3:7])-r[7])<1e-8 for r in cash)
assert abs(sum(r[9] for r in rows)-energy)<1e-8
assert abs(cash[-1][-1]-14000)<1e-8
print('surface, energy, protein, fat',area,energy,protein,fat,'water',sum(r[3] for r in water),sum(r[4] for r in water),sum(r[6] for r in water),'PV',sum(r[3] for r in pv),sum(r[4] for r in pv),sum(r[5] for r in pv),'cash min',min(r[-1] for r in cash))
