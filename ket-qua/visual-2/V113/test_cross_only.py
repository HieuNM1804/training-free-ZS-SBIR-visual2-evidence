from pathlib import Path
from itertools import permutations
import numpy as np
p=Path(__file__).resolve().parents[3]/'.method-worktrees/visual2-forced-orders/visual2/image/run.py'
s=p.read_text('utf8');exec(s[s.index('def bounds'):s.index('rec=defaultdict')]);rng=np.random.default_rng(42)
ids=[17,1,2,5,18,21,22,23,24,7];count=0
for n in range(3,8):
 orders=np.asarray(list(permutations(range(n))));rank=orders.argsort(1)
 for R in range(1,n):
  for t in [1,2,5,10]:
   x=rng.integers(0,5,(t,n))[np.arange(25)%t];v=x[ids];mask=np.ones(len(rank),bool)
   for a in range(n):
    for b in range(n):
     if (a<R)!=(b<R) and (v[:,a]>v[:,b]).all():mask&=rank[:,a]<rank[:,b]
   rr=np.sort(rank[mask,:R]+1,1);assert len(rr);j=np.arange(1,R+1)
   for cut in range(1,n+1):
    cap,short,lo,hi,*_=bounds(x,np.arange(R),np.arange(R,n),cut);hits=rr<=cut;k=hits.sum(1)
    assert ((j/rr).mean(1)<=cap+1e-12).all() and (k>=lo).all() and (k<=hi).all()
    assert (((j/rr)*hits).sum(1)/np.maximum(k,1)<=short+1e-12).all();count+=len(rr)
print(count,'cross-group permutation and cutoff tests passed')
