from pathlib import Path
import numpy as np,json,hashlib,csv
d=Path(__file__).resolve().parent;rows=[]
for i,n,m in [(1,300,14179),(2,252,12694)]:
 def load(k,t,N):
  f=d.parent/f'V{k}/{t}/split{i}/{N:05}.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  with np.load(f,allow_pickle=False) as z:return dict(z)
 a=load(115,'pilot1',n);v=load(114,'full1',m);idx=a['index'];ids=[17,1,2,5,18,21,22,23,24,25]
 np.testing.assert_array_equal(a['metrics'][:,ids],v['metrics'][idx][:,ids[:-1]+[7]])
 y=a['label'];np.testing.assert_array_equal(y,v['label'][idx]);k=len(set(y));W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 for j,tag in enumerate(['B','Angle','Reverse']):
  z=a['joint'][:,:,j];np.testing.assert_array_equal(z[:,:,:,:,0].sum((1,3)),v['bounds'][idx,4:6])
  fix,harm=z[:,0,:,: ,1].sum(2).T
  t=np.bincount(y,weights=fix-harm);assert (np.bincount(y)==12).all()
  rec=[i,tag,int(fix.sum()),int(harm.sum()),t.sum()/n,*np.quantile(W@t/n,[.025,.975]),int((t>0).sum())];print(rec);rows.append(rec)
with (d/'common.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split mode fixed broken net_each lo95 hi95 wins'.split());w.writerows(rows)
