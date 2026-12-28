from pathlib import Path
import csv, hashlib, json
import numpy as np
out=Path(__file__).resolve().parent
r=out.parent
def load(run,i,n):
    f=r/f'V{run:03}/pilot1/split{i}/{n:05}.npz'
    assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
    with np.load(f,allow_pickle=False) as z:return dict(z)
rows=[]
for i,n in [(1,300),(2,252)]:
    ref,a,b=[load(j,i,n) for j in [87,101,102]]
    for k in ['index','path','src']:
        np.testing.assert_array_equal(b[k],ref[k])
        assert len(set(b[k]))==n and not set(a[k]).intersection(b[k])
    np.testing.assert_array_equal(a['label'],b['label'])
    np.testing.assert_array_equal(a['modes'],b['modes'][:25])
    assert list(b['modes'][25:])==['CommonQ','RelativeQ']
    y=b['label'];C=np.bincount(y);k=len(C);assert (C==12).all()
    W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
    u,x=[z['metrics'][:,:,2*i-2].astype(float)*100 for z in [a,b]]
    def record(name,v):
        t=np.bincount(y,weights=v);leave=(t.sum()-t)/(n-C)
        rows.append([i,name,v.mean(),*np.quantile((W@t)/(W@C),[.025,.975]),(t>0).sum(),leave.min(),leave.max()])
        print(i,name,*np.round(rows[-1][2:],4))
    for j,h in [(1,8),(25,26),(25,8),(26,8),(1,25),(1,26),(7,17),(7,18),(7,14),(7,13),(25,17),(26,17),(25,18),(26,18)]:
        record(b['modes'][j]+'-'+b['modes'][h],x[:,j]-x[:,h])
    record('interaction',x[:,1]+x[:,8]-x[:,25]-x[:,26])
    record('change_FP-Q',(x[:,1]-x[:,8])-(u[:,1]-u[:,8]))
with (out/'replicate.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow('split contrast mean lo95 hi95 wins min_leave max_leave'.split());w.writerows(rows)
