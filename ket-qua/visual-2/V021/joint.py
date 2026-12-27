from pathlib import Path as P
import numpy as np,json,csv,hashlib
r=P(__file__).resolve().parents[1];out=[]
for i in [1,2]:
 xs=[];ys=[];ids=set()
 for n in range(16,22):
  d=r/f'V0{n}/pilot1/split{i}';f=max(d.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];z=np.load(f);m=list(z['modes']);jj=[m.index(k) for k in ['B' if n==16 else 'V016','CLIP','FP','P01','Psham','SR']];assert ids.isdisjoint(z['path']);ids.update(z['path']);xs.append(z['metrics'][:,jj,2*i-2].astype(float)*100);ys.extend(z['label'])
 x=np.vstack(xs);y=np.array(ys);c=np.bincount(y);assert np.all(c==72);C=len(c);b=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)
 for j,name in enumerate(['V016','CLIP','FP','P01','Psham','SR']):
  z=x[:,0]-x[:,j] if j else x[:,0];t=np.bincount(y,z);lo,hi=np.quantile((b@t)/(b@c),[.025,.975]);loo=(t.sum()-t)/(len(y)-c);row=[i,len(y),name,x[:,j].mean(),z.mean(),lo,hi,(t>0).sum(),loo.min(),loo.max()];print(*row);out.append(row)
with (r/'V021/joint.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('split N ref ref_mean score_or_delta lo hi wins loo_min loo_max'.split());w.writerows(out)
