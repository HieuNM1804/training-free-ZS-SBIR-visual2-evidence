"""Post hoc ceiling for choosing one saved ranking per query, not a retrieval method."""
from pathlib import Path
import csv,hashlib,json,numpy as np
r=Path(__file__).resolve().parents[1];rows=[]
for i,k in [(1,0),(2,2)]:
 def load(j):
  f=max((r/f'V{j:03}'/('full2' if j==67 else 'pilot2' if j==70 else 'pilot1')/f'split{i}').glob('*.npz'))
  assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  with np.load(f,allow_pickle=False) as x:return x['index'],x['label'],x['metrics'],x['modes'].tolist()
 ix,y,_,_=load(75);full,labels,ref,m=load(67);assert len(m)==28
 np.testing.assert_array_equal(full[ix],ix);np.testing.assert_array_equal(labels[ix],y)
 n=np.bincount(y);c=len(n);assert (n==12).all()
 b=np.random.default_rng(42).multinomial(c,[1/c]*c,10000)/c
 old=ref[ix,:,k].astype(float).max(1)*100;hard=old<50;cols=[]
 def report(name,a):
  inc=np.maximum(0,a-old);v=np.bincount(y,inc)/n
  row=[i,name,len(y),old.mean(),old.mean()+inc.mean(),inc.mean(),*np.quantile(b@v,[.025,.975]),sum(hard),sum(hard&(a>=50)),sum(inc>0),sum((old>=50)&(a<50))];print(name,i,*np.round(row[3:],3));rows.append(row)
 for j in range(68,76):
  u,l,x,m=load(j);np.testing.assert_array_equal(ix,u);np.testing.assert_array_equal(y,l)
  np.testing.assert_array_equal(x[:,[0,1,12,17,18]],ref[ix][:,[0,1,7,13,14]])
  assert m[7]=='B';a=x[:,7,k].astype(float)*100;report('V%03d'%j,a);cols.append(a)
 report('all8',np.max(cols,axis=0))
with (r/'V075/recover.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split trial n best28 extended gain lo95 hi95 below50 rescued better dropped_vs_best28'.split());w.writerows(rows)
