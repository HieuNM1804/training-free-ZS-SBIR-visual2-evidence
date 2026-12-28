from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-repeated-pair/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 A=t.randn(2,12,49,50,dtype=t.double).softmax(-1)[:,:,:,1:]
 val=t.randn(2,12,49,64,dtype=t.double)
 weight=t.rand(2,49,49,dtype=t.double)
 o=A.masked_fill(t.eye(49,dtype=t.bool),0);tmp=o*weight[:,None]
 new=A-o+tmp*(o.sum(-1,True)/tmp.sum(-1,True))
 t.testing.assert_close(new.diagonal(dim1=-2,dim2=-1),A.diagonal(dim1=-2,dim2=-1))
 t.testing.assert_close(paths.transfer(A,t.zeros_like(weight),val),t.zeros_like(val))
 assert new.min()>=0
 t.testing.assert_close(new.sum(-1),A.sum(-1),atol=1e-12,rtol=0)
 t.testing.assert_close(paths.transfer(A,weight,val),(new-A)@val,rtol=0,atol=1e-12)
 a=paths.encode(v,rgb,perm,True);x=paths.encode(v,rgb[:1],perm,True)[0];p=paths.encode(v,rgb,perm)
 t.testing.assert_close(x,a[0],atol=2e-5,rtol=0)
 t.testing.assert_close((a[:,10]*a[:,2]).sum(1),(a[:,8]*a[:,2]).sum(1),atol=2e-6,rtol=0)
 assert paths.compare(p,x).shape==(21,2) and t.isfinite(a).all()
 print('conservation, direct transfer, angle, batch independence OK')
