from pathlib import Path as P
import sys,torch as t
from torch.nn import functional as F
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-mean-write/visual2/image/experiments/one_sketch'
sys.path.insert(0,str(w));import paths as z
from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42);eq=t.testing.assert_close
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
with t.inference_mode():
 l,b=v.transformer.resblocks[10:];x,a=t.randn(2,49,1,768);bank=t.randn(12,768)/28;wv=b.attn.in_proj_weight[1536:];identity=lambda x:x
 calc=lambda v,chunk:z.cross_read(x,v,l,b,bank,wv,identity,chunk)
 h=calc(a,7);eq(h,calc(a,5),rtol=3e-5,atol=2e-6)
 perm=t.randperm(49);eq(h[0],calc(a[perm],7)[0],rtol=3e-5,atol=2e-6)
 m=l.mlp(l.ln_2(x[:,None]+a[None]));u=b.ln_1(x[:,None]+m).squeeze(2)
 def ref(keys,values):
  weights=(bank@keys.reshape(-1,768).T).softmax(-1)
  values=F.linear(values,wv).reshape(-1,12,64)
  return t.stack([weights[k]@values[:,k] for k in range(12)]).reshape(1,768)
 avg=u.mean(1);early=b.ln_1(x+m.mean(1))
 for y,f in zip(h,[ref(u,u),ref(u,u.roll(24,1)),ref(avg,avg),ref(early,early)]):eq(y,f,rtol=3e-5,atol=2e-6)
 const=calc(a[:1].expand_as(a),7)
 for y in const:eq(y,const[0],atol=1e-5,rtol=1e-5)
 axis=z.static_axis(v);rgb=t.randn(2,3,224,224);q=z.encode(v,rgb[:1],perm,axis,True);p=z.encode(v,rgb,perm,axis);eq(q[:,17:19],p[:1,17:19],rtol=3e-5,atol=2e-5);eq(p.norm(dim=-1),t.ones(p.shape[:2]));eq(q[:,0],F.normalize(v(rgb[:1]),dim=-1));eq((p[:,1]*(p[:,3]-p[:,17])).sum(-1),t.zeros(2),atol=3e-6,rtol=0)
 scores=z.compare(p,q[0]);assert scores.shape==(28,2);eq(scores[7],scores[9]);eq(scores[7],(p[:,17]*q[0,2]).sum(-1));eq(scores[19],(p[:,21]*q[0,2]).sum(-1))
print('OK V119 direct, rolled, both means, constant, chunk and donor order, unit, native CLIP, angle and scores')
