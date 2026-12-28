from pathlib import Path
import numpy as np,hashlib,json,csv
d=Path(__file__).resolve().parent;rows=[]
for i,n in [(1,300),(2,252)]:
 def load(j):
  f=d.parent/f'V{j}/pilot1/split{i}/{n:05}.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  with np.load(f,allow_pickle=False) as z:return dict(z)
 a=load(111);y=a['label'];k=len(set(y));assert (np.bincount(y)==12).all()
 for j,h in [(110,7),(104,21),(105,22),(107,23),(108,24)]:
  b=load(j)
  for key in ['index','src','label','path','photo_labels','sample']:np.testing.assert_array_equal(a[key],b[key])
  for key in ['metrics','margins']:np.testing.assert_array_equal(a[key][:,h],b[key][:,7])
  if j==110:np.testing.assert_array_equal(a['base_sha'],b['score_sha'])
 W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 def stat(group,name,u,v):
  x=np.bincount(y,weights=u);z=np.bincount(y,weights=v);loo=100*(x.sum()-x)/(z.sum()-z)
  row=[i,group,name,u.sum(),v.sum(),100*u.sum()/v.sum(),*np.quantile(100*(W@x)/(W@z),[.025,.975]),loo.min(),loo.max()];rows.append(row);print(*row[:3],*np.round(row[3:],5))
 for group,t in [('all',a['joint'].sum(1)),('deep',a['joint'][:,2])]:
  err=t[:,0].sum(1);fix=t[:,0,2];harm=t[:,1,0];print(i,group,'err fix harm tie',err.sum(0),fix.sum(0),harm.sum(0),t[:,0,1,0].sum(),t[:,2,:,0].sum())
  stat(group,'fixed',fix[:,0],err[:,0]);stat(group,'mass',fix[:,1],err[:,1]);stat(group,'broken_per_fixed',harm[:,0],fix[:,0]);stat(group,'APcost',harm[:,2]-fix[:,1],np.ones(n))
with (d/'common.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split scope metric numerator denominator percent lo95 hi95 min_leave max_leave'.split());w.writerows(rows)
