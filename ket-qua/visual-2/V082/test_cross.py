from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-repeat-cross/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 rgb[0,:,:32,:96]=1
 content=v.conv1(rgb).flatten(2).transpose(1,2)
 G=paths.groups(content);H=t.eye(49).repeat(2,1,1);H[0,:3,:3]=1/3
 t.testing.assert_close(G,H);t.testing.assert_close(G@G,G)
 t.testing.assert_close(paths.groups(content[:,perm]),G[:,perm][:,:,perm])
 T=t.randn(50,2,768);b=v.transformer.resblocks[0];g=t.eye(49).repeat(2,1,1)
 t.testing.assert_close(paths.step(b,T,g,"cross"),b(T),atol=2e-6,rtol=1e-5)
 a=b.ln_1(T);val=t.cat((a[:1],(G@a[1:].transpose(0,1)).transpose(0,1)))
 h=T+b.attn(a,a,val,need_weights=False)[0];z=h+b.mlp(b.ln_2(h))
 t.testing.assert_close(paths.step(b,T,G,"full"),z,atol=2e-6,rtol=1e-5)
 idx=paths.cycle(G)
 t.testing.assert_close(idx[0,:3],t.tensor([1,2,0]));t.testing.assert_close(idx.sort(-1).values,t.arange(49).expand(2,-1))
 for kind in ('self','cross','cycle'):
  z=paths.step(b,T,G,kind)
  for j in (0,1,2,3,14):
   delta=(val-a).clone()
   if kind=='cycle':delta[1:,0]=delta[1:,0][idx[0]]
   if kind=='self':delta[:j]=0;delta[j+1:]=0
   else:delta[j]=0
   h=T[j:j+1]+b.attn(a[j:j+1],a,a+delta,need_weights=False)[0]
   t.testing.assert_close(z[j:j+1],h+b.mlp(b.ln_2(h)),atol=3e-6,rtol=1e-5)
 assert paths.PAIRED[7]==paths.PAIRED[8]==(8,1) and paths.PAIRED[20]==(8,8)
 a=paths.encode(v,rgb,perm,True);x=paths.encode(v,rgb[:1],perm,True)[0];p=paths.encode(v,rgb,perm)
 t.testing.assert_close(x,a[0],atol=2e-5,rtol=0)
 t.testing.assert_close((a[:,10]*a[:,1]).sum(1),(a[:,8]*a[:,1]).sum(1),atol=2e-6,rtol=0)
 assert paths.compare(p,x).shape==(21,2) and t.isfinite(a).all()
 t.testing.assert_close(a[1,8],a[1,1],atol=0,rtol=0)
 assert (a[0,8]-a[0,1]).norm()>.00001
 print('self, cross, cycle, full, grouping, singleton identity, angle and independence OK')
