"""Moteur de démonstration. Aucune valeur botanique réelle. Python 3, bibliothèque standard."""
import itertools, json, math, sys, hashlib
from pathlib import Path
VERSION = '11.1-demo'

def finite(x):
    return isinstance(x, (int,float)) and not isinstance(x,bool) and math.isfinite(x)

def interval_score(value, bounds, margin):
    if value is None or bounds is None: return None
    if not finite(value) or len(bounds)!=2 or not all(finite(v) for v in bounds) or bounds[0]>bounds[1] or not finite(margin) or margin<=0: raise ValueError('invalid range')
    lo, hi = bounds
    return max(0., 1.-max(lo-value, value-hi, 0.)/margin)

def suitability(candidate, site, weights, margins, critical):
    if not weights or not all(finite(v) and v>0 for v in weights.values()): raise ValueError('invalid weights')
    if set(critical)-set(weights): raise ValueError('unknown critical criterion')
    total=sum(weights.values()); observed=0.; points=0.; details={}
    for key,w in weights.items():
        s=interval_score(site.get(key),candidate['traits'].get(key),margins[key]); details[key]=s
        if s is not None: observed+=w; points+=w*s
    missing=[k for k,v in details.items() if v is None]
    status='blocked' if candidate['blocked'] else 'indeterminate' if set(critical)&set(missing) else 'scored'
    return dict(status=status, score=points/observed if observed else None, coverage=observed/total, conservative=points/total, missing=missing, criteria=details)

def solve(s):
    if len(s['candidates'])>18: raise ValueError('demo limit: 18 candidates')
    candidates=s['candidates']; ids=[p['id'] for p in candidates]
    if len(ids)!=len(set(ids)): raise ValueError('duplicate ids')
    budgets=s['budgets']; keys=('area','cost','water')
    if set(budgets)!=set(keys) or not all(finite(v) and v>=0 for v in budgets.values()): raise ValueError('invalid budgets')
    if not all(finite(s[k]) and 0<=s[k]<=1 for k in ('min_score','min_coverage')): raise ValueError('invalid thresholds')
    for p in candidates:
        if p['synthetic'] is not True: raise ValueError('synthetic only')
        if not all(finite(p[k]) and p[k]>=0 for k in keys): raise ValueError('invalid candidate resources')
    for pair in s['conflicts']:
        if len(pair)!=2 or len(set(pair))!=2 or not set(pair)<=set(ids): raise ValueError('invalid conflict')
    scores={p['id']: suitability(p,s['site'],s['weights'],s['margins'],s['critical']) for p in candidates}
    eligible=sorted([p for p in candidates if scores[p['id']]['status']=='scored' and scores[p['id']]['score'] is not None and scores[p['id']]['score']>=s['min_score'] and scores[p['id']]['coverage']>=s['min_coverage']],key=lambda p:p['id'])
    best=None; feasible=0
    for n in range(1,len(eligible)+1):
        for subset in itertools.combinations(eligible,n):
            selected=tuple(p['id'] for p in subset); chosen=set(selected)
            if any(set(pair)<=chosen for pair in s['conflicts']): continue
            roles=set().union(*(set(p['roles']) for p in subset))
            if not set(s['required_roles'])<=roles: continue
            totals={k:sum(p[k] for p in subset) for k in keys}
            if any(totals[k]>budgets[k]+1e-9 for k in keys): continue
            feasible+=1
            # Minimise normalized resource cost; penalise low suitability, then lexicographic IDs.
            objective=sum(totals[k]/budgets[k] if budgets[k] else 0 for k in keys)+sum(1-scores[i]['conservative'] for i in selected)
            rank=(round(objective,12),selected)
            if best is None or rank<best[0]: best=(rank,dict(selected=list(selected),roles=sorted(roles),totals=totals,objective=objective))
    return dict(engine=VERSION, version=s['version'], scenario_hash=hashlib.sha256(json.dumps(s,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest(), status='optimal_demo' if best else 'infeasible_demo', feasible_count=feasible, result=best[1] if best else None, scores=scores, limitations=['synthetic data','additive area; no spatial placement guarantee','objective and thresholds not agronomically validated'])

def fits_circle(x,y,r,width,height,obstacles=(),placed=(),margin=0):
    vals=(x,y,r,width,height,margin)
    if not all(finite(v) for v in vals) or r<0 or width<=0 or height<=0 or margin<0: raise ValueError('invalid geometry')
    if not (r+margin<=x<=width-r-margin and r+margin<=y<=height-r-margin): return False
    for ox,oy,orr in itertools.chain(obstacles,placed):
        if orr<0 or not all(finite(v) for v in (ox,oy,orr)): raise ValueError('invalid circle')
        if math.hypot(x-ox,y-oy)+1e-9<r+orr+margin: return False
    return True

def yield_usable(area, density, productive, edible, losses):
    if not all(finite(v) for v in (area,density,productive,edible,losses)) or min(area,density)<0 or any(not 0<=v<=1 for v in (productive,edible,losses)): raise ValueError('invalid yield input')
    return area*density*productive*edible*(1-losses)

def pareto(points):
    """All criteria maximized; negative cost/work for minimization."""
    return [i for i,a in enumerate(points) if not any(j!=i and all(x>=y for x,y in zip(b,a)) and any(x>y for x,y in zip(b,a)) for j,b in enumerate(points))]

if __name__=='__main__':
    p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('scenario.json')
    print(json.dumps(solve(json.loads(p.read_text())),indent=2,ensure_ascii=False))
