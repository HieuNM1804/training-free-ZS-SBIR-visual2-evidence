from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-distance-support/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 X=t.randn(2,49,17,dtype=t.float64)
 i=t.arange(49);xy=t.stack([i%7,i//7],1).double()
 for edge in (True,False):
  got=paths.support(X,xy,edge)
  for h in range(49):
   dist=(xy[h]-xy[i!=h]).norm(dim=1)
   y=t.nn.functional.cosine_similarity(X[:,h:h+1],X[:,i!=h],dim=-1)
   expected=t.stack([t.corrcoef(t.stack([row,(dist==1).double() if edge else -dist]))[0,1] for row in y])
   t.testing.assert_close(got[:,h],expected)
  t.testing.assert_close(got,paths.support(X,paths.rotate(xy)+8,edge))
  t.testing.assert_close(got[:,perm],paths.support(X[:,perm],xy[perm],edge))
 assert (paths.support(t.ones_like(X),xy)==0).all()
 a=paths.encode(v,rgb,perm,True);x=paths.encode(v,rgb[:1],perm,True)[0];p=paths.encode(v,rgb,perm)
 t.testing.assert_close(x,a[0],atol=2e-5,rtol=0)
 t.testing.assert_close((a[:,10]*a[:,2]).sum(-1),(a[:,8]*a[:,2]).sum(-1),atol=2e-6,rtol=0)
 assert paths.PAIRED[7:10]==((8,5),(8,5),(2,8)) and paths.PAIRED[17]==(2,5)
 assert paths.compare(p,x).shape==(21,2) and t.isfinite(a).all()
 old=paths.support
 paths.support=lambda *args:t.zeros_like(old(*args))
 for qry,col in [(True,2),(False,5)]:
  g=paths.encode(v,rgb,perm,qry)
  t.testing.assert_close(g[:,8],g[:,col],atol=2e-5,rtol=0)
 print('98 correlations, rotation, permutation, identity, angle, batch OK')
