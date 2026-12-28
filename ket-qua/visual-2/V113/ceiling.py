from pathlib import Path
import csv,numpy as np,json,hashlib
d=Path(__file__).resolve().parent;rows=[]
for i,n in [(1,300),(2,252)]:
 def read(j):
  p=d.parent/f'V{j}/pilot1/split{i}/{n:05}.npz'
  assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
  with np.load(p,allow_pickle=False) as z:return dict(z)
 a,b=read(113),read(111)
 for key in ['score_sha','src','label','index','path','modes','photo_labels','metrics','hits']:
  np.testing.assert_array_equal(a[key],b[key])
 ids=[17,1,2,5,18,21,22,23,24,7];print(i,n,a['modes'][ids]);y=a['label'];c=np.bincount(y);k=len(c);assert (c==12).all()
 cap,short,lo,hi,wrong,right,simple=a['bounds'].T
 ap=a['metrics'][:,ids,:].astype(float);hits=a['hits'][:,ids];assert np.all((hits>=lo[:,None])&(hits<=hi[:,None]))
 assert (ap[:,:,0].max(1)<=cap+1.e-6).all() and (ap[:,:,2].max(1)<=short+1.e-6).all() and (cap<=simple+1e-10).all()
 W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 for tag,x in [('APall',100*cap),('AP200',100*short),('simple',100*simple),('QprojSR',100*ap[:,0,2*i-2]),('best10',100*ap[:,:,2*i-2].max(1))]:
  t=np.bincount(y,weights=x);leave=(t.sum()-t)/(n-c);rec=[i,tag,x.mean(),*np.quantile(W@t/(W@c),[.025,.975]),leave.min(),leave.max(),(leave<80).sum(),(x<80).sum()];rows.append(rec);print(i,tag,np.round(rec[2:],5))
with (d/'ceiling.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split tag mean lo95 hi95 min_leave max_leave loo_under80 sketches_under80'.split());w.writerows(rows)
