from pathlib import Path
import numpy as np, csv, json, hashlib
r=Path(__file__).resolve().parents[1]
def load(folder,n):
 f=folder/f'{n:05}.npz'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 return dict(np.load(f,allow_pickle=False)),json.loads((folder/'index.json').read_bytes())['rgb']
rows=[]
for i,N,n in [(1,14179,300),(2,12694,252)]:
 a,rgb=load(r/f'V067/full2/split{i}',N);b,gh=load(r/f'V094/pilot1/split{i}',n);assert rgb==gh
 y=a['label'];counts=np.bincount(y);k=len(counts); W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 np.testing.assert_array_equal(y[b['index']],b['label']); R=np.bincount(b['photo_labels'])[y];assert R.min()>200
 for name in ['FP','QprojSR','QprojSham']:
  x=a['metrics'][:,list(a['modes']).index(name)].astype(float)
  np.testing.assert_array_equal(x[b['index']],b['metrics'][:,list(b['modes']).index(name)])
  h=np.rint(200*x[:,3]).astype(int);assert np.all((h==0)==(x[:,2]==0))
  for K in [100,200,500,1000] if i==1 else [200]:
   if i==1:
    H=np.r_[0.,np.cumsum(1/np.arange(1,K+1))];j=np.arange(K+1)
    cap=np.maximum.accumulate((K-j)*(H[K]-H[K-j]))
    gain=100*np.minimum(1-x[:,0],cap[np.minimum(K,R)]/R)
   else:gain=100*(1-x[:,2])*(h>0)
   for label,sel in [('all',h>=0),('few',h<=100),('many',h>100)]:
    g=gain*sel;v=np.bincount(y,weights=g);l=(g.sum()-v)/(N-counts)
    row=[i,name,K,label,sel.sum(),g.mean(),*np.quantile((W@v)/(W@counts),[.025,.975]),l.min(),l.max(),100*x[:,2*i-2].mean()+g.mean()];rows.append(row)
    if name=='QprojSR':print(row)
with (r/'V067/order_bound.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split ref K group N gain_bound lo hi leave_min leave_max score_bound'.split());w.writerows(rows)
