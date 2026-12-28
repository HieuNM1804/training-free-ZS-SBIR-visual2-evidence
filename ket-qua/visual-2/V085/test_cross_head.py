from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-cross-head-moment/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 import itertools
 y=t.randn(2,2,4,7,dtype=t.float64);y=y-y.mean(2,True)
 a=t.randn(2,2,4,dtype=t.float64).softmax(-1);a=a-a.mean(2,True)
 f=t.randn(2,7,dtype=t.float64);g=a@a.transpose(-2,-1)
 ids=list(itertools.permutations(range(4)))
 for shared in (True,False):
  pairs=zip(ids,ids) if shared else itertools.product(ids,repeat=2)
  samples=t.stack([sum((a[:,h,list(j),None]*y[:,h]).sum(1) for h,j in enumerate(pair)) for pair in pairs],1)
  C=samples.transpose(1,2)@samples/len(samples[0]);cf,tr=paths.moment(y,g if shared else g*t.eye(2),f)
  t.testing.assert_close(cf,(C@f[:,:,None]).squeeze(-1));t.testing.assert_close(tr,C.diagonal(dim1=1,dim2=2).sum(-1,True))
  if shared:full=C
 diff=full-C;off=g-t.diag_embed(g.diagonal(dim1=1,dim2=2));cf,tr=paths.moment(y,off,f)
 t.testing.assert_close(cf,(diff@f[:,:,None]).squeeze(-1));t.testing.assert_close(tr,diff.diagonal(dim1=1,dim2=2).sum(1,True))
 a=paths.encode(v,rgb,perm,True);x=paths.encode(v,rgb[:1],perm,True)[0];p=paths.encode(v,rgb,perm)
 t.testing.assert_close(x,a[0],atol=2e-5,rtol=0)
 t.testing.assert_close((a[:,10]*a[:,2]).sum(-1),(a[:,8]*a[:,2]).sum(-1),atol=2e-6,rtol=0)
 assert paths.PAIRED[7:10]==((8,5),(8,5),(2,8)) and paths.PAIRED[17]==(2,5)
 assert paths.compare(p,x).shape==(21,2) and t.isfinite(a).all()
 print('24 shared, 576 independent, cross contribution, trace, angle, batch independence OK')
