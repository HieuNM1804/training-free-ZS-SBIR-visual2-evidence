from pathlib import Path as P
import torch as t,sys
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-tangent-support/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(3,3,224,224)
with t.inference_mode():
 a=paths.encode(v,rgb,perm);x=paths.encode(v,rgb[:1],perm,True)[0];scores=paths.compare(a,x)
 assert a.shape==(3,4096+7*17160) and scores.shape==(21,3) and t.isfinite(scores).all()
 t.testing.assert_close(a[:1],paths.encode(v,rgb[:1],perm),atol=2e-5,rtol=0)
 u=t.nn.functional.normalize(t.randn(3,49,512),dim=-1);weights=t.rand(3,49)
 def manual(z):
  y=z.view(3,49,8,64);return t.cat((y,t.full_like(y[:,:,:,:1],8**-.5)),3)
 z=manual(u);m=t.einsum('bn,bnhj,bnhk->bhjk',weights,z,z).flatten(1);e=t.nn.functional.normalize(m,dim=-1)
 f=paths.lift(u,weights);t.testing.assert_close(f@f.T,e@e.T,atol=2e-6,rtol=0)
 print('21 modes, batch independence, Frobenius equivalence passed',float((f@f.T-e@e.T).abs().max()))
