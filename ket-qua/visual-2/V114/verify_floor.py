from fractions import Fraction as F
from collections import Counter
from pair_floor import load
import numpy as np,math

a,ca=load('V114/full1/split1/14179.npz');b,cb=load('V113/pilot1/split1/00300.npz')
assert ca['ids_sha']==cb['ids_sha'] and ca['names']==cb['names']
R=Counter(map(int,np.bincount(b['photo_labels'])[a['label']]))
assert sum(R.values())==14179 and max(R)<=800 and len(a['label'])==14179 and a['bounds'].dtype==np.float64
# Conservative upward rounding to whole trillionths plus 1e-12 for the stored binary64 sum.
need=sum(F(4,5)-F(math.ceil(F.from_float(float(u))*10**12)+1,10**12) for u in a['bounds'][:,6])
lam=F(329766548026518,10**19);slack=F(0);allocated=0
for m,count in R.items():
 for j in range(1,m+1):
  t=0
  while j*lam.denominator>lam.numerator*m*(j+t)*(j+t+1):t+=1
  def gain(q):return F(q,m*(j+q))-lam*q
  assert gain(t)>=gain(t+1) and (t==0 or gain(t)>=gain(t-1))
  slack+=count*gain(t);allocated+=count*t
q=math.ceil((need-slack)/lam)
assert (q-1)*lam+slack<need<=q*lam+slack
print('fractional',float((need-slack)/lam));print('certificate',q,'lambda',lam,'initial cost',allocated,'headroom',float(need-(q-1)*lam-slack))
