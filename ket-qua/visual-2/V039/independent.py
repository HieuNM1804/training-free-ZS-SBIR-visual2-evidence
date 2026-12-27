from pathlib import Path as P
from collections import defaultdict
import hashlib,json,numpy as np,csv
r=P(__file__).resolve().parent
for i in (1,2):
 f=max((r/f'replay1/split{i}').glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];x=np.load(f,allow_pickle=False)
 ref=list(csv.DictReader((r/'risk.csv').open(encoding='utf-8-sig')))
 for j in [7,13,14,16]:
  totals=[defaultdict(lambda:[0,0,0,0]) for _ in range(2)]
  for qi,ids in enumerate(x['top0']):
   bits=x['packed'][qi]
   for rank,key in enumerate(ids):
    if key==x['src'][qi]:continue
    v=(bits[:,int(key)//8]>>(7-int(key)%8))&1
    if v[12]==0:continue
    group=int(sum(int(v[k]) for k in [0,1,2,3,4,5,6,11,17,18,21,22])>6)
    for rec in [totals[0][rank],totals[1][(qi,rank//10)]]:
     rec[group]+=1;rec[group+2]+=int(v[j]==0)
  for key,table in zip(['rank','within10'],totals):
   pairs=[(l/a-u/h,a*h/(a+h)) for a,h,l,u in table.values() if a and h];delta=100*sum(d*w for d,w in pairs)/sum(w for d,w in pairs)
   b=next(k for k in ref if k['mode']==x['modes'][j] and int(k['split'])==i and k['match']==key)
   assert len(pairs)==int(b['strata']) and abs(delta-float(b['delta']))<1e-9
   assert sum(v[2] for v in table.values())==int(b['low_lost']) and sum(v[3] for v in table.values())==int(b['high_lost'])
   print(i,b['mode'],key,len(pairs),round(delta,6))
