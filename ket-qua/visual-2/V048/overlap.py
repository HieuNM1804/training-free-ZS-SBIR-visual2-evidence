from pathlib import Path as P
import numpy as np,csv,json,hashlib
r=P(__file__).resolve().parent
out=[]
def load(p):
 f=max(p.glob('*.npz'))
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 return dict(np.load(f,allow_pickle=False))
for i in (1,2):
 p=r/f'replay1/split{i}';z=load(p);old=load(r.parent/f'V045/replay1/split{i}')
 assert set(z)==set(old)|{'deepids'}
 for k in old:
  if k!='dt':np.testing.assert_array_equal(z[k],old[k],err_msg=k)
 del old
 N=json.loads((p/'check.json').read_bytes())['nphoto'];y=z['label'];C=len(set(y));n=len(y)
 w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)
 ids,ranks=z['deepids'].astype(int).transpose(1,0,2);ok=ids!=65535;R=ok.sum(1,keepdims=True)
 assert (ids[ok]<N).all() and (ranks[ok]>0).all() and (ranks[ok]<=N).all()
 assert np.all(np.where(ok[:,1:],np.diff(ids,axis=1)>0,True))
 np.testing.assert_array_equal(np.sort(ranks*ok,axis=1),np.sort(z['ranks0'],axis=1))
 src=(ids==z['src'][:,None]);assert np.all(src.sum(1)==1)
 np.testing.assert_array_equal(ranks[src],z['source'][:,12,0])
 j=ranks.argsort(axis=1).argsort(axis=1)+1
 loss=ok*(ranks-j)/(R*ranks)
 np.testing.assert_allclose(loss.sum(1),1-z['metrics'][:,12,0],atol=1.e-6,rtol=0)
 index=np.where(ok,ids,0)
 taken=np.take_along_axis(np.unpackbits(z['packed'],axis=2),index[:,None,:],axis=2).astype(bool)&ok[:,None,:]
 np.testing.assert_array_equal(taken.sum(2),z['hits']);np.testing.assert_array_equal(taken[:,12],ranks<=200)
 modes=z['modes'].tolist();assert modes[12]=='V016' and len(modes)==23
 subsets={'any':[k for k in range(23) if k!=12],'CLIP':[0],'QprojPair':[17,18],'rest':[k for k in range(23) if k not in (0,12,17,18)]}
 for group,mask in [('deep',(ranks>1000)&~src),('middle',(ranks>200)&(ranks<=1000)&~src),('source',(ranks>1000)&src)]:
  m=ok&mask; mass=loss*m;den=np.bincount(y,weights=mass.sum(1))
  for name,cols in subsets.items():
   hit=taken[:,cols].any(1)&m;num=np.bincount(y,weights=(mass*hit).sum(1))
   def ratio(a,b):return 100*np.divide(a,b,out=np.full_like(a,np.nan,dtype=float),where=b>0)
   boot=ratio(w@num,w@den);loo=ratio(num.sum()-num,den.sum()-den)
   vals=[int(m.sum()),int(hit.sum()),100*den.sum()/n,100*num.sum()/n,ratio(num.sum(),den.sum()).item(),*np.nanquantile(boot,[.025,.975]),np.nanmin(loo),np.nanmax(loo),int((den>0).sum()),int((num>.25*den).sum())]
   if name=='any':print(i,group,*(round(float(v),4) for v in vals))
   out.append([i,group,name,*vals])
with (r/'overlap.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('split group subset n_pairs found loss_mass hit_mass percent ci_low ci_high loo_min loo_max classes above25'.split());w.writerows(out)
