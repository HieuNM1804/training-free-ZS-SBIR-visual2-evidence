from pathlib import Path as P
import sys,torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-power-match/visual2/image/experiments/one_sketch'
sys.path.insert(0,str(w));import paths as z
from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42);eq=t.testing.assert_close
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
with t.inference_mode():
 import ast
 modes=ast.literal_eval(next(x[6:] for x in (w/'worker.py').read_text().splitlines() if x.startswith('MODES=')))
 assert len(modes)==len(z.PAIRED)==len(set(modes))==51
 F=t.nn.functional
 rgb=t.randn(2,3,224,224);perm=t.randperm(49);axis=z.static_axis(v)
 ph=z.encode(v,rgb,perm,axis);qu=z.encode(v,rgb[:1],perm,axis,True);s=z.compare(ph,qu[0])
 assert s.shape==(51,2);eq(s[7],(ph[:,20]*qu[0,20]).sum(1));eq(ph.norm(dim=-1),t.ones(ph.shape[:2]));eq(qu[:,0],F.normalize(v(rgb[:1]),dim=-1));eq(ph[:1,24:],qu[:,24:],rtol=2e-5,atol=2e-5)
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
 print('Native, 49-token, angle, Hadamard, power, inverse, batch and 51 modes OK')
