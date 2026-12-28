from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-edge-separation/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 X=t.randn(50,2,8,dtype=t.float64); Y=t.randn_like(X)
 masks=paths.graph(perm);assert masks.sum((1,2)).tolist()==[168,168,2352]
 V=t.nn.functional.normalize(paths.center(Y[1:].transpose(0,1)),dim=-1)
 d=paths.separate(X,Y,masks);a=paths.angles(X[1:].transpose(0,1))
 for g,z in zip(masks,d):
  exact=t.zeros_like(z)
  for i,j in g.nonzero().tolist():
   dot=(V[:,i]*V[:,j]).sum(-1,True)
   exact[:,i]+=(a[:,i,j,None]-dot.acos()).relu()*t.nn.functional.normalize(dot*V[:,i]-V[:,j],dim=-1)/(2*g.sum(-1).max())
  t.testing.assert_close(z,exact)
 a=paths.encode(v,rgb,perm,True);x=paths.encode(v,rgb[:1],perm,True)[0];p=paths.encode(v,rgb,perm)
 t.testing.assert_close(x,a[0],atol=2e-5,rtol=0)
 t.testing.assert_close((a[:,10]*a[:,2]).sum(-1),(a[:,8]*a[:,2]).sum(-1),atol=2e-6,rtol=0)
 assert paths.PAIRED[7:10]==((8,5),(8,5),(2,8)) and paths.PAIRED[17]==(2,5)
 assert paths.compare(p,x).shape==(21,2) and t.isfinite(a).all()
 t.testing.assert_close(p[0],paths.encode(v,rgb[:1],perm)[0],atol=2e-5,rtol=0)
 feats,diag=paths.encode(v,rgb,perm,True,True)
 assert diag.shape==(2,22,3,3) and t.equal(feats,a) and t.equal(diag[:,1:,:,0],diag[:,:-1,:,1])
 old=paths.separate
 paths.separate=lambda *args:tuple(t.zeros_like(w) for w in old(*args))
 for qry,col in [(True,2),(False,5)]:
  g=paths.encode(v,rgb,perm,qry)
  t.testing.assert_close(g[:,8],g[:,col],atol=2e-5,rtol=0)
 print('verified grid, shuffled, all pairs, trace, identity and angle')
