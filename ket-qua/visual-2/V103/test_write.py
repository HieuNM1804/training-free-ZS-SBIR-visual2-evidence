from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-isotropic-write/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 dirs=paths.directions(v)
 t.testing.assert_close(dirs.norm(dim=-1),t.ones(3))
 t.testing.assert_close(dirs,paths.directions(v,64),atol=1.e-5,rtol=0)
 a=paths.encode(v,rgb,perm,dirs,True);p=paths.encode(v,rgb,perm,dirs)
 t.testing.assert_close(a[:,:8],p[:,:8]);t.testing.assert_close(a[0],paths.encode(v,rgb[:1],perm,dirs,True)[0],atol=2.e-5,rtol=0)
 for z,i in [(a,2),(p,5)]:
  t.testing.assert_close(z.norm(dim=-1),t.ones(z.shape[:2]))
  t.testing.assert_close((z[:,8]*dirs[0]).sum(-1),t.zeros(2),atol=1e-6,rtol=0)
  t.testing.assert_close((z[:,i]*(z[:,8]-z[:,10])).sum(-1),t.zeros(2),atol=2e-6,rtol=0)
 assert paths.PAIRED[12]==paths.PAIRED[16]==(2,3) and paths.PAIRED[17]==(2,5)
 t.testing.assert_close(paths.compare(p,a[0]),t.stack([p[:,j]@a[0,i] for i,j in paths.PAIRED]))
 print('quadrature, projection, matched angle, batch and cosine tests passed')
