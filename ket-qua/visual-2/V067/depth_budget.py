"""Ext-1 AP loss accounting, labels only after scoring. No re-ranking or model selection."""
import csv,hashlib,json,numpy as np
from pathlib import Path
root=Path(__file__).resolve().parent
f=root/'full2/split1/14179.npz'
assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
with np.load(f,allow_pickle=False) as z:
 y=z['label'];m=list(z['modes']);scores=z['metrics'][:,:,0].astype(float)*100;deep=z['loss_deep'].astype(float)*100
c=np.bincount(y);k=len(c);n=len(y);assert (n,k,len(m))==(14179,25,28)
front=100-scores-deep
assert (front>=-1e-4).all() and (deep>=0).all()
W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
def stats(v):
 t=np.bincount(y,weights=v);leave=(t.sum()-t)/(n-c)
 return [v.mean(),*np.quantile((W@t)/(W@c),[.025,.975]),leave.min(),leave.max(),(leave<80).sum(),(v<80).sum()]
rows=[]
for name in ['FP','QprojSR','QprojSham']:
 j=m.index(name);a=front[:,j];b=deep[:,j];x=scores[:,j];gap=80-x.mean()
 print(name,'AP,front loss,deep loss,gap,required fraction of deep alone',np.round([x.mean(),a.mean(),b.mean(),gap,gap/b.mean()],5))
 # Swap only a part of the loss for a minimum over 28 rows. This is bookkeeping, not a feasible ranking.
 for tag,v in [('observed',x),('perfect_front',100-b),('best_front',100-b-front.min(1)),('best_deep',100-a-deep.min(1)),('best_both_separately',100-front.min(1)-deep.min(1)),('best_single_row_per_sketch',scores.max(1))]:
  w=stats(v);rows.append([name,tag,*w]);print(tag,np.round(w,4))
with (root/'depth_budget.csv').open('w',newline='') as out:
 w=csv.writer(out);w.writerow('baseline scenario ap_all lo95 hi95 loo_min loo_max loo_under80 sketches_under80'.split());w.writerows(rows)
