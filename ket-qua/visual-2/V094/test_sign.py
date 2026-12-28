from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-detail-sign/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 q,k=t.randn(2,2,12,49,64,dtype=t.float64)
 delta,null,zero=paths.cross(q,k,perm)
 z=(q@k.mT)/8;z.diagonal(dim1=-2,dim2=-1).zero_()
 t.testing.assert_close(z+delta,z.cosh().log())
 t.testing.assert_close(z+zero,t.zeros_like(z))
 t.testing.assert_close(null,delta[:,:,perm][:,:,:,perm])
 assert t.isfinite(paths.cross(1000*q,k)[0]).all()
 a=paths.encode(v,rgb,perm,True);x=paths.encode(v,rgb[:1],perm,True)[0];p=paths.encode(v,rgb,perm)
 t.testing.assert_close(x,a[0],atol=2e-5,rtol=0)
 t.testing.assert_close((a[:,10]*a[:,2]).sum(-1),(a[:,8]*a[:,2]).sum(-1),atol=2e-6,rtol=0)
 assert paths.PAIRED[7:10]==((8,5),(8,5),(2,8)) and paths.PAIRED[17]==(2,5)
 assert paths.compare(p,x).shape==(21,2) and t.isfinite(a).all()
 t.testing.assert_close(p[0],paths.encode(v,rgb[:1],perm)[0],atol=2e-5,rtol=0)
 old=paths.cross
 paths.cross=lambda *args:tuple(t.zeros_like(x) for x in old(*args))
 for qry,col in [(True,2),(False,5)]:
  g=paths.encode(v,rgb,perm,qry)
  t.testing.assert_close(g[:,8],g[:,col],atol=2e-5,rtol=0)
 print('2401 pairs, two signs, Null, Angle, identity, batch independence OK')
