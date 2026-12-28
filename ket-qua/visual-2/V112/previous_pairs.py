from pathlib import Path
import numpy as np,json,hashlib,csv
d=Path(__file__).resolve().parent
rows=[]
for i,n in [(1,300),(2,252)]:
 def load(j):
  f=d.parent/f'V{j}/pilot1/split{i}/{n:05}.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  with np.load(f,allow_pickle=False) as z:return dict(z)
 a=load(111);b=load(112)
 for key in ('index','label','sample','src','photo_labels'):np.testing.assert_array_equal(a[key],b[key])
 y=a['label'];k=len(set(y));W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 X=a['margins'][:,[17,1,2,5,18,21,22,23,24,7]]
 assert not (a['src'][:,None]==a['sample'][:,0]).any()
 bad=(X<0).all(1);good=(X>0).all(1)
 assert (np.bincount(y)==12).all()
 for j in [0,7,8,9,13,14,15,19,20]:
  v=b['margins'][:,j];fix=(bad&(v>0)).sum(1);harm=(good&(v<0)).sum(1);u=np.bincount(y,weights=fix-harm);loo=(u.sum()-u)/(k-1)/12
  row=[i,b['modes'][j],bad.sum(),good.sum(),fix.sum(),harm.sum(),(bad&(v==0)).sum(),u.sum()/n,*np.quantile(W@u/n,[.025,.975]),(u>0).sum(),min(loo),max(loo)];rows.append(row);print(*row[:7],np.round(row[7:],4))
with (d/'previous_pairs.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split mode wrong right fixed broken tied_wrong net_each lo95 hi95 wins min_leave max_leave'.split());w.writerows(rows)
