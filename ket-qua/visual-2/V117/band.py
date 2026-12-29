from pathlib import Path
import csv,hashlib,json,numpy as np
r=Path(__file__).resolve().parent;rows=[]
for split,n in [(1,300),(2,252)]:
 p=r/f'pilot1/split{split}/{n:05d}.npz';assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
 with np.load(p,allow_pickle=False) as a:
  v=a['vs_strong'][:,0];y=a['label'];k=max(y)+1;c=np.bincount(y);assert all(c==12)
  x=a['metrics'].astype(float)*100;W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
  def stat(val):
   m=np.bincount(y,weights=val);l=(m.sum()-m)/(n-c);return [val.mean(),*np.quantile(W@m/n,[.025,.975]),sum(m>0),l.min(),l.max()]
  for j,mode in enumerate(a['modes']):
   row=[split,'vs_'+mode,*stat(x[:,7,2*split-2]-x[:,j,2*split-2])];rows.append(row)
   if j in [0,1,17,22,23]:print(*row[:2],np.round(row[2:],4))
  q=v[:,1,:,:];s=q.sum(1);assert np.allclose(q[:,:,4]+q[:,:,5],q[:,:,3]);print('band',split,s[:,0].sum(),(v[:,:,:,0].sum()),'mean AP per 1000 positives',100000*s[:,3].sum()/s[:,0].sum());
  for key,j in [('positives',0),('ap',3),('pairs',6),('damaged',7)]:
   print(key,np.round(q[:,:,j].sum(0),4));
   for group,t in zip(['top200','same_band','past1000'],q[:,:,j].T): rows.append([split,key+'_'+group,*stat(t*(100 if j==3 else 1))])
  for tag,t in [('gain_positive',s[:,11]),('gain_negative',s[:,12]),('gain_margin',s[:,11]-s[:,12])]:
   a1=stat(np.divide(t,s[:,10],out=np.zeros_like(t),where=s[:,10]!=0));print(tag,np.round(a1,6));rows.append([split,tag,*a1])
with (r/'band.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split statistic mean lo95 hi95 wins min_leave max_leave'.split());w.writerows(rows)
