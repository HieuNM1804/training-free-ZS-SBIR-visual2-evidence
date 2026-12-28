from pathlib import Path as P
import numpy as np,json,hashlib,csv
r=P(__file__).resolve().parents[1];rows=[]
for i in (1,2):
 def read(j):
  p=max((r/f'V{j:03}/pilot1/split{i}').glob('*.npz'));assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
  with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in ('label','index','path','src','metrics','late','photo_labels')}
 a,b,z=map(read,(85,86,87))
 for k in ('index','path','src'):
  np.testing.assert_array_equal(a[k],b[k]);assert not set(a[k])&set(z[k]) and len(set(z[k]))==len(z[k])
 for t in (a,b):np.testing.assert_array_equal(t['photo_labels'],z['photo_labels'])
 for label,t,u,j,photo,sketch in [('39',a,b,7,9,8),('87',z,z,21,22,23)]:
  y=t['label'];n=np.bincount(y);c=len(n);assert (n==12).all() and c==(25,21)[i-1]
  rng=np.random.default_rng(42);w=rng.multinomial(c,[1/c]*c,10000);W=np.vstack([np.ones(c),w,1-np.eye(c)])
  def avg(x):return W@np.bincount(y,weights=x)/(W@n)
  def report(tag,est):
   loo=est[10001:];row=[i,label,tag,est[0],*np.quantile(est[1:10001],[.025,.975]),loo.min(),loo.max()];rows.append(row);print(i,label,tag,*np.round(row[3:],4))
  k=2*i-2;m=t['metrics'][:,:,k].astype(float)*100;v=u['metrics'][:,:,k].astype(float)*100
  x=m[:,7]-m[:,17];h=(u['late'][:,j]-u['late'][:,1])*100
  for tag,delta in [('85-SR',x),('85-sham',m[:,7]-m[:,18]),('86-FP',v[:,j]-v[:,1]),('86-SR',v[:,j]-v[:,17]),('86-deep',h),('photo-deep',100*(u['late'][:,photo]-u['late'][:,1])),('sketch-deep',100*(u['late'][:,sketch]-u['late'][:,1]))]:report(tag,avg(delta))
  C=(avg(x*h)-avg(x)*avg(h))/np.sqrt((avg(x*x)-avg(x)**2)*(avg(h*h)-avg(h)**2));np.testing.assert_allclose(C[0],np.corrcoef(x,h)[0,1]);report('r',C)
with (r/'V087/replicate.csv').open('w',newline='') as f:
 out=csv.writer(f);out.writerow('split sample contrast estimate lo95 hi95 min_leave max_leave'.split());out.writerows(rows)
