from pathlib import Path
import json,hashlib,numpy as np,csv
d=Path(__file__).resolve().parent
rows=[]
for i,n in [(1,300),(2,252)]:
 def load(k):
  f=d.parent/f'V{k}/pilot1/split{i}/{n:05}.npz'
  assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  with np.load(f,allow_pickle=False) as z:return dict(z)
 a=load(124);ref=load(123);m=a['modes'];x=a['metrics'].astype(float)*100;y=a['label'];C=np.bincount(y);k=len(C)
 for key in ('index','path','src','label'):np.testing.assert_array_equal(a[key],ref[key])
 for name in 'CLIP FP Qproj P01 Psham SR IR QprojSR QprojSham V105 V107 AR FAR NP AR_FAR NP_FP FP_NP FAR_AR RootAR RootFP'.split():
  np.testing.assert_array_equal(a['metrics'][:,list(m).index(name)],ref['metrics'][:,list(ref['modes']).index(name)])
 np.testing.assert_array_equal(a['metrics'][:,51],ref['metrics'][:,7])
 assert list(m[7:10])==['B','Q','P']
 print(i,'B and P per-query APall changes,max absolute pp',np.sum(x[:,7,0]!=x[:,9,0]),max(abs(x[:,7,0]-x[:,9,0])))
 W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 for j,h in [(7,9),(7,8),(8,17),(8,18),(9,17),(7,17),(7,18),(7,13),(7,14),(7,19),(7,20),(7,15),(9,18)]:
  v=x[:,j,2*i-2]-x[:,h,2*i-2];s=np.bincount(y,weights=v);loo=(s.sum()-s)/(n-C)
  r=[i,m[j]+'-'+m[h],v.mean(),*np.quantile(W@s/(W@C),[.025,.975]),(s>0).sum(),loo.min(),loo.max()];rows.append(r);print(*r[:2],np.round(r[2:],5))
with (d/'side_check.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split contrast mean lo95 hi95 wins min_leave max_leave'.split());w.writerows(rows)
