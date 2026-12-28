from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-joint-tail/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 blocks=v.transformer.resblocks
 y=t.randn(50,2,768);token=t.randn(1,1,768)
 for i in range(1,11):
  token=blocks[i-1](token);b=blocks[i];z=b.ln_1(y)
  shift=lambda m:paths.shift(b,z,token,m,perm)
  d=shift('spatial');full=shift('full')
  t.testing.assert_close(d.mean(-1),t.zeros(2,12),atol=2e-6,rtol=0)
  t.testing.assert_close(d+shift('mean'),full)
  t.testing.assert_close(shift('null'),d[:,:,perm]);t.testing.assert_close(shift('reverse'),-d)
  keys=t.cat([b.ln_1(token).expand_as(z[:1]),z[1:]],0)
  target=b.attn(z,keys,z,need_weights=False)[0]
  actual=paths.attend(b,z,full)
  t.testing.assert_close(actual[1:],target[1:],rtol=0,atol=1e-5)
  t.testing.assert_close(actual[0],b.attention(z)[0],rtol=0,atol=1e-5)
  y=b(y)
 a=paths.encode(v,rgb,perm,True);x=paths.encode(v,rgb[:1],perm,True)[0];p=paths.encode(v,rgb,perm)
 t.testing.assert_close(x,a[0],atol=2e-5,rtol=0)
 t.testing.assert_close((a[:,10]*a[:,2]).sum(-1),(a[:,8]*a[:,2]).sum(-1),atol=2e-6,rtol=0)
 assert paths.PAIRED[7:10]==((8,5),(8,5),(2,8)) and paths.PAIRED[17]==(2,5)
 assert paths.compare(p,x).shape==(23,2) and t.isfinite(a).all()
 t.testing.assert_close(p[0],paths.encode(v,rgb[:1],perm)[0],atol=2e-5,rtol=0)
 t.testing.assert_close(paths.compare(p,x)[22],p[:,9]@x[14])
 print('passed 10 gate decompositions, full key, CLS, cosine, angle, batch')
