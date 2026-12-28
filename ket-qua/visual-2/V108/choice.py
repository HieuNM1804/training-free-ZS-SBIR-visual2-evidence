from pathlib import Path
import numpy as np,hashlib,json,csv
d=Path(__file__).resolve().parent
rows=[]
for i,n in [(1,300),(2,252)]:
 f=d/f'pilot1/split{i}/{n:05}.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  y=z['label'];g=z['photo_labels'];v=z['positive_ranks'].astype(int);src=z['src'];k=len(set(y));assert (np.bincount(y)==12).all() and len(set(src))==n
  assert list(z['modes'][[17,7,2,5,1,18,8,20]])==['QprojSR','B','Qproj','SR','FP','QprojSham','Q','Opposite']
  sel=np.unpackbits(z['chosen'],axis=-1,count=len(g))
  fp=~sel[:,1].astype(bool);sr=~sel[:,0].astype(bool)
  assert not np.any(fp.any(0)&sr.any(0)) and np.all(fp.any(0)|sr.any(0))
  use=fp.any(0);print(i,'selected FP',use.sum(),len(g))
  np.testing.assert_array_equal(z['metrics'][:,7],z['metrics'][:,9])
 W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 for cutoff in [200,1000]:
  vals=[]
  for l in range(k):
   I=y==l;pos=np.flatnonzero(g==l);valid=~np.isin(pos,src[I]);assert valid.sum()==len(pos)-12
   hit=(v[I,:,:len(pos)][:,:,valid]<=cutoff).astype(int)
   x=hit[:,2]-hit[:,0];A=use[pos[valid]]
   vals.append([A.mean()*100,(x*A).sum()/12,x.sum()*A.mean()/12,(hit[:,1]-hit[:,0]).sum()/12,(x*(~A)).sum()/12])
  a=np.asarray(vals)
  for label,t in zip(['pctFP','in_fixed_lists','random','actual','remaining','excess'],[*a.T,a[:,1]-a[:,2]]):
   leave=(t.sum()-t)/(k-1);rec=[i,cutoff,label,t.mean(),*np.quantile(W@t/k,[.025,.975]),(t>0).sum(),min(leave),max(leave)];rows.append(rec);print(i,cutoff,label,np.round(rec[3:],4))
with (d/'choice.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split cutoff measure mean lo95 hi95 wins min_leave max_leave'.split());w.writerows(rows)
