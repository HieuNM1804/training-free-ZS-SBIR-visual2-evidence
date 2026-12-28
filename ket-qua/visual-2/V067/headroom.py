from pathlib import Path
import numpy as np,csv,json,hashlib
root=Path(__file__).resolve().parent;rows=[]
for i,k in [(1,0),(2,2)]:
 f=max((root/'full2'/f'split{i}').glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  a=z['metrics'][:,:,k].astype('d')*100; y=z['label'];m=z['modes'].tolist();rank=z['source_rank']
 assert a.shape==([14179,12694][i-1],28) and m[13:15]==['QprojSR','QprojSham']
 n=np.bincount(y);C=len(n);w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)
 hard=a.max(1)<50;src=rank.min(1)<=200
 for j in (1,13,14):
  x=a[:,j];lost=np.bincount(y,100-x);deficit=80-x.mean()
  for tag,mask in [('hard',hard),('hard_source',hard&src),('hard_no_source',hard&~src),('other',~hard)]:
   missing=np.bincount(y,(100-x)*mask);ci=np.quantile((w@missing)/(w@lost),[.025,.975]);peak=x.mean()+missing.sum()/len(y)
   row=[i,m[j],tag,len(x),mask.sum(),x.mean(),x[mask].mean(),x[~mask].mean(),100*missing.sum()/lost.sum(),*list(100*ci),peak,deficit/mask.mean(),(80-x[~mask].sum()/len(y))/mask.mean()];rows.append(row)
   if j==13:print(i,tag,*np.round(row[3:],3))
with (root/'headroom.csv').open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f);w.writerow('split method cohort n count baseline inside outside lost_pct lo95 hi95 perfect_inside needed_delta needed_mean'.split());w.writerows(rows)
