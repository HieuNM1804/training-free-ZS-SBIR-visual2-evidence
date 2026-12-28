from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-hidden-increment/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 T=paths.polar(v);t.testing.assert_close(T.T@T,t.eye(512),rtol=0,atol=2e-6)
 a=paths.encode(v,rgb,perm,T);assert a.shape==(2,4096+10*3072)
 b=a[:,:4096].split(512,1)+a[:,4096:].split(3072,1)
 for j in (14,15):
  c=b[15-j];t.testing.assert_close(b[j]@b[j].T,c@c.T,rtol=0,atol=2e-6)
 t.testing.assert_close((b[10]*b[12]).sum(1),(b[8]*b[12]).sum(1),atol=2e-6,rtol=0)
 for h in b:t.testing.assert_close(h.norm(dim=1),t.ones(2),rtol=0,atol=3e-6)
 x=paths.encode(v,rgb[:1],perm,T,True)[0];t.testing.assert_close(x,a[0],rtol=0,atol=2e-5)
 y=paths.compare(a,x);assert y.shape==(23,2) and t.isfinite(y).all();print('23 cosines, isometry, angle, and example independence passed')
