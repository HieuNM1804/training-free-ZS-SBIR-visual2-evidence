from pathlib import Path
import json,hashlib,numpy as np,csv
d=Path(__file__).resolve().parent
rows=[]
for i,n in [(1,300),(2,252)]:
 def data(j):
  f=d.parent/f'V{j}/pilot1/split{i}/{n:05}.npz'
  assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  with np.load(f,allow_pickle=False) as z:return dict(z)
 a,b=data(109),data(108)
 for key in ('score_sha','chosen','metrics','modes','source','index','src','label','photo_labels','positive_ranks'):
  np.testing.assert_array_equal(a[key],b[key])
 g=a['photo_labels'].astype(int);y=a['label'];k=len(set(y));assert (np.bincount(y)==12).all()
 A,B,C=a['shifts'];good=A/12;bad=(B+C)/(n-12)
 even=B/((y%2==0).sum()-12*(g%2==0));odd=C/((y%2==1).sum()-12*(g%2==1))
 use=(np.unpackbits(a['chosen'],axis=-1,count=len(g))[:,1]==0).any(0)
 W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 for tag,t in [('all',g>=0),('FP',use),('SR',~use)]:
  m=t&~np.isin(np.arange(len(g)),a['src']);s=[]
  for h in range(k):
   j=m&(g==h);x,z=good[j],bad[j];assert len(x)>1
   s.append([x.mean(),z.mean(),(x-z).mean(),np.corrcoef(x,z)[0,1],np.corrcoef(even[j],odd[j])[0,1],(x*z>0).mean()])
  for name,v in zip(['correct','wrong','gap','corr','split_corr','agree'],np.array(s).T):
   assert np.isfinite(v).all();loo=(v.sum()-v)/(k-1)
   row=[i,tag,name,m.sum(),v.mean(),*np.quantile(W@v/k,[.025,.975]),(v>0).sum(),loo.min(),loo.max()];rows.append(row);print(*row[:4],np.round(row[4:],5))
with (d/'photo_shift.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split path stat images mean lo95 hi95 wins min_leave max_leave'.split());w.writerows(rows)
