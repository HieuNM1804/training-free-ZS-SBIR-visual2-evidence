from pathlib import Path as P
import numpy as np,csv,json,hashlib
r=P(__file__).resolve().parent
rows=[]
for i in (1,2):
 d=r/f'pilot1/split{i}';f=max(d.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];z=np.load(f);labels=z['label'];N=len(labels);C=len(set(labels));c=np.bincount(labels);w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)
 idx=[list(z['modes']).index(x) for x in ['V016','WQ','WP','B']];a,q,p,b=z['metrics'][:,idx,2*i-2].astype(float).T*100
 for key,x in [('interaction',b-q-p+a),('photo_norm',p-q),('second_factor',b-p),('WQ',q-a),('WP',p-a),('B',b-a)]:
  t=np.bincount(labels,x);ci=np.quantile((w@t)/(w@c),[.025,.975]);loo=(t.sum()-t)/(N-c);row=[i,key,x.mean(),*ci,(t>0).sum(),loo.min(),loo.max(),(x>0).sum(),(x<0).sum()];rows.append(row);print(*row)
 for j,k in enumerate(['V016','WQ','WP','B']):
  x=z['margins'][:,idx[j]];y=z['margins'][:,idx[0]];print(i,k,'sampled',int(((y<0)&(x>0)).sum()),int(((y>0)&(x<0)).sum()),float(x[y>0].mean()),float(x[y<0].mean()))
with (r/'paths_test.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('split test delta lo hi classes loo_min loo_max improved harmed'.split());w.writerows(rows)
