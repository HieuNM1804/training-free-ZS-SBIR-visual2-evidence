from pathlib import Path
import numpy as np,csv,hashlib,json
r=Path(__file__).resolve().parent
out=[]
for i,N in [(1,14179),(2,12694)]:
 f=r/f'full2/split{i}/{N}.npz'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  y=z['label'];m=z['modes'].tolist();a=z['metrics'].astype(float)
  assert np.array_equal(z['index'],np.arange(N)) and len(m)==28
 hits=np.rint(a[:,:,3]*200).astype(int);np.testing.assert_allclose(hits,200*a[:,:,3],atol=1e-4,rtol=0)
 assert np.all((hits>=0)&(hits<=200))
 c=np.bincount(y);k=len(c);W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 for tag in ['QprojSR','QprojSham']:
  x=a[:,m.index(tag),2*i-2]*100
  for label,h in [('self',hits[:,m.index(tag)]),('best28',hits.max(1))]:
   low=0
   for high in [0,10,50,100,200]:
    mask=(h>=low)&(h<=high);loss=(100-x)*mask;v=np.bincount(y,weights=loss);leave=(v.sum()-v)/(N-c)
    vals=[i,tag,label,low,high,int(mask.sum()),x[mask].mean(),loss.mean(),*np.quantile((W@v)/(W@c),[.025,.975]),leave.min(),leave.max(),x.mean()+((100-x)*(h<=high)).mean()]
    out.append(vals);low=high+1
    if tag=='QprojSR':print(i,label,high,*np.round(vals[5:],4))
   assert sum(q[5] for q in out[-5:])==N and abs(sum(q[7] for q in out[-5:])+x.mean()-100)<1e-6
with (r/'hit_groups.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split ref group min_hits max_hits n AP loss lo hi leave_min leave_max perfect_cumulative'.split());w.writerows(out)
