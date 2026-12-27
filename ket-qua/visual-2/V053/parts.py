from pathlib import Path as P
import numpy as np, json, hashlib, csv, time
d=P(__file__).resolve().parent;start=time.perf_counter();rows=[];out=[]
def save(name,h,x):
 with (d/name).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(h.split());w.writerows(x)
def parts(y):
 a,b=y.shape;u=y.mean(1);v=y.mean(0);e=y-u[:,None]-v+y.mean();ms=(e**2).sum()/((a-1)*(b-1))
 assert np.allclose(e.sum(0),0) and np.allclose(e.sum(1),0)
 np.testing.assert_allclose(y.var(),u.var()+v.var()+(e**2).mean(),atol=1e-12)
 return np.array([u.var(ddof=1)-ms/b,v.var(ddof=1)-ms/a,ms])
def share(v):return v/v.sum(-1,keepdims=True)*100
for i in [1,2]:
 p=d.parent/f'V048/replay1/split{i}';f=max(p.glob('*.npz'));h=hashlib.sha256(f.read_bytes()).hexdigest()
 assert h==json.loads(f.with_suffix('.json').read_bytes())['sha'];print(i,h)
 with np.load(f,allow_pickle=False) as z:
  y=z['label'];q=z['src'];ids,ranks=z['deepids'].astype(int).transpose(1,0,2);ix=z['index']
  assert z['modes'][12]=='V016' and (np.bincount(y)==12).all()
  valid=ids!=65535;R=valid.sum(1);j=ranks.argsort(1).argsort(1)+1;loss=(ranks-j)/ranks*valid
  np.testing.assert_allclose(loss.sum(1)/R,1-z['metrics'][:,12,0],atol=1e-6,rtol=0)
  top=np.take_along_axis(np.unpackbits(z['packed'][:,12],axis=1),np.where(valid,ids,0),axis=1)*valid
  np.testing.assert_array_equal(top,ranks<=200)
 C=len(set(y));w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)
 for metric,matrix in [('late',loss*(ranks>1000)),('deep',(ranks>1000)*valid),('top',top)]:
  for cond in ['outside','one','all']:
   vv=[]
   for k in range(C):
    a=np.flatnonzero(y==k);b=valid[a[0]].copy();assert (ids[a]==ids[a[0]]).all()
    if cond!='all':b &= ~np.isin(ids[a[0]],q[a])
    if cond=='one':
     a=a[ix[a].argsort()];a=a[np.unique(q[a],return_index=True)[1]]
    val=matrix[a][:,b].astype(float);v=parts(val);vv.append(v)
    rows.append([i,metric,cond,k,*val.shape,val.mean(),*v])
   vv=np.array(vv);total=vv.sum(0);m=share(total);boot=share(w@vv);jack=share(total-vv)
   delta=lambda z:z[...,0]-z[...,1]
   lo,hi=np.quantile(delta(boot),[.025,.975]);a,b=delta(jack).min(),delta(jack).max()
   out.append([i,metric,cond,*m,delta(m),lo,hi,int((vv[:,0]>vv[:,1]).sum()),a,b]);print(*out[-1][:3],np.round(out[-1][3:],3))
save('classes.csv','split metric subset label sketches photos mean sketch photo residual',rows)
save('summary.csv','split metric subset sketch photo residual delta lo hi wins min_leave max_leave',out)
print('seconds',time.perf_counter()-start)
