from pathlib import Path as P
import csv, numpy as np,hashlib,json
p=P(__file__).resolve().parent
rows=[]
for i in [1,2]:
 z=np.load(max((p/f'pilot1/split{i}').glob('*.npz')));y=z['label'];n=len(y);c=len(set(y));w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000)/c
 assert list(z['modes'][[7,12,14,15]])==['B','V016','Angle','Reverse']
 ref=np.load(max((p.parent/f'V062/pilot1/split{i}').glob('*.npz')));np.testing.assert_array_equal(z['index'],ref['index'])
 err=np.max(np.abs(z['metrics'][:,15].astype(float)-ref['metrics'][:,7])*100,axis=0)
 print(i,'Max delta Reverse replay',err)
 for j,k in [(7,14),(14,15),(7,15),(7,12)]:
  u=z['metrics'][:,:,2*i-2].astype(float)*100;d=u[:,j]-u[:,k];m=np.bincount(y,weights=d)/12
  rows.append([i,z['modes'][j],z['modes'][k],d.mean(),*np.quantile(w@m,[.025,.975]),sum(m>0)])
  print(i,rows[-1][1:3],np.round(rows[-1][3:],4))
with (p/'angle.csv').open('w',newline='',encoding='utf-8-sig') as out:
 cw=csv.writer(out);cw.writerow('split a b delta lo hi wins'.split());cw.writerows(rows)
