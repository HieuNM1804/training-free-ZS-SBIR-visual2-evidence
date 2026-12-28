from pathlib import Path as P
import numpy as np,csv
p=P(__file__).resolve().parent
rows=[]
for i in (1,2):
 z=np.load(max((p/f'pilot1/split{i}').glob('*.npz'))); y=z['label'];m=z['modes'];c=len(set(y));a=100*z['metrics'][:,:,2*i-2].astype(float);w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000)/c;v=z['hits'].astype(int)-(z['source'][:,:,0]<=200)
 for j,k in [(15,12),(15,17),(15,18),(15,7),(7,12),(19,12),(19,15)]:
  for label,t in [('mAP',a),('other',v)]:
   x=np.bincount(y,weights=t[:,j]-t[:,k])/12
   rows.append([i,m[j],m[k],label,x.mean(),*np.quantile(w@x,[.025,.975]),sum(x>0)])
   if label=='mAP':print(i,m[j],m[k],np.round(rows[-1][4:],3))
with (p/'direction.csv').open('w',newline='',encoding='utf-8-sig') as dest:
 w=csv.writer(dest);w.writerow('split a b metric difference lo hi wins'.split());w.writerows(rows)
