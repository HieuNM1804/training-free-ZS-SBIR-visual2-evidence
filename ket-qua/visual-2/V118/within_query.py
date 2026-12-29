from pathlib import Path
import csv,hashlib,json,numpy as np
r=Path(__file__).resolve().parent;rows=[]
for split,n in [(1,300),(2,252)]:
 f=r/f'pilot1/split{split}/{n:05}.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 a=np.load(f,allow_pickle=False);y=a['label'];m=a['matched'];k=len(set(y));W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 for rule in ['same_negatives','same_negatives_adjacent']:
  pairs=[]
  for z,x in enumerate(m):
   x=x[x[:,3]>0];x=x[np.argsort(x[:,0])];stayed=(x[:,1]>200)&(x[:,1]<=1000)
   for t in x[x[:,1]>1000]:
    keep=stayed&(x[:,3]==t[3]);l=x[keep&(x[:,0]<t[0])];g=x[keep&(x[:,0]>t[0])]
    if not(len(l) and len(g)):continue
    lo,hi=l[-1],g[0];a1=t[0]-lo[0];a2=hi[0]-t[0]
    if rule.endswith('adjacent') and max(a1,a2)>1:continue
    z0=(a2*lo+a1*hi)/(a1+a2);np.testing.assert_allclose(z0[[0,3]],t[[0,3]])
    pairs.append([z,y[z],a1+a2,*(t-z0),float(t[2]>1000)-(a2*(lo[2]>1000)+a1*(hi[2]>1000))/(a1+a2)])
  if not pairs:print('no cases',split,rule);continue
  b=np.asarray(pairs);den=np.bincount(b[:,1].astype(int),minlength=k);ok=(W@den)>0;print('matched',split,rule,len(b),len(set(b[:,0])),sum(den>0),sum(ok))
  for j,name in [(2,'span'),(7,'before'),(8,'delta117'),(9,'delta118'),(5,'rank118'),(10,'fell118')]:
   t=np.bincount(b[:,1].astype(int),weights=b[:,j],minlength=k);loo=(t.sum()-t)/(len(b)-den);q=[t.sum()/len(b),*np.quantile((W[ok]@t)/(W[ok]@den),[.025,.975]),min(loo),max(loo)];rows.append([split,rule,name,len(b),len(set(b[:,0])),sum(den>0),sum(ok),*q]);print(name,np.round(q,6))
with (r/'within_query.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split rule metric n queries classes boot delta lo hi leave_min leave_max'.split());w.writerows(rows)
