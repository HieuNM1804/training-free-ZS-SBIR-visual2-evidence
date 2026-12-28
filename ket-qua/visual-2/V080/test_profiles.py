from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-head-quantiles/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 y=t.randn(2,12,49,dtype=t.double).softmax(-1)
 avg,fw,bw,shared=paths.profiles(y);rank=y.argsort(-1);sorted_weights=y.sort(-1).values
 t.testing.assert_close(avg.gather(-1,rank),sorted_weights.mean(1,True).expand_as(y))
 t.testing.assert_close(fw.gather(-1,rank),sorted_weights.roll(1,1))
 t.testing.assert_close(bw.gather(-1,rank),sorted_weights.roll(-1,1))
 t.testing.assert_close(shared,y.mean(1,True).expand_as(y))
 for a,b in zip(paths.profiles(y),paths.profiles(y[:,:,perm])):
  t.testing.assert_close(a[:,:,perm],b)
  t.testing.assert_close(a.sum(-1),t.ones_like(a[...,0]))
 t.testing.assert_close(paths.profiles(avg)[0],avg)
 assert paths.PAIRED[7]==paths.PAIRED[8]==(8,1) and paths.PAIRED[20]==(8,8)
 a=paths.encode(v,rgb,perm,True);x=paths.encode(v,rgb[:1],perm,True)[0];p=paths.encode(v,rgb,perm)
 t.testing.assert_close(x,a[0],atol=2e-5,rtol=0)
 t.testing.assert_close((a[:,10]*a[:,1]).sum(1),(a[:,8]*a[:,1]).sum(1),atol=2e-6,rtol=0)
 assert paths.compare(p,x).shape==(21,2) and t.isfinite(a).all()
 print('rank, mass, control heads, permutation, angle, batch independence OK')
