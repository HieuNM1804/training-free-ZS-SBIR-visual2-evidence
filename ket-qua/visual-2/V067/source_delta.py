"""Sketchy V067 full2. Post-hoc decomposition only. Never use source identity in scoring."""
from pathlib import Path as P
import numpy as np,hashlib,json,csv
r=P(__file__).resolve().parent
rows=[]
for i in (1,2):
 p=max((r/'full2'/f'split{i}').glob('*.npz'))
 assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
 with np.load(p,allow_pickle=False) as z:
  y=z['label'];n=np.bincount(y);c=len(n);assert len(y)==(14179,12694)[i-1]
  w=np.random.default_rng(42).multinomial(c,[1/c]*c,size=10000)*n;w=w/w.sum(1,keepdims=True)
  m=list(z['modes']);scores=z['metrics'].astype(float);loss=z['loss_src'];deep=z['loss_deep']
  for a,b in [('FP','NP'),('FP','AR'),('NP','AR'),('QprojSR','FP')]:
   x,h=m.index(a),m.index(b)
   def delta(u,v):
    edges=z['edges'].tolist();sign=1
    if [u,v] not in edges:u,v,sign=v,u,-1
    mv=z['move'][:,edges.index([u,v])].astype(int)
    return sign*np.stack([mv[:,0]-mv[:,1],mv[:,4]-mv[:,5]])
   # Net counts telescope via NP. Individual insertions and deletions do not.
   if (a,b)==('FP','AR'):other,src=delta(x,m.index('NP'))+delta(m.index('NP'),h)
   else:other,src=delta(x,h)
   cnt=other+src
   np.testing.assert_allclose(cnt,200*(scores[:,x,3]-scores[:,h,3]),atol=.0001,rtol=0)
   all_ap=100*(scores[:,x,0]-scores[:,h,0]);direct=100*(loss[:,h]-loss[:,x]);tail=100*(deep[:,h]-deep[:,x])
   for tag,d in [('source_hits',src),('other_hits',other),('total_hits',cnt),('APall',all_ap),('source_APall',direct),('other_APall',all_ap-direct),('gt1000_APall',tail),('AP200',100*(scores[:,x,2]-scores[:,h,2]))]:
    t=np.bincount(y,weights=d);leave=(t.sum()-t)/(len(y)-n)
    row=[i,a,b,tag,d.sum(),d.mean(),*np.quantile(w@(t/n),[.025,.975]),(t>0).sum(),leave.min(),leave.max()];rows.append(row)
    if (a,b)==('FP','NP'):print(i,tag,*np.round(row[4:],6))
with (r/'source_delta.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split new old quantity sum mean lo95 hi95 wins min_leave max_leave'.split());w.writerows(rows)
