from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-affine-query/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 b=v.transformer.resblocks[11];F=t.nn.functional
 b.ln_1.bias.normal_();b.attn.in_proj_bias.normal_()
 wq=b.attn.in_proj_weight.chunk(3)[0];bq=b.attn.in_proj_bias.chunk(3)[0]
 q=F.linear(b.ln_1.bias,wq,bq)
 t.testing.assert_close(q,F.linear(b.ln_1(t.zeros_like(bq)),wq,bq))
 u=t.randn_like(bq)
 t.testing.assert_close(F.linear(b.ln_1(u),wq,bq)-q,F.linear(b.ln_1(u)-b.ln_1.bias,wq),atol=3e-6,rtol=1e-5)
 q=q.view(12,64);t.testing.assert_close(paths.shift(q).norm(dim=1),q.norm(dim=1))
 a=paths.encode(v,rgb,perm,True);x=paths.encode(v,rgb[:1],perm,True)[0];p=paths.encode(v,rgb,perm)
 t.testing.assert_close(x,a[0],atol=2e-5,rtol=0)
 t.testing.assert_close((a[:,10]*a[:,1]).sum(1),(a[:,8]*a[:,1]).sum(1),atol=2e-6,rtol=0)
 assert paths.compare(p,x).shape==(21,2) and t.isfinite(a).all()
 print('affine query, residual decomposition, shift norms, angle, batch independence OK')
