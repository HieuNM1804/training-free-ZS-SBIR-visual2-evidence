from pathlib import Path as P
import numpy as np,csv,json,hashlib
r=P(__file__).resolve().parent;out=[];details=[]
def load(d):
 f=max(d.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];return dict(np.load(f))
for i in (1,2):
 p=r/f'replay1/split{i}';z=load(p);prev=load(r.parent/f'V044/replay1/split{i}');assert set(z)==set(prev)|{'ranks0','prefix0'}
 for key in prev:
  if key!='dt':np.testing.assert_array_equal(z[key],prev[key],err_msg=key)
 del prev
 ranks=z['ranks0'].astype(int);prefix=z['prefix0'];top=z['top0'];y=z['label'];C=len(set(y));N=json.loads((p/'check.json').read_bytes())['nphoto'];R=z['source'][:,12,12].astype(int)
 assert np.array_equal((ranks>0).sum(1),R);changed=(prefix!=top).any(1);swap=(np.sort(prefix,axis=1)!=np.sort(top,axis=1)).any(1);diff=((ranks>0)&(ranks<=200)).sum(1)!=z['hits'][:,12];print(i,'order, sets, count changes',changed.sum(),swap.sum(),diff.sum())
 w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000);n=np.bincount(y);base=z['metrics'][:,12,0].astype('d')*100
 for k in [0,100,200,500,1000]:
  score=[]
  for row,m in zip(ranks,R):
   a=row[:m];assert np.all(np.diff(a)>0) and a[-1]<=N and a[0]>0
   j=np.arange(1,m+1);new=np.where(a<=k,j,a-(k-(a<=k).sum()));v=(j/new).mean()
   h=np.zeros(N,bool);h[a-1]=True;sim=np.r_[h[:k][h[:k]],h[k:],h[:k][~h[:k]]];check=(sim.cumsum()[sim]/(1+np.flatnonzero(sim))).mean();assert abs(v-check)<1e-12;score.append(100*v)
  score=np.array(score);delta=score-base
  if k==0:np.testing.assert_allclose(score,base,atol=1e-4)
  for key,x in [('level',score),('gain',delta)]:
   b=np.bincount(y,x);jack=(b.sum()-b)/(n.sum()-n);o=[i,k,key,x.mean(),*np.quantile((w@b)/(w@n),[.025,.975]),jack.min(),jack.max()];out.append(o);print(i,k,key,*np.round(o[3:],4))
with (r/'prefix.csv').open('w',encoding='utf-8-sig',newline='') as f:
 o=csv.writer(f);o.writerow('split k metric value lo hi minleave maxleave'.split());o.writerows(out)
