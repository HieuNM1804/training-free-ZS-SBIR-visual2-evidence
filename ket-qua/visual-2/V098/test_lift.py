from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-layout-norm/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 X=t.randn(3,49,512,dtype=t.float64)
 U=t.nn.functional.normalize(X.sum(1),dim=-1)
 for V in (U,-U,t.nn.functional.normalize(t.randn_like(U),dim=-1)):
  Y=paths.transport(X,U,V);T=X/X.sum(1).norm(dim=1)[:,None,None]
  t.testing.assert_close(Y@Y.mT,T@T.mT);t.testing.assert_close(Y.sum(1),V)
 a=paths.encode(v,rgb,perm,True);p=paths.encode(v,rgb,perm)
 assert a.shape==(2,20,512) and p.shape==(2,15,512)
 def code(Z,i):
  if i<8:return t.nn.functional.pad(Z[:,i],(0,1025))
  last=Z[:,14,:1] if Z is p and i==8 else Z.new_zeros(len(Z),1)
  return t.cat([Z[:,i:i+3].flatten(1),last],1)
 t.testing.assert_close(p[:,8]*8,p[:,5]);t.testing.assert_close(t.nn.functional.normalize(p[:,8:11].flatten(1),dim=1),p[:,11:14].flatten(1))
 for Z,query in [(a,True),(p,False)]:
  t.testing.assert_close(Z[:1],paths.encode(v,rgb[:1],perm,query),atol=2e-5,rtol=0)
  for k in range(8,20 if query else 14,3):
   t.testing.assert_close(code(Z,k).norm(dim=1),t.ones(2))
   t.testing.assert_close(t.nn.functional.normalize(Z[:,k],dim=1),Z[:,2 if query else 5],atol=2e-5,rtol=0)

 for k in range(2):
  cos=paths.compare(p,a[k]);assert cos.shape==(21,2)
  for row,(i,j) in enumerate(paths.PAIRED):
   t.testing.assert_close(cos[row],t.nn.functional.cosine_similarity(code(p,j),code(a,i)[k:k+1]),atol=2.e-6,rtol=0)
  t.testing.assert_close(cos[17],t.nn.functional.cosine_similarity(p[:,8],a[k,8][None]),atol=2.e-6,rtol=0)
  t.testing.assert_close(cos[7]+cos[15],2*(p[:,8]*a[k,8]).sum(-1),atol=2.e-6,rtol=0)
 print('21 direct cosines, rotation, Gram, zero-position and controls OK')
