from pathlib import Path
import numpy as np, csv, hashlib, json
r=Path(__file__).resolve().parent
out=[]
for i,n in [(1,300),(2,252)]:
 p=r/f'pilot1/split{i}/00{n}.npz'
 assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
 with np.load(p,allow_pickle=False) as z:
  x=z['angles'].astype(float); y=z['label']; m=z['metrics'][:,17,2*i-2].astype(float)
 assert x.shape==(n,22,3,3) and np.array_equal(x[:,1:,0,0],x[:,:-1,0,1]) and np.isfinite(x).all()
 a,b,c,u,v,dist,cover,near,far=x.reshape(n,22,9).transpose(2,0,1)
 np.testing.assert_allclose(a-b,c,atol=1e-6); assert np.all((cover>=0)&(cover<=1))
 ids=np.unique(y); k=len(ids);assert np.all(np.bincount(y)==12)
 W=np.random.default_rng(42).multinomial(k,np.ones(k)/k,10000)/k
 for name,values,wt in [('gap',c-u+v,np.ones_like(c)),('tight_gap',near-far,cover),('coverage',cover,np.ones_like(c)),('mismatch',dist,np.ones_like(c)),('edge',c,np.ones_like(c)),('far',u-v,np.ones_like(c))]:
  num,den=[np.stack([t[y==j].sum(0) for j in ids]) for t in (values,wt)];assert den.min()>0
  boot=(W@num)/(W@den); leave=(num.sum(0)-num)/(den.sum(0)-den)
  for h in range(22):
   step='AM'[h%2]+str(h//2+1); row=[i,step,name,values[:,h].sum()/wt[:,h].sum(),*np.quantile(boot[:,h],[.025,.975]),int((num[:,h]>0).sum()),leave[:,h].min(),leave[:,h].max()];out.append(row)
   if h in (18,19):print(i,step,name,[round(float(q),6) for q in row[3:]])
with (r/'matched.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split step statistic estimate lo hi classes_pos loo_min loo_max'.split());w.writerows(out)
