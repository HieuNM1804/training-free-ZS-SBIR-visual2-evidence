"""Post hoc, label-based diagnostic. No scores are used for inference."""
from pathlib import Path
import csv,json,hashlib
import numpy as np
root=Path(__file__).resolve().parent
rows=[]
for split,metric in [(1,'ap_all'),(2,'ap200')]:
 d=root/'full2'/f'split{split}'
 f=max(d.glob('*.npz'))
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  y=z['label'];a=z['metrics'][:,:,2*split-2].astype(float)*100
  assert a.shape==([14179,12694][split-1],28) and z['modes'].tolist()[15:18]==['AR','FAR','NP']
 n=np.bincount(y);C=len(n);old=a[:,:15].max(1);new=a.max(1);delta=new-old
 w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)*n
 ci=np.quantile(w@(np.bincount(y,delta)/n)/w.sum(1),[.025,.975])
 rows.append([split,metric,len(y),old.mean(),new.mean(),delta.mean(),*ci,sum(old<50),sum((old<50)&(new>=50))])
with (root/'oracle.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f);w.writerow('split metric n oracle15 oracle28 delta lo95 hi95 below50_before crossed50'.split());w.writerows(rows)
print(rows)
