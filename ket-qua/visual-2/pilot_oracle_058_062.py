"""Post hoc, no ranking changes, one selected list per sketch."""
from pathlib import Path as P
import numpy as np,json,hashlib,csv
from read_git import open_run
r=P(__file__).resolve().parent
def load(d):
 f=max(d.glob('*.npz')); assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:return dict(z)
rows=[]
with open_run('V046/full1') as ref:
 assert hashlib.sha256((ref/'results.zip').read_bytes()).hexdigest()==(r/'V046/full1/receipt.sha256').read_text().split()[0]
 for i in (1,2):
  t='split'+str(i);old=load(ref/t);extra=[];j=2*i-2
  for m in range(58,63):
   z=load(r/f'V{m:03}/pilot1'/t); ix=z['index'];y=z['label'];c=len(set(y))
   if m==58:base=ix;orig=100*old['metrics'][base,:,j].astype(float)
   np.testing.assert_array_equal(base,ix);np.testing.assert_array_equal(old['path'][ix],z['path']);np.testing.assert_array_equal(old['metrics'][ix,13],z['metrics'][:,17]);extra.append(100*z['metrics'][:,7,j].astype(float))
  assert orig.shape==(12*c,15)
  w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000)/c
  oracle=orig.max(1);new=np.stack(extra,1);combined=np.maximum(oracle,new.max(1))
  for k,a in enumerate([*extra,new.max(1)]):
   x=np.maximum(0,a-oracle);delta=np.bincount(y,weights=x)/12
   rows.append([i,('V%03d'%(58+k)) if k<5 else 'all5',len(ix),oracle.mean(),np.maximum(oracle,a).mean(),x.mean(),*np.quantile(w@delta,[.025,.975]),sum(x>0.0001),sum(x>1.)]);print(rows[-1])
with (r/'pilot_oracle_058_062.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split added n old15 new_oracle gain lo hi above_0001 above_one'.split());w.writerows(rows)
