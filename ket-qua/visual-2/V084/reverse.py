from pathlib import Path
import numpy as np,hashlib,csv,json
r=Path(__file__).resolve().parent;rows=[]
for i in (1,2):
 p=max((r/f'pilot1/split{i}').glob('*.npz'))
 assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
 with np.load(p,allow_pickle=False) as z:
  y=z['label'];n=np.bincount(y);c=len(n);w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000)*n;w=w/w.sum(1,keepdims=True)
  T=z['top_ids'];g=z['photo_labels'];a=z['metrics'][:,:,2*i-2].astype(float)*100
  assert z['modes'][15]=='Reverse' and T.shape==(len(y),8,200)
  for k,j in [(7,15),(5,1),(2,17)]:np.testing.assert_array_equal((g[T[:,k]]==y[:,None]).sum(1),z['hits'][:,j])
  def record(tag,x):
   t=np.bincount(y,weights=x);l=(t.sum()-t)/(len(y)-n);row=[i,tag,x.sum(),x.mean(),*np.quantile(w@(t/n),[.025,.975]),(t>0).sum(),l.min(),l.max()];rows.append(row);print(i,tag,*np.round(row[2:],5))
  for j in (1,17,18):record('Reverse minus '+z['modes'][j],a[:,15]-a[:,j])
  for k,j in [(5,1),(2,17)]:
   change=[]
   for u,b,h in zip(T,y,z['src']):
    good=lambda x:set(x[(g[x]==b)&(x!=h)])
    new=good(u[7]);old=good(u[k]);change.append([len(new-old),len(old-new)])
   x,v=np.array(change).T
   for tag,zv in [('in',x),('out',v),('net',x-v)]:record(tag+' vs '+z['modes'][j],zv)
with (r/'reverse.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split measure sum mean lo95 hi95 positive_classes min_leave max_leave'.split());w.writerows(rows)
