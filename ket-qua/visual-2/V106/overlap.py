from pathlib import Path
import numpy as np,hashlib,json,csv
root=Path(__file__).resolve().parent
out=[]
for i,n in [(1,300),(2,252)]:
 def load(j):
  f=root.parent/f'V{j}/pilot1/split{i}/{n:05}.npz'
  assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  with np.load(f,allow_pickle=False) as a:return dict(a)
 z=load(106);y=z['label'];c=np.bincount(y);k=len(c);assert (c==12).all()
 for j,h in [(104,22),(105,7)]:
  ref=load(j)
  for key in ['index','src','path','label','photo_labels']:np.testing.assert_array_equal(z[key],ref[key])
  np.testing.assert_array_equal(z['metrics'][:,h],ref['metrics'][:,7])
 ids=[17,22,7,1,18,0];print(i,z['modes'][ids]);g=z['photo_labels'];photo=z['src'];assert len(set(photo))==n
 counts=np.zeros((n,10));pairs=np.zeros((n,3));r=z['positive_ranks']
 for t in range(n):
  pos=np.flatnonzero(g==y[t]);m=len(pos);rr=r[t,:,:m].astype(float);assert (rr>0).all() and not r[t,:,m:].any()
  loss=(rr-rr.argsort(1).argsort(1)-1)/rr/m
  np.testing.assert_allclose(1-loss.sum(1),z['metrics'][t,ids,0],atol=1e-6)
  np.testing.assert_array_equal(rr[:,pos==photo[t]].ravel(),z['source'][t,ids,0])
  a,b,d,f,s,o=rr>1000;ok=pos!=photo[t];deep=ok&a;both=deep&b&d
  counts[t]=[ok.sum(),deep.sum(),both.sum(),(both&~f).sum(),(both&~s).sum(),(both&~o).sum(),(both&f&s&o).sum(),loss[0,both].sum(),(ok&b&d).sum(),(both&(rr[3]<=200)).sum()]
  for u in np.flatnonzero((y==y[t])&(np.arange(n)!=t)):
   eligible=ok&(pos!=photo[u]);A=both&eligible;B=(r[u,:3,:m]>1000).all(0)&eligible
   pairs[t]+=[A.sum(),(A&B).sum(),A.sum()*B.sum()/eligible.sum()]
 W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 def report(tag,x,den):
  X=np.bincount(y,weights=x);N=np.bincount(y,weights=den)
  leave=100*(X.sum()-X)/(N.sum()-N)
  vals=[i,tag,x.sum(),den.sum(),100*x.sum()/den.sum(),*np.quantile(100*(W@X)/(W@N),[.025,.975]),leave.min(),leave.max(),(X>0).sum()];out.append(vals);print(i,tag,*np.round(vals[2:],5))
 for tag,a,b in [('remain',2,1),('FP1000',3,2),('sham1000',4,2),('CLIP1000',5,2),('all6',6,0),('three',2,0),('QprojSR1000_given_two',2,8),('FP200',9,2)]:report(tag,counts[:,a],counts[:,b])
 report('loss_in_triple',counts[:,7],np.ones(n))
 report('seen_twice',pairs[:,1],pairs[:,0]);report('random_match',pairs[:,2],pairs[:,0]);report('excess',pairs[:,1]-pairs[:,2],pairs[:,0])
with (root/'overlap.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split tag numerator denominator percent lo95 hi95 min_leave max_leave classes_positive'.split());w.writerows(out)
