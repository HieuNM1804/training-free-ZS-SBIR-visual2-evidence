from pathlib import Path as P
import sys,torch as t,importlib.util as iu
from torch.nn import functional as F
here=P(__file__).resolve().parent
base=here.parents[2]/'.method-worktrees'
w='visual2/image/experiments/one_sketch'
sys.path.insert(0,str(base/'visual2-read-write-pair'/w))
import paths as m
from visual import VisionTransformer
spec=iu.spec_from_file_location('prior',base/'visual2-position-pair'/w/'paths.py')
old=iu.module_from_spec(spec)
spec.loader.exec_module(old)
t.set_num_threads(2)
t.manual_seed(42)
with t.inference_mode():
 model=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
 perm=t.randperm(49)
 rgb=t.randn(1,3,224,224)
 photo=t.randn(3,3,224,224)
 q=m.encode(model,rgb,perm,True)
 f=m.encode(model,photo,perm,False)
 assert q.shape==(1,8,512) and f.shape==(3,13,512)
 assert t.equal(q,old.encode(model,rgb,perm,True)[:,:8])
 assert t.equal(f[:,:8],old.encode(model,photo,perm))
 t.testing.assert_close(f.norm(dim=-1),t.ones((3,13)),rtol=0,atol=2e-6)
 scores=m.compare(f,q[0]);assert scores.shape==(21,3)
 assert t.equal(scores[:,[2,0,1]],m.compare(f[[2,0,1]],q[0]))
 assert t.equal(scores[8],scores[2])
 assert t.equal(scores,m.compare(m.encode(model,photo,perm),q[0]))
 layer=model.transformer.resblocks[-1];W=layer.mlp.c_proj.weight
 axis=f[:,3];v=axis@model.proj.T*model.ln_post.weight
 a=m.center(v)@W;b=axis@((m.center(W.T)*model.ln_post.weight)@model.proj).T
 t.testing.assert_close(a,b,rtol=2e-5,atol=3e-6)
 print('V055 synthetic only. Old controls, unit norms, photo order, Qproj and signs formula OK')
