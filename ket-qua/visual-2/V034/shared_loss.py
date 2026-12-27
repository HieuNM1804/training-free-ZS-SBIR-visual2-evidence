from pathlib import Path as P
import numpy as np,csv,json,hashlib
r=P(__file__).resolve().parents[1];rows=[]
for i in (1,2):
 f=max((r/f'V022/full1/split{i}').glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];z=dict(np.load(f));a=z['metrics'][:,:,2*i-2].astype('d')*100;src=z['src'];y=z['label'];m=a.max(1);hard=m<50;d=np.bincount(src,hard)[src];n=np.bincount(src)[src];c=len(set(y));w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000);other=(z['source'][:,7,0]<=200);assert len(np.unique(src))==len(set(zip(src,y)))
 for key,mask in [('all',hard),('only_one',hard&(d==1)&(n>1)),('mixed',hard&(d<n)),('unanimous',hard&(d==n)),('miss200',hard&~other),('recoverable',hard&~other&(d<n)),('found200',hard&other)]:
  b=lambda x:np.bincount(y,x,minlength=c);loss=100-m;v=loss*mask;num=b(v);den=b(loss);ci=np.quantile(100*(w@num)/(w@den),[.025,.975]);upper=m.mean()+v.mean();rows.append([i,key,mask.sum(),len(set(src[mask])),a[mask,7].mean(),m[mask].mean(),m.mean(),v.mean(),upper,100*v.sum()/loss.sum(),*ci]);print(i,key,*np.round(rows[-1][2:],3))
with (r/'V034/shared_loss.csv').open('w',encoding='utf-8-sig',newline='') as f:
 o=csv.writer(f);o.writerow('split group count sources V016 oracle_group oracle_all gain_if_perfect upper pct_loss lo hi'.split());o.writerows(rows)
