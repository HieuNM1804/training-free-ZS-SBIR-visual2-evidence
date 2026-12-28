from pathlib import Path
import numpy as np,csv,json,hashlib
r=Path(__file__).resolve().parents[1];out=[]
for i,n in [(1,300),(2,252)]:
 def get(j):
  f=r/f'V{j:03}/pilot1/split{i}/{n:05}.npz'
  assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  return dict(np.load(f,allow_pickle=False))
 a,b=get(97),get(98)
 for k in ['index','path','label','src','photo_labels','modes']:np.testing.assert_array_equal(a[k],b[k])
 for h,j in [(7,19),(9,20),(17,17),(1,1),(0,0)]:np.testing.assert_array_equal(a['metrics'][:,h],b['metrics'][:,j])
 y=b['label'];C=np.bincount(y);k=len(C);assert (C==12).all()
 W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 for j in [0,2]:
  x,m,p,both=b['metrics'][:,[17,7,20,19],j].astype(float).T*100
  for tag,v in [('layout',m-x),('norm',p-x),('interaction',both-m-p+x),('combined',both-x),('drop_norm',m-both)]:
   u=np.bincount(y,weights=v);l=(v.sum()-u)/(n-C)
   row=[i,j,tag,v.mean(),*np.quantile((W@u)/(W@C),[.025,.975]),(u>0).sum(),l.min(),l.max()];out.append(row);print(i,j,tag,np.round(row[3:],4))
with (r/'V098/factorial.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split metric_index contrast mean lo95 hi95 wins min_leave max_leave'.split());w.writerows(out)
