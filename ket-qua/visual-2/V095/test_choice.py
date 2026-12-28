from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-unique-choice/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 import itertools
 probs=t.randn(2,3,4,dtype=t.float64).softmax(-1)
 for mode in [0,2]:
  b=t.zeros_like(probs)
  for ix in itertools.product(range(4),repeat=3):
   for j,h in enumerate(ix):
    if (ix.count(h)==1)==(mode==0):b[:,j,h]+=probs[:,range(3),ix].prod(1)
  t.testing.assert_close(paths.choice(probs,None,mode),b/b.sum(-1,True))
 assert t.isfinite(paths.choice(t.tensor([[[1.,0.],[1.,0.]]]),None,0)).all()
 a=paths.encode(v,rgb,perm,True);x=paths.encode(v,rgb[:1],perm,True)[0];p=paths.encode(v,rgb,perm)
 t.testing.assert_close(x,a[0],atol=2e-5,rtol=0)
 t.testing.assert_close((a[:,10]*a[:,2]).sum(-1),(a[:,8]*a[:,2]).sum(-1),atol=2e-6,rtol=0)
 assert paths.PAIRED[7:10]==((8,5),(8,5),(2,8)) and paths.PAIRED[17]==(2,5)
 assert paths.compare(p,x).shape==(21,2) and t.isfinite(a).all()
 print('64 selections, normalizations, batch and angle OK')
