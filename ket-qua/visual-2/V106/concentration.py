from pathlib import Path
import json,csv,hashlib,numpy as np
d=Path(__file__).resolve().parent
rows=[]
for i,n in [(1,300),(2,252)]:
 f=d/f'pilot1/split{i}/{n:05}.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  y=z['label'];g=z['photo_labels'];v=z['positive_ranks'];src=z['src'];k=len(np.unique(y));assert (np.bincount(y)==12).all()
  assert list(z['modes'][[17,22,7]])==['QprojSR','V104','B']
 M=np.zeros((len(g),12),bool);loss=M.astype(float)
 for j in range(n):
  pos=np.flatnonzero(g==y[j]);t=np.sum(y[:j]==y[j]);rr=v[j,:3,:len(pos)].astype(float);a=rr[0]
  M[pos,t]=(rr>1000).all(0)&(pos!=src[j]);loss[pos,t]=(a-a.argsort().argsort()-1)/a/len(pos)*M[pos,t]
 C=M.sum(1);print(i,np.bincount(C),C.sum());W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 def stat(tag,u,b):
  a=np.bincount(g,weights=u);c=np.bincount(g,weights=b);l=100*(a.sum()-a)/(c.sum()-c)
  rec=[i,tag,a.sum(),c.sum(),100*a.sum()/c.sum(),*np.quantile(100*(W@a)/(W@c),[.025,.975]),l.min(),l.max()];rows.append(rec);print(tag,*np.round(rec[2:],4))
 for h in [6,12]:
  stat(f'photos_{h}',C>=h,np.ones_like(C));stat(f'errors_{h}',C*(C>=h),C);stat(f'loss_{h}',loss.sum(1)*(C>=h),loss.sum(1))
 stat('majority_of_other_11',(M&((C[:,None]-M)>=6)).sum(1),C)
with (d/'concentration.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split tag numerator denominator percent lo95 hi95 min_leave max_leave'.split());w.writerows(rows)
