from pathlib import Path
import json,hashlib,numpy as np,csv
d=Path(__file__).resolve().parent
rows=[]
for i,n in [(1,300),(2,252)]:
 def data(j):
  f=d.parent/f'V{j}/pilot1/split{i}/{n:05}.npz'
  assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  with np.load(f,allow_pickle=False) as z:return dict(z)
 a,b=data(110),data(109)
 for key in ('modes','index','src','label','photo_labels'):
  np.testing.assert_array_equal(a[key],b[key])
 np.testing.assert_array_equal(a['shifts'][0],b['shifts'])
 g=a['photo_labels'].astype(int);y=a['label'];k=len(set(y));assert (np.bincount(y)==12).all()
 good=-a['shifts'][:,0]/12;bad=-a['shifts'][:,1:].sum(1)/(n-12)
 eligible=~np.isin(np.arange(len(g)),a['src'])
 W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 sd=np.stack([bad[:,eligible&(g==h)].std(1) for h in range(k)])
 margin=np.stack([(good-bad)[:,eligible&(g==h)].mean(1) for h in range(k)])
 for j,name in enumerate(['SR','B','Null','Angle','Reverse']):
  for tag,t in [('sd',sd[:,j]),('drop_25',.75*sd[:,0]-sd[:,j]),('margin',margin[:,j]),('keep_90',margin[:,j]-.9*margin[:,0])]:
   loo=(t.sum()-t)/(k-1);rec=[i,name,tag,t.mean(),*np.quantile(W@t/k,[.025,.975]),(t>0).sum(),min(loo),max(loo)];rows.append(rec);print(i,name,tag,np.round(rec[3:],7))
with (d/'axis_effect.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split path measure mean lo95 hi95 wins min_leave max_leave'.split());w.writerows(rows)
