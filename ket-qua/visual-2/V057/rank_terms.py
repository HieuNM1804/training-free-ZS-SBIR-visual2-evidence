from pathlib import Path as P
import json,hashlib,csv,numpy as np
d=P(__file__).resolve().parent;rows=[]
for i in [1,2]:
 f=max((d/f'pilot1/split{i}').glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  y=z['label'];m=z['metrics'];a=z['shift'][:,1];C=len(set(y));n=np.bincount(y)
  for key in ['metrics','hits','late','margins','source']:np.testing.assert_array_equal(z[key][:,12],z[key][:,16])
  assert z['modes'][16]=='Identity' and z['modes'][7]=='B' and z['modes'][12]=='V016'
  np.testing.assert_allclose(a[...,4]+a[...,5],a[...,3],atol=1e-12,rtol=0)
  np.testing.assert_allclose(a[...,3].sum((1,2,3)),m[:,7,0]-m[:,12,0],atol=1e-6,rtol=0)
  w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)
  for name,v in [('all',a.sum((1,2,3))),('outside',a[:,0].sum((1,2))),('src',a[:,1].sum((1,2)))]+[(str(j),a[:,:,j].sum((1,2))) for j in range(3)]:
   for col,k in [(3,'delta'),(4,'count'),(5,'rank')]:
    t=np.bincount(y,weights=100*v[:,col]);mu=t.sum()/n.sum();ci=np.quantile(w@t/(w@n),[.025,.975]);jack=(t.sum()-t)/(n.sum()-n)
    rows.append([i,name,k,mu,*ci,int((t>0).sum()),jack.min(),jack.max()])
    if name=='all' or k=='delta':print(i,name,k,*(round(a,6) for a in (mu,*ci)))
with (d/'rank_terms.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('split old_bucket term delta lo hi wins min_leave max_leave'.split());w.writerows(rows)
