from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-norm-replay/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 N,F=t.randn(2,2,12,64,dtype=t.float64)
 for A,B in ((N,F),(F,N)):
  h=paths.with_length(A,B)
  t.testing.assert_close(h.norm(dim=-1),B.norm(dim=-1))
  t.testing.assert_close(t.nn.functional.normalize(h,dim=-1),t.nn.functional.normalize(A,dim=-1))
  t.testing.assert_close(paths.with_length(A,0*B),A)
  t.testing.assert_close(paths.with_length(0*A,B),0*A)
 a=paths.encode(v,rgb,perm,True);p=paths.encode(v,rgb,perm)
 t.testing.assert_close(a[:,:14],p)
 g,rel=paths.scales(F,N)
 t.testing.assert_close(g*rel,N.norm(dim=-1,keepdim=True)/F.norm(dim=-1,keepdim=True))
 t.testing.assert_close(rel.log().mean(1),t.zeros_like(rel[:,0]))
 t.testing.assert_close(a[0],paths.encode(v,rgb[:1],perm,True)[0],atol=2e-5,rtol=0)
 t.testing.assert_close((a[:,10]*a[:,1]).sum(-1),(a[:,8]*a[:,1]).sum(-1),atol=2e-6,rtol=0)
 assert paths.PAIRED[7:10]==((8,8),(8,1),(1,8)) and paths.PAIRED[20:25]==((13,13),(11,1),(1,11),(13,1),(1,13))
 t.testing.assert_close(paths.compare(p,a[0]),t.stack([p[:,j]@a[0,i] for i,j in paths.PAIRED]))
 print('query directions, norms, zero, angle, batch and 27 cosines checked')
