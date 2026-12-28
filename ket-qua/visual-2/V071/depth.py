from pathlib import Path
import csv, numpy as np, hashlib, json
root=Path(__file__).resolve().parent
rows=[]
for i in (1,2):
 d=root/'pilot1'/f'split{i}'
 f=max(d.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  x=z['vs_strong'];y=z['label'];a=z['metrics'].astype(float)
  assert z['modes'][17]=='QprojSR' and z['modes'][7]=='B'
  np.testing.assert_allclose(x[...,3].sum((1,2,3)),a[:,7,0]-a[:,17,0],atol=1e-6)
 n=np.bincount(y);c=len(n);b=np.random.default_rng(42).multinomial(c,[1/c]*c,10000)*n;b=b/b.sum(1,keepdims=True)
 for group in (0,1):
  for j,h in enumerate(['1-200','201-1000','>1000']):
   for k,g in enumerate(['1-200','201-1000','>1000']):
    cell=x[:,group,j,k];ap=cell[:,3]*100;mu=np.bincount(y,ap)/n
    rows.append([i,group,h,g,*cell[:,[0,6,7]].sum(0).astype('int64'),ap.mean(),*np.quantile(b@mu,[.025,.975])])
with (root/'depth.csv').open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f);w.writerow('split source rank_QprojSR rank_B count fixed broken APall_delta low high'.split());w.writerows(rows)
