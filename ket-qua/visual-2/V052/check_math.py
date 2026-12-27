from pathlib import Path as P
import sys,torch as t,importlib.util as iu
from torch.nn import functional as F
here=P(__file__).resolve().parent
base=here.parents[2]/'.method-worktrees'
w='visual2/image/experiments/one_sketch'
sys.path.insert(0,str(base/'visual2-position-pair'/w))
import paths as m
from visual import VisionTransformer
spec=iu.spec_from_file_location('prior',base/'visual2-opposed-updates'/w/'paths.py')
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
 x=model.conv1(rgb).flatten(2).transpose(1,2)
 pos=model.positional_embedding[1:]
 pre=(x+pos).transpose(0,1)
 start=model.ln_pre(pre)
 layer=model.transformer.resblocks[0]
 e=m.pospart(pre,start,pos,model.ln_pre,layer.ln_1)
 def affine(y,obs,ln):
  return m.center(y)*t.rsqrt(obs.var(-1,unbiased=False,keepdim=True)+ln.eps)*ln.weight+ln.bias
 rem=affine(x.transpose(0,1)+pos.mean(0),pre,model.ln_pre)
 z=layer.ln_1(start)
 t.testing.assert_close(affine(rem,start,layer.ln_1)+e,z,rtol=1e-5,atol=2e-6)
 print('Synthetic only. V050 controls, photo order, unit vectors and two LayerNorm components OK')
 w=layer.attn.in_proj_weight
 b=layer.attn.in_proj_bias
 def qk(a):return F.linear(a,w[:1536],b[:1536]).reshape(49,2,12,64).permute(1,2,0,3).unbind(0)
 def L(a,b):return qk(a)[0]@qk(b)[1].transpose(1,2)/8
 p=m.position_logits(e,w)
 t.testing.assert_close(p,L(z,z)-L(z-e,z)-L(z,z-e)+L(z-e,z-e),atol=2.e-6,rtol=1.e-5)
 pair=p-p.mean(1,keepdim=True)
 logits=t.randn(12,50,50);logits[:,1:,1:]=L(z,z)
 a=logits[:,1:].softmax(-1)
 for u in (pair,-pair,p.mean(1,True),pair[:,perm][:,:,perm],pair*0):
  y=m.patch_weights(logits,u)
  t.testing.assert_close(y[:,:,0],a[:,:,0],atol=1e-7,rtol=0)
  t.testing.assert_close(y.sum(-1),t.ones(12,49),atol=4e-7,rtol=0)
  t.testing.assert_close(y[:,:,1:].log().diff(),a[:,:,1:].log().diff()-u.diff(),atol=2e-6,rtol=1e-5)
 t.testing.assert_close(y,a,atol=1e-7,rtol=0)
 different=m.encode(model,photo[:1],perm,True)
 assert not t.equal(q,different)
 assert t.equal(q,m.encode(model,rgb,perm,True))
 print('Synthetic joint logits, A-B-A, odds, CLS, unit mass and identity OK')
