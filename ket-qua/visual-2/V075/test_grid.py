from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-position-quantiles/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 photos=paths.encode(v,rgb,perm);assert photos.shape==(2,14,512)
 for z in [t.zeros_like(rgb),rgb.clone(),rgb*0.]:
  if z is not None and float(z.abs().sum())==0 and z is not rgb:z[1,:,:32,:32]=rgb[1,:,:32,:32]
  a=paths.encode(v,z,perm,True);x=paths.encode(v,z[:1],perm,True)[0]
  t.testing.assert_close(x,a[0],atol=2e-5,rtol=0)
  if not z[0].any():t.testing.assert_close(x[8],x[2],atol=2e-5,rtol=0)
  t.testing.assert_close((a[:,10]*a[:,2]).sum(1),(a[:,8]*a[:,2]).sum(1),atol=2e-6,rtol=0)
  y=paths.compare(photos,x);assert y.shape==(21,2) and t.isfinite(y).all()
 print('grid controls OK')
