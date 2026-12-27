from pathlib import Path as P
import numpy as np,json,csv,hashlib
r=P(__file__).resolve().parents[1];rows=[];details=[]
def read(f):
 f=max(f.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];return dict(np.load(f))
for i in [1,2]:
 a=read(r/f'V022/full1/split{i}');src=a['src'];hard=a['metrics'][:,:,2*i-2].max(1)<.5;n=np.bincount(src)[src]-1;other=np.bincount(src,hard)[src]-hard;used=set();xs=[];names=None
 for tag in ['V030','V031','V033']:
  d=r/tag/f'pilot1/split{i}';z=read(d);ix=z['index'];assert used.isdisjoint(ix);used.update(ix);ls=json.loads((d/'check.json').read_bytes())['names'];assert names is None or ls==names;names=ls
  assert z['modes'][16]==('MeanOnly' if tag=='V030' else 'BothPaths');np.testing.assert_array_equal(z['path'],a['path'][ix]);np.testing.assert_array_equal(z['metrics'][:,12],a['metrics'][ix,7]);m=z['metrics'].astype(float)*100;v=m[:,16]-m[:,12];t=(z['late'][:,12]-z['late'][:,16])*100;xs.append(np.column_stack((ix,v[:,0],v[:,2],v[:,0]-t,t,m[:,16,2*i-2]-m[:,17,2*i-2],m[:,16,2*i-2]-m[:,18,2*i-2])))
 x=np.vstack(xs);ix=x[:,0].astype(int);C=len(ls);y=a['label'][ix];w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000);assert (np.bincount(y)==36).all()
 for name,cond in [('all',n>=0),('siblings',(n>0)&(2*other>=n)),('clear',(n>0)&(other==0))]:
  mask=cond[ix];cnt=np.bincount(y[mask],minlength=C);den=w@cnt;ok=den>0
  for j,key in enumerate(['all','200','front','tail','SR','Sham'],1):
   num=np.bincount(y[mask],weights=x[mask,j],minlength=C);g=num.sum()/cnt.sum();ci=np.quantile((w[ok]@num)/den[ok],[.025,.975]);loo=(num.sum()-num)/(cnt.sum()-cnt);rows.append([i,name,key,sum(mask),g,*ci,sum(num>0),loo.min(),loo.max()]);
   if name=='all' or key==['all','200'][i-1]:print(i,name,key,*np.round(rows[-1][3:],3))
with (r/'V033/replication.csv').open('w',encoding='utf-8-sig',newline='') as f:
 z=csv.writer(f);z.writerow('split group metric n delta lo hi wins min_leave max_leave'.split());z.writerows(rows)
