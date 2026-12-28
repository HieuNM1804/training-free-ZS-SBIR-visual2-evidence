from pathlib import Path
import csv,hashlib,json,numpy as np
d=Path(__file__).resolve().parent
rows=[]
for i,n in [(1,300),(2,252)]:
 f=d/f'pilot1/split{i}/{n:05}.npz'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  y=z['label'];a=z['metrics'].astype(float)*100;m=z['modes'].tolist()
  C=np.bincount(y);k=len(C);assert np.all(C==12)
  W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
  for j,name in enumerate(['APall','P100','AP200','P200','loss_after1000']):
   x=a[:,:,j] if j<4 else 100*z['late'].astype(float)
   b,p,q,s,rev,ang=[x[:,m.index(key)] for key in ['B','P','Q','QprojSR','Reverse','Angle']]
   np.testing.assert_allclose(b-s,(b-p)+(p-s),atol=1e-9)
   for tag,u in [('P-SR',p-s),('B-P',b-p),('B-SR',b-s),('Q-SR',q-s),('B-Reverse',b-rev),('B-Angle',b-ang)]:
    t=np.bincount(y,weights=u);leave=(t.sum()-t)/(n-C)
    row=[i,name,tag,u.mean(),*np.quantile((W@t)/(W@C),[.025,.975]),(t>0).sum(),leave.min(),leave.max(),abs(u).max()];rows.append(row)
    if name in ['APall','AP200'] and tag in ('B-SR','P-SR','B-P','Q-SR'):print(i,name,tag,np.round(row[3:],5))
with (d/'decompose.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split metric contrast mean lo95 hi95 class_positive leave_min leave_max max_abs'.split());w.writerows(rows)
