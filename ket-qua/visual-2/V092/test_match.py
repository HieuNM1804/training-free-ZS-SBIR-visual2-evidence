from pathlib import Path as P
import sys, torch as t
w=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-matched-azimuth/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 X=t.randn(50,2,8,dtype=t.float64); Y=t.randn_like(X)
 unit=lambda x:t.nn.functional.normalize(paths.center(x),dim=-1)
 U=X[1:].transpose(0,1);Z=Y[1:].transpose(0,1)
 B,N,R,E,C,polar,az=paths.spin(X,Y,perm,True)
 for h in (B,E,R):
  t.testing.assert_close(h.mean(-1),Z.mean(-1));t.testing.assert_close(h.std(-1),Z.std(-1))
 avg=lambda x:unit(unit(x).mean(1,True))
 dot=lambda x,y:(x*y).sum(-1,True)
 axis=avg(Z)
 alpha=dot(unit(U),avg(U)).acos();beta=dot(unit(Z),axis).acos()
 tangent=lambda a:unit(unit(a)-axis*dot(axis,unit(a)))
 for h,theta in [(B,alpha),(E,beta),(R,2*beta-alpha),(N,beta+(alpha-beta)[:,perm])]:
  t.testing.assert_close(dot(unit(h),axis),theta.cos())
 t.testing.assert_close(tangent(B),tangent(Z))
 src=avg(U); orig=unit(unit(U)-src*dot(unit(U),src))
 t.testing.assert_close(tangent(E)@tangent(E).mT,orig@orig.mT)
 transported=orig-dot(orig,axis)/(1+dot(src,axis))*(src+axis)
 t.testing.assert_close(tangent(E),transported)
 t.testing.assert_close(unit(E),beta.cos()*axis+beta.sin()*transported)
 chord=lambda x:(unit(x)-unit(Z)).norm(dim=-1)
 t.testing.assert_close(chord(polar),t.minimum(chord(E),chord(B)))
 t.testing.assert_close(chord(az),chord(polar))
 t.testing.assert_close(tangent(polar),tangent(Z))
 t.testing.assert_close(dot(unit(az),axis),beta.cos())
 t.testing.assert_close(unit(C)@unit(C).mT,unit(U)@unit(U).mT)
 mat=paths.angles(t.randn(1,23,49,8,dtype=t.float64))
 diag=paths.matched(mat)[0].reshape(22,9)
 dist=lambda i,j:abs(i//7-j//7)+abs(i%7-j%7)
 for h in (0,19,21):
  rows=[]
  for i in range(49):
   for j in range(49):
    if dist(i,j)!=1:continue
    a,b=mat[0,h:h+2,i,j].tolist();k=min((m for m in range(49) if dist(i,m)>1),key=lambda m:abs(float(mat[0,h,i,m])-a))
    u,val=mat[0,h:h+2,i,k].tolist();ok=abs(a-u)<=.01
    rows.append([a,b,a-b,u,val,abs(a-u),ok,(a-b)*ok,(u-val)*ok])
  t.testing.assert_close(diag[h],t.tensor(rows,dtype=t.float64).mean(0))
 a=paths.encode(v,rgb,perm,True);x=paths.encode(v,rgb[:1],perm,True)[0];p=paths.encode(v,rgb,perm)
 t.testing.assert_close(x,a[0],atol=2e-5,rtol=0)
 t.testing.assert_close((a[:,10]*a[:,2]).sum(-1),(a[:,8]*a[:,2]).sum(-1),atol=2e-6,rtol=0)
 assert paths.PAIRED[7:10]==((8,5),(8,5),(2,8)) and paths.PAIRED[17]==(2,5)
 assert paths.compare(p,x).shape==(24,2) and t.isfinite(a).all()
 t.testing.assert_close(p[0],paths.encode(v,rgb[:1],perm)[0],atol=2e-5,rtol=0)
 feats,diag=paths.encode(v,rgb,perm,True,True)
 assert diag.shape==(2,22,3,3) and t.equal(feats,a) and t.equal(diag[:,1:,0,0],diag[:,:-1,0,1])
 assert len(paths.PAIRED)==24 and a.shape[1]==17 and p.shape[1]==14
 assert paths.compare(p,a[0]).shape==(24,2)
 print('matched chord, rotation, Gram, means, shuffled, 504 matches, trace, angle checked')
