from pathlib import Path as P
import csv,hashlib,json,numpy as np
r=P(__file__).resolve().parents[1];rows=[]
def load(d):
 f=max(d.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];return dict(np.load(f,allow_pickle=False))
for i in [1,2]:
 v=load(r/f'V022/full1/split{i}');a=v['metrics'][:,:,2*i-2].astype(float)*100;ref=a[:,7];k=v['hits'][:,7];hard=a.max(1)<50
 q=load(r/f'V027/pilot1/split{i}');ix=q['index'];y=q['label'];assert np.array_equal(q['path'],v['path'][ix]);m=q['metrics'][:,:,2*i-2].astype(float)*100;np.testing.assert_array_equal(m[:,12],ref[ix]);C=len(set(y));w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)
 for k0 in ('metrics','hits','late'):
  np.testing.assert_array_equal(q[k0][:,[12,17,18]],v[k0][ix][:,[7,13,14]])
 for key,g in [('miss',k==0),('low',k<20),('hard_low',hard&(k<20)),('hard_other',hard&(k>=20)),('hard',hard),('other',~hard),('CLIP_low',a[:,0]<50),('all',k>=0)]:
  z=g[ix];c=np.bincount(y[z],minlength=C);den=w@c;good=den>0;capacity=(100-ref[g]).sum()/len(ref)
  for h in [7,13,14,15,16]:
   x=(m[:,h]-m[:,12])[z];ci=np.quantile((w[good]@np.bincount(y[z],x,minlength=C))/den[good],[.025,.975]);row=[i,key,g.sum(),ref.mean()+capacity,z.sum(),q['modes'][h],x.mean(),*ci,(x>0).sum(),(x<0).sum(),good.sum()];rows.append(row)
   if h==7:print(i,key,*np.round([g.sum(),row[3],z.sum(),*row[6:11]],3))
with (r/'V027/cohort.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('split group N_full ceiling_V016 N_sample candidate delta_vs_V016 lo hi improved harmed boot_valid'.split());w.writerows(rows)
