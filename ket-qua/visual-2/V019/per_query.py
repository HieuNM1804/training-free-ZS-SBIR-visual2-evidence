from pathlib import Path as P
import numpy as np,json,csv,hashlib
r=P(__file__).resolve().parent;rows=[];audit=[]
for i in (1,2):
 d=r/f'pilot1/split{i}';f=max(d.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];z=np.load(f);a=z['metrics'][:,:,2*i-2].astype(float)*100;names=list(z['modes']);y=z['label'];C=len(set(y));n=np.bincount(y);assert n.min()==n.max()==12
 w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)
 for ref in ['V016','SR']:
  j,k=names.index(ref),names.index('B');l=z['comps'].tolist().index([j,k]);x=(a[:,k]-a[:,j]);h=z['hits'][:,k].astype(int)-z['hits'][:,j];tail=(z['late'][:,j]-z['late'][:,k])*100
  for stat,t in [('AP',x),('hits',h),('deep_loss_saved_all',tail)]:
   q=np.bincount(y,t);ci=np.quantile((w@q)/(w@n),[.025,.975]);v=[i,ref,stat,t.mean(),*ci,int((t>0).sum()),int((t==0).sum()),int((t<0).sum()),int((q>0).sum())];print(*v);audit.append(v)
  for g in range(len(x)):
   rows.append([i,ref,z['path'][g],y[g],a[g,j],a[g,k],x[g],h[g],tail[g],*z['pairs'][g,l,2][[0,2],[2,0]]])
  print('gain AP fewer hits, loss AP more hits',sum((x>0)&(h<0)),sum((x<0)&(h>0)))
for name,cols,rr in [('by_query','split ref id class baseline candidate delta hits_delta deep_loss_saved_all deep_fixed deep_harmed',rows),('by_metric','split ref measure mean lo hi improved same harmed classes_win',audit)]:
 with (r/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  v=csv.writer(f);v.writerow(cols.split());v.writerows(rr)
