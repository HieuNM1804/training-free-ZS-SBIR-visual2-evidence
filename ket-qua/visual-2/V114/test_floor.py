from itertools import permutations,product
from fractions import Fraction as F
from pair_floor import penalty
count=0
for R,M in [(1,3),(2,3),(3,3),(4,2)]:
 for lam in [F(1,50),F(1,8),F(1,2)]:
  # Exhaust all bipartite error masks, keeping only constraints on erroneous pairs.
  slack=sum(max(F(h,R*(j+h))-lam*h for h in range(51)) for j in range(1,R+1))
  assert abs(float(slack)-penalty(R,float(lam))[0])<1.e-12
  orders=[]
  for perm in permutations(range(R+M)):
   pos=[perm.index(p) for p in range(R)];neg=[perm.index(p+R) for p in range(M)]
   ap=sum(F(j,R*(idx+1)) for j,idx in enumerate(sorted(pos),1))
   mask=sum((u<v)<<(p*M+n) for p,u in enumerate(pos) for n,v in enumerate(neg))
   orders.append((ap,mask))
  for mask in range(1<<(R*M)):
   a=sorted(((mask>>(p*M))&((1<<M)-1)).bit_count() for p in range(R))
   cap=sum(F(j,R*(j+x)) for j,x in enumerate(a,1))
   test=[cap+slack+lam*c for c in range(R*M+1)]
   for ap,new in orders:
    assert ap<=test[(mask&new).bit_count()];count+=1
print(count,'mask, order and multiplier cases passed')
