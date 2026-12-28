from pathlib import Path
import numpy as np,hashlib,json,csv
d=Path(__file__).resolve().parent
rows=[]
for i,n in [(1,300),(2,252)]:
 f=d/f'pilot1/split{i}/{n:05}.npz'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  a=z['metrics'].astype(float);y=z['label'];late=z['late'].astype(float);names=list(z['modes'])
  np.testing.assert_allclose(1-a[:,:,0],z['loss'],atol=1e-6)
  assert ((1-a[:,:,0]-late)>-1.e-6).all()
  C=np.bincount(y);k=len(C);assert (C==12).all()
  W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
  for u,v in [('B','Equal'),('B','Null'),('B','QprojSR'),('Equal','QprojSR'),('P','QprojSR')]:
   b=names.index(u);j=names.index(v);gain=a[:,b,0]-a[:,j,0];tail=late[:,j]-late[:,b]
   for tag,raw in [('after1000',tail),('first1000',gain-tail),('APall',gain),('AP200',a[:,b,2]-a[:,j,2])]:
    x=100*raw;t=np.bincount(y,weights=x);loo=(x.sum()-t)/(n-C)
    row=[i,u,v,tag,x.mean(),*np.quantile((W@t)/(W@C),[.025,.975]),(t>0).sum(),loo.min(),loo.max()];rows.append(row)
    if tag=='after1000' or u=='P':print(i,u,v,tag,*np.round(row[4:],4))
with (d/'conditional.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split A B part A_minus_B lo95 hi95 classes_positive min_leave max_leave'.split());w.writerows(rows)
