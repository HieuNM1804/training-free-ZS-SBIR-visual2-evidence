from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-order-mass/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 y=t.randn(2,12,49,dtype=t.double);z=t.randn_like(y)
 t.testing.assert_close(paths.order(y,y),y)
 t.testing.assert_close(paths.order(t.zeros_like(y),z),z.sort(-1).values)
 out=paths.order(y,z)
 t.testing.assert_close(out.gather(-1,y.argsort(-1)),z.sort(-1).values)
 t.testing.assert_close(out.softmax(-1).sort(-1).values,z.softmax(-1).sort(-1).values)
 t.testing.assert_close(paths.order(y[:,:,perm],z[:,:,perm]),out[:,:,perm])
 a=paths.encode(v,rgb,perm,True);x=paths.encode(v,rgb[:1],perm,True)[0];p=paths.encode(v,rgb,perm)
 t.testing.assert_close(x,a[0],atol=2e-5,rtol=0)
 t.testing.assert_close((a[:,10]*a[:,1]).sum(1),(a[:,8]*a[:,1]).sum(1),atol=2e-6,rtol=0)
 assert paths.compare(p,x).shape==(21,2) and t.isfinite(a).all()
 print('order, mass, ties, permutation, angle, batch independence OK')
