from pathlib import Path
import numpy as np,hashlib,json,csv
d=Path(__file__).resolve().parent;rows=[]
for i,n in [(1,300),(2,252)]:
 def load(j):
  f=d.parent/f'V{j}/pilot1/split{i}/{n:05}.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  with np.load(f,allow_pickle=False) as z:return dict(z)
 a=load(111);y=a['label'];k=len(set(y));assert (np.bincount(y)==12).all()
 W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 def stat(group,name,u,v):
  x=np.bincount(y,weights=u);z=np.bincount(y,weights=v);loo=100*(x.sum()-x)/(z.sum()-z)
  row=[i,group,name,u.sum(),v.sum(),100*u.sum()/v.sum(),*np.quantile(100*(W@x)/(W@z),[.025,.975]),loo.min(),loo.max()];rows.append(row);print(*row[:3],*np.round(row[3:],5))
 for group,t in [('all',a['joint'].sum(1)),('deep',a['joint'][:,2])]:
  for j,name in enumerate(['wrong','right']):
   z=t[:,j];den=z.sum(1)
   stat(group,name+'_versus_chance',(z[:,2,0]-z[:,0,0])/2,den[:,0])
   if j==0:stat(group,name+'_mass_versus_chance',(z[:,2,1]-z[:,0,1])/2,den[:,1])
   stat(group,name+'_CLIP_margin',den[:,4]/100,den[:,0]);stat(group,name+'_patch_margin',den[:,3]/100,den[:,0])
  stat(group,'all_agreed_loss',t[:,0,:,1].sum(1),np.ones(n))
  stat(group,'CLIP_recovers_loss',t[:,0,2,1],np.ones(n))
with (d/'chance.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split scope metric numerator denominator percent lo95 hi95 min_leave max_leave'.split());w.writerows(rows)
