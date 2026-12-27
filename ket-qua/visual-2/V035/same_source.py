from pathlib import Path as P
import numpy as np,json,csv,hashlib
r=P(__file__).resolve().parent;out=[];means=[];adj=[]
def load(d):
 f=max(d.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];return dict(np.load(f))
for i in (1,2):
 z=load(r/f'pilot1/split{i}');x=load(r.parent/f'V022/full1/split{i}');ix=z['index'];y=z['label'];C=len(set(y));w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)
 for k in ('metrics','hits','late'):
  np.testing.assert_array_equal(z[k][:,23],z[k][:,12]);np.testing.assert_array_equal(z[k][:,[12,17,18]],x[k][ix][:,[7,13,14]])
 np.testing.assert_array_equal(z['source'][:,23],z['source'][:,12]);np.testing.assert_array_equal(z['path'],x['path'][ix]);print(i,'verified',z['modes']);s=x['src'];m=x['metrics'][:,:,2*i-2]*100;hard=m.max(1)<50;n=np.bincount(s)[s]-1;h=np.bincount(s,hard)[s]-hard
 group=hard&(h<n)&(x['source'][:,7,0]>200);mm=group[ix];ids=s[ix];cnt=np.bincount(y[mm],minlength=C);den=w@cnt;ok=den>0
 for key,a,b in [('AP',m[:,7].astype('d'),z['metrics'][:,12,2*i-2].astype('d')*100),('margin',x['source'][:,7,1],z['source'][:,12,4])]:
  np.testing.assert_allclose(a[ix],b,atol=1e-5);assert np.all(n[ix][mm]>0)
  other=(np.bincount(s,a)[ids[mm]]-a[ix][mm])/n[ix][mm];delta=other-a[ix][mm];num=np.bincount(y[mm],weights=delta,minlength=C);ci=np.quantile((w[ok]@num)/den[ok],[.025,.975]);jack=(num.sum()-num)/(cnt.sum()-cnt)
  out.append([i,key,len(delta),len(set(ids[mm])),a[ix][mm].mean(),other.mean(),delta.mean(),*ci,(num>0).sum(),jack.min(),jack.max()]);print(i,key,np.round(out[-1][2:],5))
with (r/'same_source.csv').open('w',encoding='utf-8-sig',newline='') as f:
 o=csv.writer(f);o.writerow('split metric n sources query other delta lo hi wins min_leave max_leave'.split());o.writerows(out)
