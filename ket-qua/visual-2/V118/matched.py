from pathlib import Path
import hashlib,json,csv,numpy as np
r=Path(__file__).resolve().parent
out=[]
for split,n in ((1,300),(2,252)):
 def data(j):
  f=r.parent/f'V{j}/pilot1/split{split}/{n:05}.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];return np.load(f,allow_pickle=False)
 a,b=data(118),data(117)
 for k in ['index','src','path','label','photo_labels']:np.testing.assert_array_equal(a[k],b[k])
 np.testing.assert_array_equal(a['metrics'][:,27],b['metrics'][:,7]);y=a['label'];K=len(set(y));X=a['matched'];W=np.random.default_rng(42).multinomial(K,[1/K]*K,10000)
 p,i,j=np.nonzero(X[:,:,:1]>0);h=X[p,i];assert (h[:,0]>200).all() and (h[:,0]<=1000).all();print('eligible',split,len(h),sum(h[:,3]>0))
 for q,src in [(1,b),(2,a)]:
  band=src['vs_strong'][:,0,1]
  for index,mask in enumerate([h[:,q]<=200,(h[:,q]>200)&(h[:,q]<=1000),h[:,q]>1000]):
   np.testing.assert_array_equal(np.bincount(p[mask],minlength=n),band[:,index,0]);np.testing.assert_allclose(np.bincount(p[mask],weights=h[mask,3]*h[mask,q+4],minlength=n),band[:,index,11]-band[:,index,12],atol=1e-6)
 good=h[:,3]>0;h=h[good];ids=y[p[good]]*1001+h[:,0].astype(int);s=K*1001
 case=h[:,1]>1000;ctrl=(h[:,1]>200)&~case
 def bins(m,v=None):return np.bincount(ids[m],weights=v[m] if v is not None else None,minlength=s)
 ca=bins(case);co=bins(ctrl);ok=(ca>0)&(co>0);den=(ca*ok).reshape(K,-1).sum(1);print('matched',sum(ca),den.sum(),sum(ok),sum(den>0))
 for k,name in [(3,'negatives'),(4,'before'),(5,'delta117'),(6,'delta118'),(2,'rank118')]:
  v=h[:,k];c=bins(case,v);g=bins(ctrl,v)*ca/co.clip(1);t=((c-g)*ok).reshape(K,-1).sum(1);lo=(t.sum()-t)/(den.sum()-den);x=[split,name,int(den.sum()),c[ok].sum()/den.sum(),g[ok].sum()/den.sum(),t.sum()/den.sum(),*np.quantile((W@t)/(W@den),[.025,.975]),min(lo),max(lo)];print(name,np.round(x[3:],6));out.append(x)
with (r/'matched.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split stat matched fallen stayed delta lo95 hi95 min_leave max_leave'.split());w.writerows(out)
