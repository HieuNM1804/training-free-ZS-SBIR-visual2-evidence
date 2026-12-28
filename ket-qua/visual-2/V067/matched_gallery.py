from pathlib import Path
import csv,json,hashlib,numpy as np
r=Path(__file__).resolve().parent
shared=[x for x in json.loads((r/'same_ids.json').read_bytes()) if x[0]=='sketch']
def read(i,n):
 d=r/f'full2/split{i}';f=d/f'{n}.npz'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 a=dict(np.load(f,allow_pickle=False));names=json.loads((d/'check.json').read_bytes())['names']
 rows=[]
 for _,c,k,u,v,h in shared:
  ids=np.flatnonzero(a['label']==names.index(c));start=(u,v)[i-1]
  assert np.array_equal(ids,np.arange(start,start+k)) and np.array_equal(a['index'][ids],ids)
  rows.append(ids)
 return a,rows
A,aa=read(1,14179);B,bb=read(2,12694)
assert list(A['modes'])==list(B['modes']);rows=[]
for m in ['CLIP','NP','FP','QprojSR','QprojSham']:
 j=list(A['modes']).index(m)
 for stat in ['loss_deep','ap_all','source_deep','p200']:
  def get(z,I):
   if stat=='loss_deep':return z[stat][I,j]
   if stat=='source_deep':return (z['source_rank'][I,j]>1000).astype(float)
   return z['metrics'][I,j,0 if stat=='ap_all' else 3].astype(float)
  for data,I,J in zip(shared,aa,bb):
   x=get(A,I);y=get(B,J);x0=x-x.mean();y0=y-y.mean();obs=(x*y).mean();null=x.mean()*y.mean()
   rows.append([m,stat,data[1],len(x),x.mean(),y.mean(),obs,null,obs-null,float(x0@y0)/max(1e-20,np.linalg.norm(x0)*np.linalg.norm(y0))])
   if m=='QprojSR':print(stat,data[1],np.round(rows[-1][4:],4))
with (r/'matched_gallery.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('mode measure class n mean1 mean2 joint random_within_class excess correlation'.split());w.writerows(rows)
