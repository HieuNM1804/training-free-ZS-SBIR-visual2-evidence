from pathlib import Path as P
import csv,hashlib,json,numpy as np
r=P(__file__).resolve().parents[1];out=[]
def load(d):
 f=max(d.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];return dict(np.load(f,allow_pickle=False))
for i in [1,2]:
 v=load(r/f'V022/full1/split{i}');a=v['metrics'][:,:,2*i-2].astype(float)*100;src=v['src'];hard=a.max(1)<50
 n=np.bincount(src)[src]-1;h=np.bincount(src,hard)[src]-hard;assert ((n>=0)&(h>=0)&(h<=n)).all()
 # No AP of this sketch enters the sibling-only mask, even indirectly.
 masks={'self':hard,'siblings':(n>0)&(2*h>=n),'no_hard_sibling':(n>0)&(h==0),'native':a[:,0]<50,'all':n>=0}
 for tag in ['V024','V025','V027']:
  q=load(r/f'{tag}/pilot1/split{i}');ix=q['index'];y=q['label'];C=len(set(y));m=q['metrics'][:,:,2*i-2].astype(float)*100
  for key in ['path','label','src']:np.testing.assert_array_equal(v[key][ix],q[key])
  np.testing.assert_array_equal(m[:,12],a[ix,7]);w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)
  for name,mask in masks.items():
   g=mask[ix];cnt=np.bincount(y[g],minlength=C);b=w@cnt;ok=b>0
   for k in [7,13,14,15,16]:
    x=m[g,k]-m[g,12];num=np.bincount(y[g],x,minlength=C);ci=np.quantile((w[ok]@num)/b[ok],[.025,.975])
    out.append([tag,i,name,str(q['modes'][k]),len(x),len(set(src[ix][g])),np.sum(cnt>0),m[g,12].mean(),x.mean(),*ci,sum(x>0),sum(x<0),ok.sum()])
    if name in ('self','siblings','all') and ((tag=='V027' and k in [7,16]) or str(q['modes'][k]) in ('Uniform','MeanOnly') or (tag=='V025' and k==7)):
     print(*out[-1][:5],*np.round(out[-1][8:11],3))
with (r/'V027/other_drawings.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('tag split group mode n sources classes V016 delta lo hi up down valid'.split());w.writerows(out)
