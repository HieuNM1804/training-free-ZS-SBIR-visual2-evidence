from pathlib import Path
import numpy as np, csv, hashlib, json
r=Path(__file__).resolve().parent
out=[]
for i,n in [(1,300),(2,252)]:
 p=r/f'pilot1/split{i}/00{n}.npz'
 assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
 with np.load(p,allow_pickle=False) as z:
  x=z['angles'].astype(float); y=z['label']; m=z['metrics'][:,17,2*i-2].astype(float)
 assert x.shape==(n,22,3,3) and np.array_equal(x[:,1:,:,0],x[:,:-1,:,1]) and np.isfinite(x).all()
 assert x.min()>=0 and x.max()<np.pi and (x[...,2]>=x[...,0]-x[...,1]-2e-6).all()
 ids=np.unique(y); k=len(ids); counts=np.array([(y==j).sum() for j in ids]);assert np.all(counts==12)
 W=np.random.default_rng(42).multinomial(k,np.ones(k)/k,10000)/k
 a,b,c=np.moveaxis(x,-1,0); gap=c[:,:,0]-c[:,:,1]; signed=(a-b)[:,:,0]-(a-b)[:,:,1]
 cols=['edge_before','edge_after','edge_contraction','shuffle_contraction','all_contraction','excess','net_excess']
 for name,v in zip(cols,[a[:,:,0],b[:,:,0],c[:,:,0],c[:,:,1],c[:,:,2],gap,signed]):
  block=np.stack([v[y==j].mean(0) for j in ids]); stats=W@block; leave=(block.sum(0)-block)/(k-1)
  for h in range(22):
   step='AM'[h%2]+str(h//2+1); row=[i,step,name,v[:,h].mean(),*np.quantile(stats[:,h],[.025,.975]),int((block[:,h]>0).sum()),leave[:,h].min(),leave[:,h].max()];out.append(row)
   if name=='excess' and (h in [18,19,20,21] or h==gap.mean(0).argmax() or h==gap.mean(0).argmin()):print(i,step,'positive vs shuffle, signed vs shuffle, positive, signed, r_AP',np.round([*row[3:6],signed[:,h].mean(),c[:,h,0].mean(),(a-b)[:,h,0].mean(),np.corrcoef(m,v[:,h])[0,1]],6))
with (r/'profile.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split step statistic radians lo hi classes_pos loo_min loo_max'.split());w.writerows(out)
