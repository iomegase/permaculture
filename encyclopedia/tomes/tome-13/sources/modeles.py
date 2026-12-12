"""Scénarios illustratifs Amandèches, sans données terrain mesurées. Python 3, stdlib."""
import json,csv,math
from pathlib import Path
ROOT=Path(__file__).parent
p=json.loads((ROOT/'hypotheses.json').read_text())
def eau(a,net,eta,q,cap,jours):
    if not (a>=0 and net>=0 and 0<eta<=1 and q>=0 and cap>=0 and jours>=0): raise ValueError('Entrées hydriques invalides')
    d=a*net/1000/eta; s=q*86.4; deficit=max(0,d-s)
    return [d,s,deficit,deficit*jours,max(0,deficit*jours-cap),cap/deficit if deficit else None]
def food(crops):
    out=[]
    for c in crops:
        name,a,y,f,k,prot,lip=c; kg=a*y*f
        out.append([name,a,y,f,k,prot,lip,kg,kg*k,kg*prot,kg*lip])
    return out
def annual(p):
    out=[]; cumulative=0
    for y,a,turn,proc,extra,cv,fix,invest,hrs in p['economy']:
        # turn is the raw-equivalent revenue per m² before diversion. processed volume is in € raw equivalent.
        raw=a*turn; fresh=raw-proc; transformed=proc*extra; ca=fresh+transformed; costs=ca*cv+fix
        gross=ca-costs; cash=gross-invest; cumulative+=cash
        out.append([y,a,raw,fresh,transformed,ca,costs,gross,invest,cash,cumulative,hrs,gross/hrs if hrs else None])
    return out
def tourism(n,days,occ,price,variable,fixed,capex):
    nights=n*days*occ; ca=nights*price; margin=ca*(1-variable)-fixed
    return [nights,ca,margin,capex/margin if margin>0 else None]
def compute(p):
    water=[[a,n,*eau(a,n,p['eta'],p['source_l_s'],p['stock_m3'],p['dry_days'])] for a in [3000,7500,15000] for n in [2,3,4]]
    animals=[[name,n,d,n*d*365] for name,n,d in p['animals']]
    need=sum(a[3] for a in animals); target=need*(1+p['forage_margin']); forage=[[y,u,target/1000/(y*u)] for y in [2.5,4,5.5] for u in [.65,.8]]
    foods=food(p['food']); totals=[sum(r[i] for r in foods) for i in [1,7,8,9,10]]
    eco=annual(p); tourist=[[n,o,price,*tourism(n,365,o,price,p['tourism_variable'],n*p['tourism_fixed_per_unit'],n*p['hll_cost']+p['tourism_shared'])] for n in [2,4] for o in [.2,.35,.5] for price in [120,180]]
    return {'water':water,'animals':animals,'forage_target_kg':target,'forage':forage,'food':foods,'food_totals':totals,'economy':eco,'tourism':tourist}
if __name__=='__main__':
    r=compute(p); (ROOT/'resultats.json').write_text(json.dumps(r,ensure_ascii=False,indent=2))
    headers={'water':['surface_m2','besoin_net_mm_j','demande_m3_j','source_m3_j','deficit_m3_j','deficit_periode_m3','manque_apres_stock_m3','autonomie_j'], 'animals':['espece','effectif','kg_MS_j_individu','kg_MS_an'], 'forage':['rendement_t_MS_ha','fraction_utilisable','surface_ha'], 'food':['culture','surface_m2','rendement_kg_m2','fraction_comestible_apres_pertes','kcal_kg','proteines_g_kg','lipides_g_kg','kg_utiles','kcal','proteines_g','lipides_g'], 'economy':['an','surface_m2','CA_brut_equivalent_frais','CA_frais','CA_transforme','CA_total','charges_hors_travail','surplus_avant_travail','investissements','flux_avant_travail_dette_impots','cumul','heures','surplus_par_heure'], 'tourism':['unites','occupation','prix_nuit','nuits_vendues','CA','marge_avant_travail_dette_impots','retour_simple_ans']}
    for k,h in headers.items():
        with (ROOT/f'{k}.csv').open('w',encoding='utf-8-sig',newline='') as f: w=csv.writer(f);w.writerow(h);w.writerows(r[k])
    assert abs(r['forage_target_kg']-5869.2)<1e-8
    assert abs(eau(15000,3,.85,0,48,20)[0]-52.94117647)<1e-6
    assert sum(x[1] for x in p['land'])==130000
    assert abs(r['tourism'][0][3]-146)<1e-8
    assert all(x[3]+x[4]==x[5] for x in r['economy'])
    assert all(abs(x[7]-x[8]-x[9])<1e-8 for x in r['economy'])
    print('6 assertions réussies; résultats générés.')
