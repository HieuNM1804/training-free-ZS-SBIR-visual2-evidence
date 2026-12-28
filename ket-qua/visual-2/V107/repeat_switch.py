from pathlib import Path
import numpy as np,hashlib,json,csv
d=Path(__file__).resolve().parent
rows=[]
for i,n in [(1,300),(2,252)]:
 f=d/f'pilot1/split{i}/{n:05}.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  y=z['label'];g=z['photo_labels'];v=z['positive_ranks'].astype(int);src=z['src'];k=len(set(y));assert (np.bincount(y)==12).all() and len(set(src))==n
  assert list(z['modes'][[17,7,2,5,1,18,8,20]])==['QprojSR','B','Qproj','SR','FP','QprojSham','Q','Opposite']
 W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 for cutoff in [200,1000]:
  for h,tag in [(2,'photoFP'),(3,'sketchFP'),(1,'photoGate'),(5,'sham')]:
   vals=[]
   for l in range(k):
    I=y==l;pos=np.flatnonzero(g==l);valid=~np.isin(pos,src[I]);assert valid.sum()==len(pos)-12
    hit=(v[I,:,:len(pos)][:,:,valid]<=cutoff).astype(int)
    x=hit[:,h]-hit[:,0];others=x.sum(0)-x;sel=others>0
    vals.append([x.sum(),(x*sel).sum(),(x.sum(1)*sel.mean(1)).sum(),np.maximum(x.sum(0),0).sum(),np.maximum(x,0).sum()])
   a=np.asarray(vals)/12
   for label,t in zip(['net','repeat','random','perPhoto','perPair','excess'],[*a.T,a[:,1]-a[:,2]]):
    leave=(t.sum()-t)/(k-1);rec=[i,cutoff,tag,label,t.mean(),*np.quantile(W@t/k,[.025,.975]),(t>0).sum(),min(leave),max(leave)];rows.append(rec)
    if label=='excess':print(i,cutoff,tag,np.round(a.mean(0),3),np.round(rec[4:],3))
with (d/'repeat_switch.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split cutoff variant subset net_each lo95 hi95 wins min_leave max_leave'.split());w.writerows(rows)
