from pathlib import Path as P
import sys,torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-neuron-pool/visual2/image/experiments/one_sketch'
sys.path.insert(0,str(w));import paths as z
from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42);eq=t.testing.assert_close
h=t.randn(2,49,33,dtype=t.double);a=t.randn(2,12,49,dtype=t.double).softmax(-1);perm=t.randperm(49)
d=z.moment(h,a);eq(z.moment(h,a,1),t.zeros_like(d));eq(z.moment(h[:,perm],a[:,:,perm]),d);eq(z.moment(-h,a),-d)
eq(z.moment(h[:,:1].expand_as(h),a),t.zeros_like(d));eq(z.moment(h,a),t.stack([t.stack([((x.relu().square()*b[:,None]).sum(0)).sqrt()-(((-x).relu().square()*b[:,None]).sum(0)).sqrt()-b@x for b in A]) for x,A in zip(h,a)]))
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 axis=z.static_axis(v);q=z.encode(v,rgb,perm,axis,True);p=z.encode(v,rgb,perm,axis);eq(q[:,17:],p[:,17:]);eq(q[:,21],q[:,1]);eq(q[:,0],t.nn.functional.normalize(v(rgb),dim=-1));eq(q.norm(dim=-1),t.ones(q.shape[:2]));eq((q[:,1]*(q[:,17]-q[:,19])).sum(-1),t.zeros(2),atol=3.e-6,rtol=0);eq(q[:1],z.encode(v,rgb[:1],perm,axis,True),atol=2.e-5,rtol=0)
 s=z.compare(p,q[0]);assert s.shape==(27,2);eq(s[7],(q[0,17]*p[:,17]).sum(-1));eq(s[19],s[1]);assert (s[7]-s[1]).abs().max()>1e-6
print('moment, permutation, signs, constant, linear, angle, native, batch, sides and cosine passed')
