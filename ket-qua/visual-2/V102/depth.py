from pathlib import Path
import numpy as np,csv,json,hashlib
d=Path(__file__).resolve().parent
out=[]
for i,n in [(1,300),(2,252)]:
 f=d/f'pilot1/split{i}/{n:05}.npz'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  m=z['modes'];y=z['label'];x=z['metrics'].astype('d')*100;L=100*z['late'];loss=100*z['loss']
  np.testing.assert_allclose(x[:,:,0],100-loss,atol=.0001,rtol=0)
  c=np.bincount(y);k=len(c);W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
  def stat(pair,tag,v):
   t=np.bincount(y,weights=v);leave=(v.sum()-t)/(n-c)
   row=[i,pair,tag,v.mean(),*np.quantile((W@t)/(W@c),[.025,.975]),(t>0).sum(),leave.min(),leave.max()]
   out.append(row)
   if tag in ['after1000','main']:print(i,pair,tag,*np.round(row[3:],4))
  for j,h in [(1,8),(26,8),(1,25),(1,26),(1,17)]:
   name=m[j]+'-'+m[h];a=x[:,j,0]-x[:,h,0];b=L[:,h]-L[:,j]
   stat(name,'APall',a);stat(name,'after1000',b);stat(name,'through1000',a-b);stat(name,'AP200',x[:,j,2]-x[:,h,2])
  # Label-assisted upper bound for this fixed set only, computed after evaluation.
  main=x[:,:,2*i-2];o=main[:,[1,8,25,26]].max(1)
  for j in [1,17,18]:stat('best4-'+m[j],'main',o-main[:,j])
  stat('best4','main',o)
with (d/'depth.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split contrast metric mean lo95 hi95 wins leave_min leave_max'.split());w.writerows(out)
