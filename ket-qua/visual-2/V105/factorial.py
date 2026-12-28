from pathlib import Path
import json,csv,hashlib,numpy as np
d=Path(__file__).resolve().parent
rows=[]
for i,n in [(1,300),(2,252)]:
 f=d/f'pilot1/split{i}/{n:05}.npz'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  y=z['label'];x=z['metrics'][:,:,2*i-2].astype(float)*100;m=list(z['modes'])
  np.testing.assert_array_equal(z['metrics'][:,7],z['metrics'][:,8]);c=np.bincount(y);k=len(c);assert (c==12).all()
  a,b,g,h=[x[:,m.index(name)] for name in ['QprojSR','B','Equal','FullKey']]
  U=(g-a+h-b)/2;V=(b-a+h-g)/2;I=h-b-g+a
  np.testing.assert_allclose(U+V,h-a,atol=1e-10)
  W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
  for tag,v in [('mean',U),('spatial',V),('interaction',I),('spatial_minus_mean',V-U),('mean_only',g-a),('full',h-a),('spatial_given_mean',h-g),('mean_given_spatial',h-b)]:
   t=np.bincount(y,weights=v);loo=(t.sum()-t)/(n-c);row=[i,tag,v.mean(),*np.quantile(W@t/(W@c),[.025,.975]),int((t>0).sum()),loo.min(),loo.max()];rows.append(row);print(i,tag,*np.round(row[2:],4))
with (d/'factorial.csv').open('w',newline='') as out:
 w=csv.writer(out);w.writerow('split effect delta lo95 hi95 wins min_leave max_leave'.split());w.writerows(rows)
