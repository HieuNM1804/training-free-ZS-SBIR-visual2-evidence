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
  top=z['top_ids'];assert (top.shape==(n,8,200)) and list(z['modes'][[7,17]])==['B','QprojSR']
  I=np.arange(n)[:,None];old=np.zeros((n,len(g)),bool);new=old.copy();old[I,top[:,2]]=1;new[I,top[:,1]]=1
  assert (old.sum(1)==200).all() and (new.sum(1)==200).all()
  right=y[:,None]==g;eligible=np.ones_like(right);eligible[np.arange(n),src]=False
  assert (~eligible).sum()==n and right[~eligible].all()
  # Exclude all 12 source photos per class to give each remaining photo equal exposure.
  eligible=~np.isin(np.arange(len(g)),src)
  good=(new&right).sum(0)-(old&right).sum(0)
  bad=(new&~right).sum(0)-(old&~right).sum(0)
  same=(good*bad>0);both=(good*bad!=0)
  W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
  for flag in (True,False):
   active=eligible&(use==flag)&both
   X=np.bincount(g[active],minlength=k);O=np.bincount(g[same&active],minlength=k)
   for strata in ['class','class+count','class+both_counts']:
    groups=g.copy()
    if strata=='class+count':groups=groups*(n+1)+old.sum(0)
    if strata=='class+both_counts':groups=(groups*(n+1)+(old&right).sum(0))*(n+1)+(old&~right).sum(0)
    E=np.zeros(k);M=np.zeros(k)
    for v in np.unique(groups[active]):
     u=active&(groups==v);l=g[u][0];assert (g[u]==l).all()
     A=(good[u]>0).sum();B=(bad[u]>0).sum();N=u.sum()
     E[l]+=(A*B+(N-A)*(N-B))/N
     if 0<A<N and 0<B<N:M[l]+=N
    assert (W@X>0).all() and (X>=O).all() and (X>=E).all() and (X>=M).all()
    diff=O-E;loo=100*(diff.sum()-diff)/(X.sum()-X)
    row=[i,'FP' if flag else 'SR',strata,X.sum(),O.sum(),M.sum(),100*O.sum()/X.sum(),100*E.sum()/X.sum(),100*diff.sum()/X.sum(),*np.quantile(100*(W@diff)/(W@X),[.025,.975]),(diff>0).sum(),min(loo),max(loo)];rows.append(row);print(*row[:3],np.round(row[3:],3))
with (d/'joint_direction.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split path strata photos agree informative observed random delta lo95 hi95 wins min_leave max_leave'.split());w.writerows(rows)
