"""Compare real and shuffled positional mass against the same fixed set of old readouts."""
import numpy as np,csv,hashlib,json
from pathlib import Path
here=Path(__file__).resolve().parent
rows=[]
for i,k in ((1,0),(2,2)):
 def load(p):
  f=max((p/f'split{i}').glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  with np.load(f,allow_pickle=False) as z:return z['index'],z['label'],dict(zip(z['modes'].tolist(),z['metrics'][:,:,k].astype(float).T*100))
 idx,y,t=load(here/'pilot1');full,label,a=load(here.parent/'V067/full2');assert len(a)==28
 np.testing.assert_array_equal(full[idx],idx);np.testing.assert_array_equal(label[idx],y);np.testing.assert_array_equal(t['V016'],a['B'][idx]);np.testing.assert_array_equal(t['FP'],a['FP'][idx]);old=np.max(list(a.values()),axis=0)[idx]
 n=np.bincount(y);c=len(n);assert (n==12).all();w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000)/c
 for key in ['Null','Angle','Reverse','Equal','Opposite']:
  for name,fn in [('direct',lambda x:x),('best28_gain',lambda x:np.maximum(x-old,0)),('rescues',lambda x:((x>=50)&(old<50)).astype(float))]:
   b,ref=fn(t['B']),fn(t[key]);scale=len(y) if name=='rescues' else 1;cl=np.bincount(y,b-ref)/n*scale;loo=(cl.sum()-cl)/(c-1)
   row=[i,name,key,b.mean()*scale,ref.mean()*scale,cl.mean(),*np.quantile(w@cl,[.025,.975]),sum(cl>0),loo.min(),loo.max()];rows.append(row)
   if name!='direct' or key=='Null':print(*row[:3],*np.round(row[3:],3))
with (here/'layout_audit.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split estimand control B comparator delta lo95 hi95 positive min_leave max_leave'.split());w.writerows(rows)
