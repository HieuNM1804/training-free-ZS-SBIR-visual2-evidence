from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-position-prior/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 bias=paths.position_prior(v); assert bias.shape==(12,49)
 x=v.positional_embedding.clone();x[0]+=v.class_embedding
 init=v.ln_pre(x)[:,None];y=init
 for bl in v.transformer.resblocks[:11]:y=bl(y)
 bl=v.transformer.resblocks[11]
 score=bl.attn(bl.ln_1(init[:1]),bl.ln_1(y[1:]),bl.ln_1(y[1:]),need_weights=True,average_attn_weights=False)[1][0,:,0]
 t.testing.assert_close(score,bias.softmax(-1),rtol=1e-4,atol=1e-6)
 t.testing.assert_close(bias.mean(-1),t.zeros(12),rtol=0,atol=1e-6)
 a=paths.encode(v,rgb,perm,True);x=paths.encode(v,rgb[:1],perm,True)[0];p=paths.encode(v,rgb,perm)
 t.testing.assert_close(x,a[0],atol=2e-5,rtol=0)
 t.testing.assert_close((a[:,10]*a[:,2]).sum(-1),(a[:,8]*a[:,2]).sum(-1),atol=2e-6,rtol=0)
 assert paths.PAIRED[7:10]==((8,5),(8,5),(2,8)) and paths.PAIRED[17]==(2,5)
 assert paths.compare(p,x).shape==(21,2) and t.isfinite(a).all()
 for qry,col in [(True,2),(False,5)]:
  g=paths.encode(v,rgb,perm,qry,prior=t.zeros_like(bias))
  t.testing.assert_close(g[:,8],g[:,col],atol=2e-5,rtol=0)
  t.testing.assert_close(paths.encode(v,rgb,perm,qry,prior=bias),a if qry else p)
 print('MHA, centering, identity, angle, fixed prior, batch OK')
