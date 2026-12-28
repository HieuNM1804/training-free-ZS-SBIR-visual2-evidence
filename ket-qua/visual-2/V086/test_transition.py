from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-cls-transition/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 L=t.randn(2,12,50,50,dtype=t.double)
 A=L.softmax(-1);i=t.cat([t.zeros(1,dtype=t.long),perm+1])
 M=paths.transition(L,perm)
 closed=A[:,:,1:,1:]+A[:,:,1:,:1]@A[:,:,:1,1:]/(1-A[:,:,:1,:1])
 t.testing.assert_close(M[0],closed)
 for H in M:
  assert H.min()>=0
  t.testing.assert_close(H.sum(-1),t.ones_like(H[...,0]))
 t.testing.assert_close(paths.transition(L[:,:,i][:,:,:,i],perm)[0],M[0][:,:,perm][:,:,:,perm])
 L[:,:,0,0]=1e4
 t.testing.assert_close(paths.transition(L,perm)[0],M[0])
 a=paths.encode(v,rgb,perm,True);x=paths.encode(v,rgb[:1],perm,True)[0];p=paths.encode(v,rgb,perm)
 t.testing.assert_close(x,a[0],atol=2e-5,rtol=0)
 t.testing.assert_close(a[:,8:],p[:,8:]);t.testing.assert_close((a[:,10]*a[:,1]).sum(-1),(a[:,8]*a[:,1]).sum(-1),atol=2e-6,rtol=0)
 assert paths.PAIRED[7:10]==((8,8),(8,1),(1,8)) and paths.PAIRED[17]==(2,5)
 assert paths.compare(p,x).shape==(21,2) and t.isfinite(a).all()
 print('closed form, unit mass, permutation, saturated CLS, angle, batch independence OK')
