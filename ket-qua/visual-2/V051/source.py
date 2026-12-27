from pathlib import Path as P
import numpy as np,time,hashlib,json,csv
start=time.perf_counter();d=P(__file__).resolve().parent
rows=[];detail=[];ids=[];checks=[]
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def load(tag,i):
 p=d.parent/tag/f'split{i}';f=max(p.glob('*.npz'));h=sha(f);assert h==json.loads(f.with_suffix('.json').read_bytes())['sha']
 assert json.loads((p/'proof/result.json').read_bytes())['passed']
 checks.append([tag,i,f.name,h]);return np.load(f,allow_pickle=False)
def compare(u,y,src,names,metric,mode,i):
 vals=[]
 for k,name in enumerate(names):
  mask=y==k;g,ix,n=np.unique(src[mask],return_inverse=True,return_counts=True);x=u[mask]
  mu=np.bincount(ix,weights=x)/n;ss=np.bincount(ix,weights=(x-mu[ix])**2);ok=n>1
  a=2*(ss[ok]/(n[ok]-1)).mean();b=2*((ss[ok]/n[ok]).mean()+mu[ok].var(ddof=1));assert b>0
  if k==0:
   z=[x[ix==j] for j in np.flatnonzero(ok)]
   np.testing.assert_allclose(a,np.mean([((t[:,None]-t)**2).sum()/len(t)/(len(t)-1) for t in z]))
   np.testing.assert_allclose(b,np.mean([((t[:,None]-s)**2).mean() for j,t in enumerate(z) for s in z[:j]]))
  vals.append([a,b]);detail.append([i,mode,metric,name,n[ok].sum(),ok.sum(),a,b,100*(1-a/b)])
 v=np.array(vals);C=len(names);w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)
 ratio=lambda a:100*(1-a[...,0]/a[...,1]);lo,hi=np.quantile(ratio(w@v),[.025,.975]);jack=ratio(v.sum(0)-v)
 row=[i,mode,metric,*v.mean(0),ratio(v.sum(0)),lo,hi,(v[:,0]<v[:,1]).sum(),jack.min(),jack.max()];rows.append(row);print(*row[:3],np.round(row[5:],3))
for i in [1,2]:
 with load('V022/full1',i) as z,load('V046/full1',i) as b,load('V048/replay1',i) as t:
  for k in ['label','path','index','metrics','score_sha','modes']:np.testing.assert_array_equal(z[k],b[k])
  y=z['label'];src=z['src'];late=z['late'];m=z['metrics'];names=json.loads((d.parent/f'V022/full1/split{i}/check.json').read_bytes())['names']
  assert np.all((late>=0)&(late<=1.000001-m[:,:,0]))
  for mode,col in [('V016',7),('QprojSR',13),('CLIP',0)]:
   assert z['modes'][col]==('B' if col==7 else mode)
   compare(late[:,col],y,src,names,'late',mode,i)
   compare(m[:,col,0 if i==1 else 2].astype(float),y,src,names,'main',mode,i)
  ix=t['index'];q=t['src'];c=t['label'];a,b=t['deepids'].astype(int).transpose(1,0,2)
  for left,right in [(q,src[ix]),(c,y[ix]),(t['path'],z['path'][ix]),(t['metrics'][:,12],m[ix,7])]:np.testing.assert_array_equal(left,right)
  deep=(b>1000)&(a!=65535);n=(a!=65535).sum(1)[:,None];j=b.argsort(1).argsort(1)+1
  loss=deep*(b-j)/b/n
  np.testing.assert_allclose(loss.sum(1),late[ix,7],rtol=0,atol=1.e-12)
  for h in range(len(ix)):
   same=np.flatnonzero((q==q[h])&(ix!=ix[h]));other=np.flatnonzero((c==c[h])&(q!=q[h]))
   if not len(same):continue
   def share(rows):
    np.testing.assert_array_equal(a[rows],np.broadcast_to(a[h],a[rows].shape))
    w=loss[h]*(a[h]!=q[h])*(a[h]!=q[rows,None]);return w.sum()/len(rows),(w*deep[rows]).sum()/len(rows)
   ids.append([i,c[h],ix[h],q[h],len(same),len(other),*share(same),*share(other)])
  pairs=np.array([l for l in ids if l[0]==i]);tot=pairs.sum(0);print('id',i,len(pairs),len(set(pairs[:,1])),len(set(pairs[:,3])),100*tot[7]/tot[6],100*tot[9]/tot[8])
for f,h,arr in [('estimates','split mode metric within across pct lo hi wins min_leave max_leave',rows),('classes','split mode metric class queries sources within across pct',detail),('ids','split label query src siblings others same_mass same_overlap other_mass other_overlap',ids),('inputs','run split file sha256',checks)]:
 with (d/(f+'.csv')).open('w',encoding='utf-8-sig',newline='') as file:
  wr=csv.writer(file);wr.writerow(h.split());wr.writerows(arr)
print('seconds',time.perf_counter()-start)
