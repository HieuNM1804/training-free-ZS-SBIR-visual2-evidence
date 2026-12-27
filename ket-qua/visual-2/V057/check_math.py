from pathlib import Path as P
import sys,torch as t,importlib.util as iu
from torch.nn import functional as F
here=P(__file__).resolve().parent
base=here.parents[2]/'.method-worktrees'
w='visual2/image/experiments/one_sketch'
sys.path.insert(0,str(base/'visual2-cls-competition'/w))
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
 assert q.shape==(1,13,512) and f.shape==(3,8,512)
 assert t.equal(f,old.encode(model,photo,perm))
 assert t.equal(q[:,:8],old.encode(model,rgb,perm,True)[:,:8])
 t.testing.assert_close(q.norm(dim=-1),t.ones((1,13)),rtol=0,atol=2e-6)
 assert t.equal(m.compare(f,q[0])[:,[2,0,1]],m.compare(f[[2,0,1]],q[0]))
 assert t.equal(q[:,12],q[:,2])
 logits=t.randn(12,49,50,dtype=t.float64)*3
 g,h,prob=m.competition(logits)
 H=-(prob*prob.log()).sum(-1,True)
 t.testing.assert_close(h,H-H.mean(1,True))
 t.testing.assert_close(g.sigmoid(),logits.softmax(-1)[:,:,:1])
 v=t.randn(12,50,64,dtype=t.float64)
 for delta in (h,-h,h[:,perm],t.zeros_like(h)):
  alt=logits.clone();alt[:,:,:1]+=delta
  goal=alt.softmax(-1)@v
  got=logits.softmax(-1)@v+((g+delta).sigmoid()-g.sigmoid())*(v[:,:1]-prob@v[:,1:])
  t.testing.assert_close(got,goal,atol=1e-12,rtol=0)
 t.testing.assert_close(g+h,logits[:,:,:1]-(prob*logits[:,:,1:]).sum(-1,True)-H.mean(1,True))
 assert t.equal(q,m.encode(model,rgb,perm,True))
 print('V057 synthetic CPU. V052 controls, identity, entropy, conditional proportions, gallery permutation and signed attention effects OK')
