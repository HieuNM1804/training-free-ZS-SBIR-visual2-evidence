from pathlib import Path as P
import sys,torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-cls-edge/visual2/image/experiments/one_sketch'
sys.path.insert(0,str(w));import paths as z
from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42);eq=t.testing.assert_close
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
with t.inference_mode():
 x=t.randn(50,2,768);init=t.randn_like(x[:1]);a,b=v.transformer.resblocks[9:11];p=a.ln_1(x)
 def cls(q):return a.attn(q,p,p,average_attn_weights=False)
 _,n=cls(p[:1]);g,f=cls(a.ln_1(init));y=x[:1]+g
 edge,opp,full=z.cls_edge(a,x,init);eq(full[:1],y+a.mlp(a.ln_2(y)))
 for j in [1,19,49]:
  for src,dst,h in [(n,f,edge),(f,n,opp)]:
   u=src.clone();u[:,:,:,j]=0;u=u/u.sum(-1,True)*(1-dst[:,:,:,j:j+1]);u[:,:,:,j]=dst[:,:,:,j]
   vv=t.nn.functional.linear(p,a.attn.in_proj_weight[-768:],a.attn.in_proj_bias[-768:]);y=x[:1]+a.attn.out_proj(z.merge(u@z.heads(vv)))
   eq(h[j-1:j],y+a.mlp(a.ln_2(y)))
  o=a(x);t0=b.ln_1(o);q=t0[j:j+1];k=t.cat((b.ln_1(edge[j-1:j]),t0[1:]))
  for mode,key,val in [('key',k,t0),('value',t0,k),('both',k,k)]:eq(z.relay(b,o,edge,mode)[j:j+1],b.attn(q,key,val,need_weights=False)[0])
 rgb=t.randn(2,3,224,224);perm=t.randperm(49);axis=z.static_axis(v);ph=z.encode(v,rgb,perm,axis);qu=z.encode(v,rgb[:1],perm,axis,True);s=z.compare(ph,qu[0]);assert s.shape==(30,2);eq(s[7],(ph[:,17]*qu[0,17]).sum(1));eq(ph.norm(dim=-1),t.ones(ph.shape[:2]));eq(qu[:,0],t.nn.functional.normalize(v(rgb[:1]),dim=-1));eq(ph[:1,24:],qu[:,24:],rtol=2e-5,atol=2e-5)
 print('conditional CLS, reverse, full, key, value, both, dimensions and native passed')
