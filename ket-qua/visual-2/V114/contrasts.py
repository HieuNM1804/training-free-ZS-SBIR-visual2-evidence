from pathlib import Path
import hashlib,csv,json,numpy as np
d=Path(__file__).resolve().parent
rows=[];cost=[]
for i,n in [(1,14179),(2,12694)]:
 path=d/f'full1/split{i}';f=path/f'{n:05}.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as a:
  labels=a['label'];c=np.bincount(labels);k=len(c);m=list(a['modes']);x=a['metrics'][:,:,2*i-2].astype(float)*100;cap=a['bounds'][:,i-1]*100
  ids=[17,1,2,5,18,21,22,23,24,7];best=x[:,ids].max(1);dt=a['dt']
  cost.append([i,*np.quantile(dt,[.50,.95]),json.loads((path/'done.json').read_bytes())['seconds']]);print('timing',cost[-1]);print('wrong, right',a['bounds'][:,4:6].sum(0))
 W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 for name,u in [(m[j],x[:,j]) for j in ids]+[('best10',best),('bound',cap)]:
  for ref in ['CLIP','FP','QprojSR','QprojSham','V105','V107']:
   v=u-x[:,m.index(ref)];s=np.bincount(labels,weights=v);loo=(s.sum()-s)/(n-c)
   rec=[i,name,ref,v.mean(),*np.quantile(W@s/(W@c),[.025,.975]),(s>0).sum(),loo.min(),loo.max(),(v>0).sum(),(v<0).sum()];rows.append(rec)
   if name in ['V105','V107','QprojSR','best10'] and ref in ['QprojSR','QprojSham','V105','V107','CLIP']:print(*rec[:3],np.round(rec[3:],4))
with (d/'contrasts.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split mode ref delta lo95 hi95 classes_won min_leave max_leave queries_better queries_worse'.split());w.writerows(rows)
