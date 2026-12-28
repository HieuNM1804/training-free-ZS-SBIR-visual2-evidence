"""Paired effects on the frozen V072 sample, without selecting by class."""
from pathlib import Path
import numpy as np, hashlib,csv,json
root=Path(__file__).resolve().parent
rows=[]
for i in (1,2):
 d=root/'pilot1'/f'split{i}';f=max(d.glob('*.npz'))
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  y=z['label'];a=z['metrics'].astype(float)[:,:,2*i-2]*100
  M=dict(zip(z['modes'].tolist(),a.T))
 n=np.bincount(y);c=len(n);assert (n==12).all()
 b=np.random.default_rng(42).multinomial(c,[1/c]*c,10000)/c
 key=M['Equal']-M['FP'];value=M['Opposite']-M['FP'];both=M['B']-M['FP'];q=M['Q']-M['FP'];p=M['P']-M['FP']
 for name,x in [('key',key),('value',value),('key-value',key-value),('key_by_value',both-key-value),('sketch',q),('photo',p),('sketch-photo',q-p),('sketch_by_photo',both-q-p)]:
  v=np.bincount(y,x)/n;loo=(v.sum()-v)/(c-1);rows.append([i,name,v.mean(),*np.quantile(b@v,[.025,.975]),sum(v>0),loo.min(),loo.max()]);print(i,name,np.round(rows[-1][2:],3))
with (root/'path_contrasts.csv').open('w',encoding='utf8',newline='') as f:
 writer=csv.writer(f);writer.writerow('split contrast delta lo95 hi95 wins leave_min leave_max'.split());writer.writerows(rows)
