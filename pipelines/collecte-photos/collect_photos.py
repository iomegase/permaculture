#!/usr/bin/env python3
"""Import photo metadata by exact scientific name. Python 3.10+, standard library only."""
import argparse, csv, json, os, re, time, urllib.parse, urllib.request, urllib.error, hashlib
from pathlib import Path
from datetime import datetime, timezone

INAT='https://api.inaturalist.org/v1'
GBIF='https://api.gbif.org/v1'
LAST=0.0
FIELDS=['id','scientific_name','status','provider','matched_name','matched_id','image_url','source_url','license','attribution','local_path','error']

def norm(x):
    return ' '.join((x or '').replace('×',' x ').casefold().split())

def request(url, params=None, binary=False):
    global LAST
    if params: url += '?' + urllib.parse.urlencode(params)
    for i in range(4):
        time.sleep(max(0,1.1-(time.monotonic()-LAST))); LAST=time.monotonic()
        req=urllib.request.Request(url,headers={'User-Agent':'PermacultureCatalogue/1.0 (botanical photo index; contact: local operator)','Accept':'image/*' if binary else 'application/json'})
        try:
            with urllib.request.urlopen(req,timeout=25) as res:
                if binary:
                    mime=res.headers.get_content_type()
                    if mime not in ('image/jpeg','image/png','image/webp','image/gif'): raise ValueError('Not a supported image: '+mime)
                    data=res.read(20*1024*1024+1)
                    if len(data)>20*1024*1024 or not data: raise ValueError('Image empty or >20 MB')
                    return data,mime
                return json.load(res)
        except urllib.error.HTTPError as e:
            if e.code not in (429,500,502,503,504) or i==3: raise
            retry=e.headers.get('Retry-After',''); time.sleep(max(2**i,int(retry) if retry.isdigit() else 0))
        except (urllib.error.URLError,TimeoutError):
            if i==3: raise
            time.sleep(2**i)

def photo_inat(row):
    name=row['scientific_name']; ranks={'binomial_label':{'species'},'infraspecific_label':{'subspecies','variety','form'},'hybrid_label':{'hybrid','species'}}.get(row['name_rank_label'],set())
    taxa=request(INAT+'/taxa',{'q':name,'per_page':30}).get('results',[])
    exact=[t for t in taxa if norm(t.get('name'))==norm(name) and t.get('rank') in ranks and t.get('is_active',True) and t.get('iconic_taxon_name')==row['kingdom']]
    if len(exact)!=1: return None
    t=exact[0]; p=t.get('default_photo') or {}; url=p.get('medium_url') or p.get('url')
    if not url: return None
    return {'status':'photo_found','provider':'iNaturalist','matched_name':t['name'],'matched_id':str(t['id']),'image_url':url,'source_url':f'https://www.inaturalist.org/taxa/{t["id"]}','license':p.get('license_code'),'attribution':p.get('attribution')}

def photo_gbif(row):
    if row['name_rank_label']!='binomial_label': return None
    name=row['scientific_name']; m=request(GBIF+'/species/match',{'name':name,'kingdom':row['kingdom'],'rank':'SPECIES','strict':'true'})
    if m.get('matchType')!='EXACT' or m.get('rank')!='SPECIES' or m.get('status')!='ACCEPTED' or m.get('kingdom')!=row['kingdom'] or norm(m.get('canonicalName'))!=norm(name) or not m.get('usageKey'): return None
    key=m['usageKey']
    obs=request(GBIF+'/occurrence/search',{'taxonKey':key,'mediaType':'StillImage','basisOfRecord':'HUMAN_OBSERVATION','limit':30}).get('results',[])
    for o in obs:
        if o.get('taxonKey')!=key or o.get('taxonRank')!='SPECIES': continue
        for p in o.get('media',[]):
            if p.get('type')!='StillImage' or not str(p.get('identifier','')).startswith('https://'): continue
            return {'status':'photo_found','provider':'GBIF','matched_name':m['canonicalName'],'matched_id':str(key),'image_url':p['identifier'],'source_url':f'https://www.gbif.org/occurrence/{o["key"]}','license':p.get('license'),'attribution':p.get('creator') or p.get('rightsHolder')}
    return None

