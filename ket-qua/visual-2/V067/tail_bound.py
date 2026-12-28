from pathlib import Path
import numpy as np, hashlib, csv, json, itertools
r=Path(__file__).resolve().parents[1]
def score(bits):
 k=np.flatnonzero(bits)+1
 return (np.arange(1,len(k)+1)/k).sum()
for n in range(2,14):
 for prefix in itertools.product([0,1],repeat=n):
  a=np.r_[prefix,[0,1,0,1]]
  b=np.r_[sorted(prefix,reverse=True),[0,1,0,1]]
  rr=np.flatnonzero(a)+1
  loss=(1-np.arange(1,len(rr)+1)/rr)
  assert abs(score(b)-len(rr)+loss[rr>n].sum())<1e-10
  h=sum(prefix);assert score(b)-score(a)<=sum((n-h)/(j+n-h) for j in range(1,h+1))+1e-9

def load(folder,n):
 f=folder/f'{n:05}.npz'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 return dict(np.load(f,allow_pickle=False))
z=load(r/'V067/full2/split1',14179);pilot=load(r/'V094/pilot1/split1',300)
y=z['label'];C=np.bincount(y);k=len(C);assert k==25 and len(y)==14179
W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
rows=[]
for j,m in enumerate(z['modes']):
 x=z['metrics'][:,j,0].astype(float)*100
 t=z['loss_deep'][:,j]*100
 assert (t>=0).all() and (x+t<100.0001).all()
 if m in ['CLIP','FP','QprojSR','QprojSham']:
  np.testing.assert_array_equal(t[pilot['index']],pilot['late'][:,list(pilot['modes']).index(m)]*100)
 best=100-t;v=np.bincount(y,weights=best);leave=(v.sum()-v)/(len(y)-C)
 row=[m,x.mean(),t.mean(),best.mean(),(best-x).mean(),*np.quantile((W@v)/(W@C),[.025,.975]),leave.min(),leave.max(),(leave<80).sum()]
 rows.append(row)
 if m in ['CLIP','FP','QprojSR','QprojSham']:print(m,np.round(row[1:],5))
assert len(rows)==28 and max(v[3] for v in rows)<80
with (r/'V067/tail_bound.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('mode measured loss_after_1000 optimum gap lo hi leave_min leave_max leaves_under80'.split());w.writerows(rows)
