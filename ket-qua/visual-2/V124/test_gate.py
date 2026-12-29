from pathlib import Path as P
import sys,torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-query-agreement/visual2/image/experiments/one_sketch'
sys.path.insert(0,str(w));import paths as z
from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42);eq=t.testing.assert_close
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
with t.inference_mode():
 import ast
 modes=ast.literal_eval(next(x[6:] for x in (w/'worker.py').read_text().splitlines() if x.startswith('MODES=')))
 assert len(modes)==len(z.PAIRED)==len(set(modes))==66
 F=t.nn.functional
 rgb=t.randn(2,3,224,224);perm=t.randperm(49);axis=z.static_axis(v)
 ph=z.encode(v,rgb,perm,axis);qu=z.encode(v,rgb[:1],perm,axis,True);s=z.compare(ph,qu[0])
 assert s.shape==(66,2);eq(s[7],(ph[:,33]*qu[0,33]).sum(1));eq(ph.norm(dim=-1),t.ones(ph.shape[:2]));eq(qu[:,0],F.normalize(v(rgb[:1]),dim=-1));eq(ph[:1,24:33],qu[:,24:33],rtol=2e-5,atol=2e-5)
 x=v.conv1(rgb).flatten(2).transpose(1,2);x=v.ln_pre(t.cat([v.class_embedding.expand(2,1,-1),x],1)+v.positional_embedding).transpose(0,1);init=x[:1]
 for a in v.transformer.resblocks[:11]:x=a(x)
 b=v.transformer.resblocks[-1];u=b.ln_1(x);att=b.attn
 read=lambda s:F.normalize(v.ln_post(s)@v.proj,dim=-1)
 for j,h in enumerate([u[:1],b.ln_1(init)]):
  msg=att(h,u[1:],u[1:],need_weights=False)[0][0];e=msg+x[0];eq(ph[:,17+j],read(e+b.mlp(b.ln_2(e))))
 for a,k in [(ph,5),(qu,2)]:
  u=a[:,k];eq(z.hadamard(z.hadamard(u)),u);eq(a[:,20],z.ssr(u));eq(a[:,21],z.hadamard(z.ssr(z.hadamard(u))))
  eq((u*a[:,22]).sum(-1),(u*a[:,20]).sum(-1));eq(z.ssr(a[:,23]),u)
  for j,l in enumerate([17,18,19,1]):eq(a[:,25+j],z.ssr(a[:,l]))
 y=t.randn(2,768);O=att.out_proj.weight;g=v.ln_post.weight
 a=z.head_writes(y,O,g,v.proj);eq(a.sum(1),(z.center(F.linear(y,O))*g)@v.proj,atol=1e-5,rtol=1e-5)
 w=z.attenuation(a.square().sum(1));eq(z.attenuation(a.flip(1).square().sum(1)),w)
 eq(z.attenuation(w*0),t.ones_like(w));eq(ph[:1,39:],qu[:,39:],rtol=2e-5,atol=2e-5)
 for a,k in [(ph,5),(qu,2)]:
  u=a[:,k];eq((u*a[:,33]).sum(-1),(u*a[:,35]).sum(-1));assert (a[:,33]!=u).any()
 print('66 modes OK including head sum, zero delta, normalization, rotation, single sketch and batch')
