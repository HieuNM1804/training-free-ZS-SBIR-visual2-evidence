from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-relative-cross/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 def rand(*dims):return t.randn(*dims,dtype=t.float64)
 u,v1=rand(2,3,49,4);q,k=rand(2,2,3,49,4);a=rand(2,49,1)
 delta,null,zero=paths.cross(q,k,u,v1,a,perm)
 xy=[divmod(i,7) for i in range(49)]
 from collections import defaultdict
 ids=defaultdict(list)
 for i,(x,y) in enumerate(xy):
  for j,(l,m) in enumerate(xy):ids[l-x,m-y].append((i,j))
 assert len(ids)==169
 c=q-a[:,None]*u;d=k-a[:,None]*v1
 for pairs in ids.values():
  i,j=map(list,zip(*pairs))
  for diff,ind in [(delta,t.arange(49)),(null,perm)]:
   su=u[:,ind[i]].mean(1,True)*a[:,None,i]
   sv=v1[:,ind[j]].mean(1,True)*a[:,None,j]
   exact=((su*d[:,:,j]+sv*c[:,:,i]).sum(-1))/8
   t.testing.assert_close(diff[:,:,i,j]-zero[:,:,i,j],exact)
 t.testing.assert_close(delta[:,:,0,48],t.zeros_like(delta[:,:,0,48]))
 t.testing.assert_close(delta[:,:,48,0],t.zeros_like(delta[:,:,48,0]))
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
 print('2401 pairs, 169 offsets, Null, Angle, identity, batch independence OK')
