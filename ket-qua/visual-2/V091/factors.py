from pathlib import Path
import numpy as np,csv,hashlib,json
r=Path(__file__).resolve().parents[1]; rows=[]
for i,n in [(1,300),(2,252)]:
 def load(j):
  p=r/f'V{j:03}/pilot1/split{i}/00{n}.npz'
  assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
  return np.load(p,allow_pickle=False)
 with load(90) as u,load(91) as v:
  for k in ['label','path','index','src','photo_labels','modes','angles']:np.testing.assert_array_equal(u[k],v[k])
  ix=[0,1,2,3,4,5,6,12,16,17,18];np.testing.assert_array_equal(u['metrics'][:,ix],v['metrics'][:,ix])
  y=u['label']; k=len(np.unique(y)); assert (np.bincount(y)==12).all()
  m=lambda z,j:z['metrics'][:,j,2*i-2].astype(float)*100
  assert all(v['modes'][j]==name for j,name in [(7,'B'),(17,'QprojSR'),(19,'Equal')])
  a=m(u,7);b=m(v,7);c=m(v,19);d=m(v,17)
  W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)/k
  for name,x in [('00',a),('01',b),('10',c),('11',d),('01-10',b-c),('01-00',b-a),('11-10',d-c),('10-00',c-a),('11-01',d-b),('interaction',d-c-b+a)]:
   avg=np.bincount(y,weights=x)/12;leave=(avg.sum()-avg)/(k-1)
   row=[i,name,x.mean(),*np.quantile(W@avg,[.025,.975]),int((avg>0).sum()),leave.min(),leave.max()];rows.append(row);print(i,name,*[round(float(z),4) for z in row[2:]])
with (r/'V091/factors.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split beta_azimuth effect lo hi wins leave_min leave_max'.split());w.writerows(rows)