def resolve(row):
    base={'id':row['id'],'scientific_name':row['scientific_name']}
    if row['name_rank_label'] in ('aggregate','section'):
        return dict(base,status='manual_group_review')
    found=photo_inat(row) or photo_gbif(row)
    return dict(base,**(found or {'status':'no_exact_photo_found'}))

def download(row,root):
    if not str(row.get('image_url','')).startswith('https://'): raise ValueError('HTTPS image URL required')
    data,mime=request(row['image_url'],binary=True)
    ext={'image/jpeg':'.jpg','image/png':'.png','image/webp':'.webp','image/gif':'.gif'}[mime]
    if not re.fullmatch(r'[A-Za-z0-9_-]+',row['id']): raise ValueError('Invalid id')
    file=root/'photos'/(row['id']+ext); file.parent.mkdir(exist_ok=True,parents=True)
    tmp=file.with_suffix('.tmp'); tmp.write_bytes(data); tmp.replace(file)
    row.update(local_path=str(file.relative_to(root)),sha256=hashlib.sha256(data).hexdigest())

def export(rows,results,root):
    records=[results.get(r['id'],{'id':r['id'],'scientific_name':r['scientific_name'],'status':'pending'}) for r in rows]
    def jwrite(path,data):
        tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8');tmp.replace(path)
    jwrite(root/'photos.json',records)
    jwrite(root/'catalogue-enrichi.json',[dict(r,photo=results.get(r['id'])) for r in rows])
    with (root/'photos.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,FIELDS,extrasaction='ignore');w.writeheader();w.writerows(records)
    return records

def main():
    p=argparse.ArgumentParser();p.add_argument('--catalogue',type=Path,default=Path(__file__).with_name('catalogue.json'));p.add_argument('--out',type=Path,default=Path('resultats-photos'));p.add_argument('--download',action='store_true');p.add_argument('--limit',type=int);p.add_argument('--retry-missing',action='store_true');a=p.parse_args()
    rows=json.loads(a.catalogue.read_text(encoding='utf-8'));a.out.mkdir(parents=True,exist_ok=True)
    cp=a.out/'checkpoint.jsonl'; results={}
    if cp.exists():
        for l in cp.read_text(encoding='utf-8').splitlines():
            try:r=json.loads(l);results[r['id']]=r
            except (ValueError,KeyError):continue
    n=0
    try:
        with cp.open('a',encoding='utf-8') as f:
            for row in rows:
                old=results.get(row['id'],{}); status=old.get('status');same=old.get('scientific_name')==row['scientific_name']
                if same and status=='manual_group_review':continue
                if same and status=='no_exact_photo_found' and not a.retry_missing:continue
                if same and status=='photo_found' and (not a.download or (old.get('local_path') and (a.out/old['local_path']).is_file())):continue
                if a.limit is not None and n>=a.limit:break
                n+=1
                try:
                    r=dict(old) if same and status=='photo_found' else resolve(row)
                    if a.download and r['status']=='photo_found':
                        try:download(r,a.out);r.pop('error',None)
                        except Exception as e:r['error']=str(e)
                except Exception as e:r={'id':row['id'],'scientific_name':row['scientific_name'],'status':'api_error','error':str(e)}
                r['checked_at']=datetime.now(timezone.utc).isoformat();results[row['id']]=r;f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush();print(n,row['scientific_name'],r['status'],flush=True)
                # Avoid thousands of repeated requests if the network is unavailable.
                if n>=3 and all(x.get('status')=='api_error' for x in list(results.values())[-3:]): print('Three consecutive API failures; stopping. Resume by rerunning.');break
    finally:
        records=export(rows,results,a.out)
        from collections import Counter
        print(dict(Counter(r['status'] for r in records)))

if __name__=='__main__':main()
