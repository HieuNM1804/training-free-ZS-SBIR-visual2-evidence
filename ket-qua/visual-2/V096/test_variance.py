from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-conditional-mlp/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 import itertools
 def rnd(*dims):return t.randn(*dims,dtype=t.float64)
 A=rnd(2,3,5,4).softmax(-1);V=rnd(2,3,4,7);U=rnd(3,7,419)
 z=V@U
 mu=(A@z).sum(1);ref=t.zeros_like(mu)
 for ix in itertools.product(range(4),repeat=3):
  value=sum(z[:,i,j] for i,j in enumerate(ix))[:,None]
  wt=t.stack([A[:,i,:,j] for i,j in enumerate(ix)]).prod(0)
  ref+=wt[:,:,None]*(value-mu).square()
 t.testing.assert_close(paths.moments(A,V,U),ref)
 a=paths.encode(v,rgb,perm,True);x=paths.encode(v,rgb[:1],perm,True)[0];p=paths.encode(v,rgb,perm)
 t.testing.assert_close(x,a[0],atol=2e-5,rtol=0)
 t.testing.assert_close((a[:,10]*a[:,2]).sum(-1),(a[:,8]*a[:,2]).sum(-1),atol=2e-6,rtol=0)
 assert paths.PAIRED[7:10]==((8,5),(8,5),(2,8)) and paths.PAIRED[17]==(2,5)
 assert paths.compare(p,x).shape==(21,2) and t.isfinite(a).all()
 old=paths.variance
 paths.variance=lambda *args:t.zeros_like(old(*args))
 for qry,col in [(True,2),(False,5)]:
  g=paths.encode(v,rgb,perm,qry)
  t.testing.assert_close(g[:,8],g[:,col],atol=2e-5,rtol=0)
 print('variance, identity, angle, batch OK')
