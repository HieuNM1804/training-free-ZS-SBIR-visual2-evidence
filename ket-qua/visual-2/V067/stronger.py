from pathlib import Path
import numpy as np,csv,json,hashlib
p=Path(__file__).resolve().parent
out=[]
for i,N in enumerate([14179,12694],1):
 f=p/'full2'/f'split{i}'/f'{N}.npz'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  m=list(z['modes']); y=z['label']; a=z['metrics'][:,:,2*i-2].astype(float)*100
 n=np.bincount(y); k=len(n); assert len(y)==N and k==[25,21][i-1] and len(m)==28
 print(i,[(m[j],round(a[:,j].mean(),4)) for j in a.mean(0).argsort()[:-7:-1]])
 b=np.random.default_rng(42).multinomial(k,[1/k]*k,size=10000)*n
 for u,v in [('FP','QprojSR'),('FP','QprojSham'),('FP','NP'),('QprojSR','QprojSham')]:
  h=a[:,m.index(u)]-a[:,m.index(v)]; t=np.bincount(y,weights=h); leave=(h.sum()-t)/(N-n)
  lo,hi=np.quantile((b@(t/n))/b.sum(1),[.025,.975]);row=[i,u,v,h.mean(),lo,hi,(t>0).sum(),leave.min(),leave.max()];print(row);out.append(row)
  if v=='NP':assert abs(h.mean()-[5.420164,2.539][i-1])<.001
with (p/'stronger.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split A B A_minus_B lo95 hi95 classes_won loo_min loo_max'.split());w.writerows(out)
