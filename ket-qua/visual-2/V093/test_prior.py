from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-cls-prior/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 blocks=v.transformer.resblocks
 x0=t.randn(50,2,768);c=t.randn(1,1,768);y=x0.clone();toks=paths.prior(blocks,c)
 for i,h in enumerate(toks,1):
  c=blocks[i-1](c);t.testing.assert_close(c,h)
  bl=blocks[i];z=bl.ln_1(y);natural=bl(y)
  changed=paths.step(bl,y,h,'prior');target=bl.attn(bl.ln_1(h).expand_as(z[:1]),z,z,need_weights=False)[0]+y[:1]
  t.testing.assert_close(changed[:1],target+bl.mlp(bl.ln_2(target)),rtol=0,atol=1e-5)
  t.testing.assert_close(changed[1:],natural[1:],rtol=0,atol=1e-5)
  y=changed
 a=paths.encode(v,rgb,perm,True);x=paths.encode(v,rgb[:1],perm,True)[0];p=paths.encode(v,rgb,perm)
 t.testing.assert_close(x,a[0],atol=2e-5,rtol=0)
 t.testing.assert_close((a[:,10]*a[:,2]).sum(-1),(a[:,8]*a[:,2]).sum(-1),atol=2e-6,rtol=0)
 assert paths.PAIRED[7:10]==((8,5),(8,5),(2,8)) and paths.PAIRED[17]==(2,5)
 assert paths.compare(p,x).shape==(24,2) and t.isfinite(a).all()
 t.testing.assert_close(p[0],paths.encode(v,rgb[:1],perm)[0],atol=2e-5,rtol=0)
 old=paths.step
 paths.step=lambda bl,y,h,m:bl(y)
 for qry,col in [(True,2),(False,5)]:
  g=paths.encode(v,rgb,perm,qry)
  t.testing.assert_close(g[:,8],g[:,col],atol=2e-5,rtol=0)
 print('checked 9 blocks, independent query, patch identity, null effect, shape and angle')
