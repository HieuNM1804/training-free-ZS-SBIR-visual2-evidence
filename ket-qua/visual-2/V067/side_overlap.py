from pathlib import Path
import csv,hashlib,json,numpy as np
r=Path(__file__).resolve().parent;rows=[]
for i in (1,2):
 p=max((r/'full2'/f'split{i}').glob('*.npz'))
 assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
 with np.load(p,allow_pickle=False) as z:
  y=z['label'];n=np.bincount(y);assert len(y)==(14179,12694)[i-1]
  for k in (0,2):
   m={v:np.bincount(y,weights=100*z['metrics'][:,j,k].astype(float))/n for j,v in enumerate(z['modes'])}
   for u,v in [('NP','FP'),('AR','FAR')]:
    a=m[v+'_'+u]-m[u];b=m[u+'_'+v]-m[u];both=m[v]-m[u]
    counts=np.bincount(2*(a>0)+(b>0),minlength=4)
    if u=='NP' and k==2*i-2:assert list(counts)==[[2,4,3,16],[4,3,7,7]][i-1]
    print(i,k,u,counts)
    rows.extend([i,'all' if k==0 else 'at200',u,j,n[j],a[j],b[j],both[j]] for j in range(len(n)))
with (r/'side_overlap.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split metric base class_id N sketch photo both'.split());w.writerows(rows)
