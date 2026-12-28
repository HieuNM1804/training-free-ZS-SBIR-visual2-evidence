from pathlib import Path as P
import numpy as np,csv,hashlib,json
r=P(__file__).resolve().parents[1];rows=[]
for i,k in [(1,0),(2,2)]:
 def load(key):
  f=max((r/key/f'split{i}').glob('*.npz'))
  assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  with np.load(f,allow_pickle=False) as z:return {x:z[x] for x in ('index','label','metrics','modes')}
 a=load('V067/full2');b=load('V079/pilot1');ix=b['index'];y=b['label']
 for key in ('index','label'):np.testing.assert_array_equal(b[key],a[key][ix])
 scores={nm:a['metrics'][ix,j,k].astype(float)*100 for j,nm in enumerate(a['modes'])}
 for j,nm in enumerate(b['modes']):
  v=b['metrics'][:,j,k].astype(float)*100
  if nm in ('FP','CLIP','QprojSR','QprojSham'):np.testing.assert_allclose(v,scores[nm],atol=.0003,rtol=0)
  scores[nm]=v
 n=np.bincount(y);c=len(n);assert n.min()>0
 w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000)*n;w=w/w.sum(1,keepdims=True)
 def calc(a,b,d):
  t=np.bincount(y,weights=d);leave=(d.sum()-t)/(len(d)-n)
  row=[i,a,b,d.mean(),*np.quantile(w@(t/n),[.025,.975]),(t>0).sum(),leave.min(),leave.max()];rows.append(row);print(i,a,b,*np.round(row[3:],4))
 print({nm:round(scores[nm].mean(),4) for nm in ('CLIP','FP','NP','B','Null','Angle','Reverse','Equal','Opposite','Q','P','CQ','CP','QprojSR','QprojSham')})
 for h in ('B','FP'):
  for m in ('NP','Reverse','Null','Equal','Opposite','Angle','FP','QprojSR','QprojSham'):
   if h!=m:calc(h,m,scores[h]-scores[m])
 # Exploratory across runs. Hold rank from affine constant, replace weight distribution only.
 prev=load('V078/pilot1')
 for key in ('index','label','modes'):np.testing.assert_array_equal(prev[key],b[key])
 for name in ('CLIP','FP','QprojSR','QprojSham'):
  m=list(b['modes']).index(name)
  np.testing.assert_allclose(prev['metrics'][:,m,:],b['metrics'][:,m,:],rtol=0,atol=0.000003)
 hybrid=prev['metrics'][:,list(prev['modes']).index('Opposite'),k].astype(float)*100
 calc('V078_Opposite','B',hybrid-scores['B'])
 calc('FP','V078_Opposite',scores['FP']-hybrid)
with (r/'V079/affine_audit.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split left right mean lo95 hi95 wins min_leave max_leave'.split());w.writerows(rows)
