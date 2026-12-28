from pathlib import Path
import numpy as np,hashlib,json,csv
d=Path(__file__).resolve().parent
rows=[]
for i,n in [(1,300),(2,252)]:
 def get(j):
  f=d.parent/f'V{j}/pilot1/split{i}/{n:05}.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  with np.load(f,allow_pickle=False) as z:return dict(z)
 a=get(110);b=get(108);y=a['label'];g=a['photo_labels'];k=len(set(y));ok=~np.isin(np.arange(len(g)),a['src'])
 for key in ['src','label','photo_labels','index']:np.testing.assert_array_equal(a[key],b[key])
 np.testing.assert_array_equal(a['top_ids'][:,2],b['top_ids'][:,2])
 use=(np.unpackbits(b['chosen'],axis=-1,count=len(g))[:,1]==0).any(0)
 W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 for tag,z,t,h,mask in [('V108_FP',b,1,None,ok&use),('V110',a,1,1,ok),('Reverse',a,7,4,ok)]:
  D=a['shifts'][0].copy()
  if h is not None:D-=a['shifts'][h]
  X=[];Y=[]
  for fold in [0,1]:
   I=(y%2)==fold
   def hits(j):
    ids=z['top_ids'][I,j];assert (np.sum(g[ids]==y[I,None],1)==z['hits'][I,[12,7,17,13,14,1,19,15][j]]).all()
    return np.bincount(ids[g[ids]!=y[I,None]],minlength=len(g))
   X.append(D[2-fold]/((~I).sum()-12*(g%2!=fold)));Y.append(hits(t)-hits(2))
  by=[]
  for l in range(k):
   ix=mask&(g==l);u=[]
   for j in [0,1]:
    x=X[j][ix];v=Y[j][ix];u.append(np.corrcoef(x,v)[0,1] if v.std()>0 else 0.)
   by.append(u)
  for name,v in zip(['even','odd','mean'],[*np.array(by).T,np.mean(by,1)]):
   loo=(v.sum()-v)/(k-1);row=[i,tag,name,v.mean(),*np.quantile(W@v/k,[.025,.975]),(v>0).sum(),(v==0).sum(),loo.min(),loo.max()];rows.append(row);print(i,tag,name,np.round(row[3:],5))
with (d/'wrong_top.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split method tested mean lo95 hi95 wins zero min_leave max_leave'.split());w.writerows(rows)
