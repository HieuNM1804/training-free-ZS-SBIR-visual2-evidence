from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-tail-denominator/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 a=paths.encode(v,rgb,perm);assert a.shape==(2,14,512)
 for j in (10,):t.testing.assert_close((a[:,j]*a[:,1]).sum(1),(a[:,8]*a[:,1]).sum(1),atol=2e-6,rtol=0)
 x=paths.encode(v,rgb[:1],perm,True)[0];t.testing.assert_close(a[0],x,rtol=0,atol=2.e-5)
 assert paths.compare(a,x).shape==(21,2);print('21 cosines, shape, batch invariance and angular controls OK')
