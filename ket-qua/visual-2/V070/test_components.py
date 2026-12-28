from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-readout-components/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 a=paths.encode(v,rgb,perm);assert a.shape==(2,46,512)
 for j,k in [(1,15),(8,41),(9,15),(10,45),(11,44),(12,14),(13,40)]:t.testing.assert_close(a[:,j],a[:,k],atol=2e-6,rtol=0)
 assert paths.compare(a,a[0]).shape==(53,2)
 print('53 modes OK')
