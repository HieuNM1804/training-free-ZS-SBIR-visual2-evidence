from pathlib import Path as P
import sys,torch as t,importlib.util as iu
from torch.nn import functional as F
here=P(__file__).resolve().parent
base=here.parents[2]/'.method-worktrees'
w='visual2/image/experiments/one_sketch'
sys.path.insert(0,str(base/'visual2-frame-residual'/w))
import paths as m
from visual import VisionTransformer
spec=iu.spec_from_file_location('prior',base/'visual2-read-write-pair'/w/'paths.py')
old=iu.module_from_spec(spec)
spec.loader.exec_module(old)
t.set_num_threads(2)
t.manual_seed(42)
with t.inference_mode():
 model=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
 perm=t.randperm(49)
 rgb=t.randn(1,3,224,224)
 photo=t.randn(3,3,224,224)
 m.frame(model)
 q=m.encode(model,rgb,perm,True);f=m.encode(model,photo,perm)
 a=m.compare(f,q);b=old.compare(old.encode(model,photo,perm),old.encode(model,rgb,perm,True)[0])
 cols=[0,1,2,3,4,5,6,12,17,18];assert t.equal(a[cols],b[cols])
 assert a.shape==(21,3) and t.isfinite(a).all()
 for small,large in (q,f):
  assert small.shape[1:]==(10,512) and large.shape[1:]==(7,3072)
  for val in [small,large]:t.testing.assert_close(val.norm(dim=-1),t.ones(val.shape[:2]),rtol=0,atol=2e-6)
  t.testing.assert_close(large[:,5]@model.tight,t.zeros_like(small[:,8]),atol=2e-6,rtol=0)
  t.testing.assert_close(F.normalize(large[:,0]@model.tight),small[:,8],atol=2e-6,rtol=0)
 t.testing.assert_close(a[1],(f[1][:,1]*q[1][:,1]).sum(-1),atol=2e-6,rtol=0)
 assert t.equal(a[:,[2,0,1]],m.compare(tuple(x[[2,0,1]] for x in f),q))
 print('V056 synthetic only. V055 controls, single dot products, norms, cosine isometry, reconstruction, tail orthogonality and gallery permutation OK')
