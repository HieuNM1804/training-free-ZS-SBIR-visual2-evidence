from pathlib import Path
import numpy as np,json,hashlib,csv
d=Path(__file__).resolve().parent;rows=[]
for i in (1,2):
 p=max((d/f'pilot1/split{i}').glob('*.npz'));assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
 with np.load(p,allow_pickle=False) as z:
  y=z['label'];n=np.bincount(y);c=len(n);w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000)*n;w=w/w.sum(1,keepdims=True)
  a=z['metrics'].astype(float)*100;m=z['modes'];late=z['late'].astype(float)*100
  def record(l,j,k,x):
   t=np.bincount(y,weights=x);loo=(x.sum()-t)/(len(y)-n);row=[i,l,m[j],m[k],x.mean(),*np.quantile(w@(t/n),[.025,.975]),(t>0).sum(),loo.min(),loo.max()];rows.append(row)
   if j in (7,9) and k==1:print(i,l,m[j],*np.round(row[4:],4))
  for j,k in [(7,1),(8,1),(9,1),(7,17),(7,13),(7,15),(7,19),(7,20)]:
   v=a[:,j]-a[:,k];tail=late[:,k]-late[:,j]
   for l,x in [('APall',v[:,0]),('AP200',v[:,2]),('APall_minus_AP200',v[:,0]-v[:,2]),('gain_after_1000',tail),('gain_through_1000',v[:,0]-tail)]:record(l,j,k,x)
with (d/'metrics_check.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split measure new old diff lo95 hi95 wins min_leave max_leave'.split());w.writerows(rows)
