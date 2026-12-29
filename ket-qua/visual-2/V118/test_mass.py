from pathlib import Path as P
import sys,torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-head-mass/visual2/image/experiments/one_sketch'
sys.path.insert(0,str(w));import paths as z
from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42);eq=t.testing.assert_close
a=t.randn(3,12,49,dtype=t.double).softmax(-1);b=t.randn_like(a).softmax(-1);perm=t.randperm(49)
c=z.balance(a,b);eq(c.sum(1),b.sum(1));eq(c.sum(2),a.sum(2));eq(z.balance(b,b),b);eq(z.balance(c,a),a);eq(z.balance(a[:,:,perm],b[:,:,perm]),c[:,:,perm])
l=(a/c).log();eq(l-l.mean(2,True),(l-l.mean(2,True)).mean(1,True).expand_as(l))
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 axis=z.static_axis(v);q=z.encode(v,rgb,perm,axis,True);p=z.encode(v,rgb,perm,axis);eq(q[:,17:],p[:,17:]);eq(q[:,0],t.nn.functional.normalize(v(rgb),dim=-1));eq(q.norm(dim=-1),t.ones(q.shape[:2]));eq((q[:,1]*(q[:,17]-q[:,19])).sum(-1),t.zeros(2),atol=3.e-6,rtol=0);eq(q[:1],z.encode(v,rgb[:1],perm,axis,True),atol=2.e-5,rtol=0)
 s=z.compare(p,q[0]);assert s.shape==(28,2);eq(s[7],(q[0,17]*p[:,17]).sum(-1));assert (s[7]-s[1]).abs().max()>1e-6
print('mass, odds, inverse, permutation, angle, native, batch, sides and cosine passed')
