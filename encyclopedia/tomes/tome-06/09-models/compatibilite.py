"""Prototype explicable, sans prédiction de rendement. Python 3, bibliothèque standard."""
from math import hypot, isfinite

def score(weights, utilities, filters):
    """weights: dict critère->poids non négatif; utilities: 0..1 ou None.
    filters: dict contrainte->True, False ou None; None = en attente.
    Les bornes correspondent aux critères inconnus, pas à un IC statistique.
    """
    if set(weights)!=set(utilities) or any(not isfinite(w) or w<0 for w in weights.values()) or sum(weights.values())<=0:
        raise ValueError('Poids ou clés invalides')
    if any(v is not None and (not isfinite(v) or not 0<=v<=1) for v in utilities.values()):
        raise ValueError('Utilité hors intervalle')
    if any(v is not True and v is not False and v is not None for v in filters.values()):
        raise ValueError('Filtre invalide')
    total=sum(weights.values()); known=sum(w for k,w in weights.items() if utilities[k] is not None)
    numerator=sum(w*utilities[k] for k,w in weights.items() if utilities[k] is not None)
    failed=[k for k,v in filters.items() if v is False]; pending=[k for k,v in filters.items() if v is None]
    return dict(status='exclu' if failed else 'en_attente' if pending else 'admissible_selon_filtres_fournis',failed=failed,pending=pending,coverage=known/total,known_score=numerator/known if known else None,lower=numerator/total,upper=min(1,(numerator+total-known)/total))

def crown_gap(x1,y1,r1,x2,y2,r2):
    if r1<0 or r2<0: raise ValueError('Rayon négatif')
    return hypot(x1-x2,y1-y2)-r1-r2

def phenology_overlap(a,b):
    """Ensembles de jours observés, pas de test de compatibilité génétique."""
    if a is None or b is None: return None
    a=set(a); b=set(b)
    return len(a&b)/len(a|b) if a|b else None

def robust_compare(a,b):
    if a['status']!='admissible_selon_filtres_fournis' or b['status']!='admissible_selon_filtres_fournis': return 'filtres_non_satisfaits'
    if a['lower']>b['upper']: return 'A'
    if b['lower']>a['upper']: return 'B'
    return 'indetermine'

if __name__=='__main__':
    import json
    w=dict(lumiere=.25,eau=.25,sol=.2,production=.2,travail=.1)
    a=score(w,dict(lumiere=.8,eau=.6,sol=.9,production=.9,travail=None),{'pollinisation':True,'reglementation':True})
    b=score(w,dict(lumiere=.7,eau=.8,sol=.7,production=.6,travail=.8),{'pollinisation':True,'reglementation':True})
    print(json.dumps({'A':a,'B':b,'comparaison':robust_compare(a,b)},ensure_ascii=False,indent=2))
