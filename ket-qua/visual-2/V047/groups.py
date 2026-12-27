from pathlib import Path as P
import numpy as np,json,csv,hashlib
r=P(__file__).resolve().parent;out=[];means=[];adj=[]
def load(d):
 f=max(d.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];return dict(np.load(f))
for i in (1,2):
 z=load(r/f'pilot1/split{i}');x=load(r.parent/f'V022/full1/split{i}');ix=z['index'];y=z['label'];C=len(set(y));w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)
 for k in ('metrics','hits','late'):np.testing.assert_array_equal(z[k][:,[12,17,18]],x[k][ix][:,[7,13,14]])
 np.testing.assert_array_equal(z['path'],x['path'][ix]);s=x['src'];m=x['metrics'][:,:,2*i-2];hard=m.max(1)<.5;n=np.bincount(s)[s]-1;h=np.bincount(s,hard)[s]-hard
 for name,mask in [('majority',(n>0)&(2*h>n)),('mixed',hard&(h<n)&(x['source'][:,7,0]>200)),('all',n>=0)]:
  g=mask[ix];cnt=np.bincount(y,weights=g,minlength=C);den=w@cnt;ok=den>0
  for k,metric in [('margin',z['source'][:,:,4]),('AP',z['metrics'][:,:,2*i-2].astype('d')*100),('right',z['source'][:,:,6]),('wrong',z['source'][:,:,7])]:
   for a,b in [(7,13),(7,12),(7,16),(13,12),(16,12)]:
    val=(metric[:,a]-metric[:,b])[g];num=np.bincount(y[g],weights=val,minlength=C);ci=np.quantile((w[ok]@num)/den[ok],[.025,.975]);loo=(num.sum()-num)/(len(val)-cnt);out.append([i,name,k,z['modes'][a],z['modes'][b],len(val),val.mean(),*ci,loo.min(),loo.max()]);
    if k in ('margin','AP') and name!='mixed' and (b==13 or b==12):print(*out[-1][:6],*np.round(out[-1][6:],5))
with (r/'groups.csv').open('w',encoding='utf-8-sig',newline='') as f:
 o=csv.writer(f);o.writerow('split group metric method ref n delta lo hi minleave maxleave'.split());o.writerows(out)
