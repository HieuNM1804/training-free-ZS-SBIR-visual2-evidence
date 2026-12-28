from pathlib import Path
import json,hashlib,numpy as np,csv
r=Path(__file__).resolve().parents[1];rows=[]
for i in (1,2):
 for j in (108,):
  p=max((r/f'V{j:03}/pilot1/split{i}').glob('*.npz'))
  assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
  with np.load(p,allow_pickle=False) as z:
   y=z['label'];v=z['vs_strong'];a=z['metrics'].astype(float);c=int(y.max()+1);n=np.bincount(y)
   assert z['modes'][17]=='QprojSR' and z['modes'][7]=='B' and (n==12).all()
   w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000)
   gain=a[:,7,0]-a[:,17,0];summed=v.sum((1,2,3));assert np.allclose(summed[:,3],gain,atol=1e-6,rtol=0)
   np.testing.assert_allclose(v[...,4]+v[...,5],v[...,3],atol=1e-9)
   def rec(tag,x):
    t=np.bincount(y,weights=x);loo=(x.sum()-t)/(len(y)-n);ci=np.quantile((w@t)/(w@n),[.025,.975]);row=[i,j,tag,x.mean(),*ci,(t>0).sum(),loo.min(),loo.max()];rows.append(row)
    if j==108 and tag in ("all_delta","1_200_delta","201_1000_delta","after1000_delta"):print(i,tag,*np.round(row[3:],4))
   rec('APall',100*gain);rec('AP200',100*(a[:,7,2]-a[:,17,2]))
   rec('source',100*v[:,1,:,:,3].sum((1,2)))
   for tag,u in [('all',v[:,0].sum((1,2))),('1_200',v[:,0,0].sum(1)),('201_1000',v[:,0,1].sum(1)),('after1000',v[:,0,2].sum(1))]:
    for name,k in [('delta',3),('count_term',4),('rank_term',5)]:rec(tag+'_'+name,u[:,k]*100)
    rec(tag+'_repaired_minus_broken',u[:,6]-u[:,7]);rec(tag+'_weighted_crossings',100*(u[:,8]-u[:,9]))
with (r/'V108/rank_cost.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split run measure mean lo95 hi95 wins min_leave max_leave'.split());w.writerows(rows)
