from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-cls-excess/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 h=t.randn(50,2,3072);h[0,:,0]=100;h[0,:,1]=-100;h[0,:,2]=h[1,:,2]
 e=paths.excess(h);t.testing.assert_close(h[0]-e,h[0].maximum(h[1:].amin(0)).minimum(h[1:].amax(0)),atol=6e-6,rtol=0)
 assert (e[:,0]>0).all() and (e[:,1]<0).all() and (e[:,2]==0).all()
 t.testing.assert_close(e,paths.excess(t.cat([h[:1],h[1:][perm]],0)))
 a=paths.encode(v,rgb,perm,True);p=paths.encode(v,rgb,perm)
 t.testing.assert_close(a[:,:8],p[:,:8]);t.testing.assert_close(a[:,0],t.nn.functional.normalize(v(rgb),dim=-1),atol=2e-5,rtol=0)
 for z,i,query in [(a,2,True),(p,5,False)]:
  t.testing.assert_close(z.norm(dim=-1),t.ones(z.shape[:2]))
  t.testing.assert_close((z[:,i]*(z[:,8]-z[:,10])).sum(-1),t.zeros(2),atol=3e-6,rtol=0)
  t.testing.assert_close(z[0],paths.encode(v,rgb[:1],perm,query)[0],atol=2.e-5,rtol=0)
 assert paths.PAIRED[7:10]==((8,8),(8,5),(2,8)) and paths.PAIRED[13:16]==((9,9),(10,10),(11,11))
 t.testing.assert_close(paths.compare(p,a[0]),t.stack([p[:,j]@a[0,i] for i,j in paths.PAIRED]))
 print('verified range, clipping, invariance, native read, matched angles, batches and cosines')
