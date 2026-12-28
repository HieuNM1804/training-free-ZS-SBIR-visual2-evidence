"""Post-hoc paired contrasts of recorded scores only. No inference or selection."""
from pathlib import Path as P
import numpy as np, csv, json, hashlib
r=P(__file__).resolve().parent
rows=[]
for i in (1,2):
 f=max((r/'full2'/f'split{i}').glob('*.npz'))
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  y=z['label'];m=z['modes'];a=z['metrics'].astype(float)*100
  assert len(y)==[14179,12694][i-1] and np.isfinite(a).all()
 assert json.loads((f.parent/'index.json').read_bytes())['fields']==['ap_all','p100','ap200','p200']
 n=np.bincount(y);C=len(n);assert n.min()>0
 b=np.random.default_rng(42).multinomial(C,[1/C]*C,size=10000)*n
 b=b/b.sum(1,keepdims=True)
 x={name:np.stack([a[y==j,k,:].mean(0) for j in range(C)]) for k,name in enumerate(m)}
 def collect(tag,d):
  for field,z in zip(('all','at200','all_minus_at200'),(d[:,0],d[:,2],d[:,0]-d[:,2])):
   mu=np.average(z,weights=n);leave=(mu*len(y)-n*z)/(len(y)-n)
   row=[i,tag,field,mu,*np.quantile(b@z,[.025,.975]),(z>0).sum(),leave.min(),leave.max()];rows.append(row)
   if tag in ('P_patch','P_cls_minus_patch','QprojSR_minus_QprojSham','FP_minus_AR','QprojSR_minus_FP') and (tag.startswith('P_') or field==['all','at200'][i-1]):print(i,tag,field,*np.round(row[3:],3))
 for tag,patch,cls in [('P','NP_FP','AR_FAR'),('Q','FP_NP','FAR_AR'),('both','FP','FAR')]:
  v=x[patch]-x['NP'];u=x[cls]-x['AR'];collect(tag+'_patch',v);collect(tag+'_cls',u);collect(tag+'_cls_minus_patch',u-v)
 for u,v in [('QprojSR','QprojSham'),('QprojSR','FP'),('QprojSham','FP'),('FP','AR'),('FP','Psham')]:collect(u+'_minus_'+v,x[u]-x[v])
with (r/'metric_check.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split contrast metric mean lo95 hi95 wins min_leave max_leave'.split());w.writerows(rows)
