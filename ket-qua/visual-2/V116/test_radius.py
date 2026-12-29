from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-patch-radius/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 axis=paths.static_axis(v)
 t.testing.assert_close(axis.norm(),t.tensor(1.))
 a=paths.encode(v,rgb,perm,axis,True);p=paths.encode(v,rgb,perm,axis)
 t.testing.assert_close(a[:,:8],p[:,:8]);t.testing.assert_close(a[0],paths.encode(v,rgb[:1],perm,axis,True)[0],atol=2.e-5,rtol=0)
 for z,i in [(a,2),(p,5)]:
  t.testing.assert_close(z.norm(dim=-1),t.ones(z.shape[:2]))
  t.testing.assert_close((z[:,i]*(z[:,8]-z[:,10])).sum(-1),t.zeros(2),atol=3.e-6,rtol=0)
  t.testing.assert_close(((z[:,8]-z[:,1])*axis).sum(-1),t.zeros(2),atol=1e-6,rtol=0)
  t.testing.assert_close(((z[:,11]-z[:,i])*axis).sum(-1),t.zeros(2),atol=1e-6,rtol=0)
  t.testing.assert_close(paths.align(z[:,1],axis,axis),z[:,1])
 h=t.randn(49,2,3072);b=t.randn(3072)
 change=paths.interaction(h,b)
 t.testing.assert_close(change.mean(0),t.zeros_like(h[0]),atol=1.e-6,rtol=0)
 t.testing.assert_close(paths.interaction(h[perm],b),change[perm],atol=2e-6,rtol=0)
 t.testing.assert_close(paths.interaction(h[:1].expand_as(h),b),t.zeros_like(h),atol=1e-6,rtol=0)
 assert paths.PAIRED[7:10]==((17,5),(17,5),(2,17)) and paths.PAIRED[25]==(2,8)
 t.testing.assert_close((a[:,2]*(a[:,17]-a[:,19])).sum(-1),t.zeros(2),atol=3e-6,rtol=0)
 t.testing.assert_close(paths.compare(p,a[0]),t.stack([p[:,j]@a[0,i] for i,j in paths.PAIRED]))
 t.testing.assert_close(p[0],paths.encode(v,rgb[:1],perm,axis)[0],atol=2e-5,rtol=0)
 print('mean, permutation, constant, matched angle, batches and cosines OK')

import hashlib,json,tarfile,types
f=P(__file__).parent.parent/'V115/pilot1/code.tgz'
assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_name('launch.json').read_bytes())['sha']
old=types.ModuleType('old')
with tarfile.open(f) as ar:exec(ar.extractfile('image/experiments/one_sketch/paths.py').read(),old.__dict__)
with t.inference_mode():
 x=t.randn(50,3,768);y=t.randn_like(x)*t.tensor([0.5,2.,4.])[None,:,None]+2
 c=lambda z:z[1:]-z[1:].mean(0,True)
 norm=lambda z:c(z.double()).square().sum(dim=(0,2),keepdim=True).sqrt()
 for tag,u,b in [('radius',x,y),('direction',y,x)]:
  h=paths.exchange(x,y,tag);t.testing.assert_close(h[0],x[0]);t.testing.assert_close(h[1:].mean(0),x[1:].mean(0),atol=1e-6,rtol=0)
  t.testing.assert_close(norm(h),norm(b));t.testing.assert_close(c(h)/norm(h),c(u)/norm(u))
  t.testing.assert_close(paths.exchange(x,t.zeros_like(y),tag),x)
  t.testing.assert_close(paths.exchange(x,y,tag)[:,0],paths.exchange(x[:,:1],y[:,:1],tag)[:,0])
 prior=old.encode(v,rgb,perm,axis,True)
 t.testing.assert_close(prior[:,17],a[:,22],rtol=0,atol=0)
 assert paths.PAIRED[26]==(22,5)
 paths.interaction=lambda a,b:t.zeros_like(a)
 for isq,j in [(True,2),(False,5)]:
  u=paths.encode(v,rgb,perm,axis,isq)
  for k in ([17,21,22] if isq else [17]):t.testing.assert_close(u[:,k],u[:,j],atol=2e-5,rtol=0)
 print('both factors, CLS, mean, norm, direction, degenerate, batch, Full and bypass passed')
