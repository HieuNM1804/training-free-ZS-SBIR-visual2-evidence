# Conservative intersection of FP losses, requiring no ID from the block-1-only mode.
from pathlib import Path
import numpy as np, json,hashlib,csv
root=Path(__file__).resolve().parent;rows=[]
for i in (1,2):
 f=max((root/'pilot1'/f'split{i}').glob('*.npz'))
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  m=list(z['modes']);edges=z['comps'].tolist();g=z['photo_labels'];y=z['label'];v=z['src'];T=z['top_ids']
  assert (g[v]==y).all() and [m[j] for j in [1,7,19]]==['FP','B','Equal']
  def good(x,s,c):return set(x[(x!=s)&(g[x]==c)])
  A=np.array([len(good(t[5],s,c)-good(t[1],s,c)) for t,s,c in zip(T,v,y)])
  # All Equal positives absent from B, allowing even the source as a possible rescue.
  C=z['top_delta'][:,edges.index([19,7]),1].astype(int)
  L=np.maximum(0,A-C);assert A.sum()==(5723,4928)[i-1]
  w=np.random.default_rng(42).multinomial(y.max()+1,[1/(y.max()+1)]*(y.max()+1),size=10000)
  u=np.bincount(y,weights=L);t=np.bincount(y,weights=A);assert (w@t>0).all()
  loo=(L.sum()-u)/(A.sum()-t)
  rows.append([i,L.sum(),A.sum(),L.sum()/A.sum(),*np.quantile((w@u)/(w@t),[.025,.975]),loo.min(),loo.max()]);print(i,*np.round(rows[-1][1:],6))
with (root/'overlap_bound.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split at_least total ratio lo95 hi95 min_leave max_leave'.split());w.writerows(rows)
