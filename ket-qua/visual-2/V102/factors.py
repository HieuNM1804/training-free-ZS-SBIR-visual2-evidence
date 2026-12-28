from pathlib import Path
import hashlib,csv,numpy as np,json
r=Path(__file__).resolve().parents[1];out=[]
def load(p):
 assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
 return dict(np.load(p,allow_pickle=False))
for i,N,n in [(1,14179,300),(2,12694,252)]:
 v=load(r/f'V102/pilot1/split{i}/{n:05}.npz');u=load(r/f'V067/full2/split{i}/{N}.npz')
 idx=v['index'];y=v['label'];np.testing.assert_array_equal(y,u['label'][idx]);C=np.bincount(y);k=len(C);assert (C==12).all()
 for j,h in [(0,0),(1,1),(20,17),(23,19),(24,18),(17,13),(18,14)]:np.testing.assert_array_equal(v['metrics'][:,j],u['metrics'][idx,h])
 W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 for side,ix in [('both',[20,7,15,1]),('sketch',[23,8,21,1]),('photo',[24,9,22,1])]:
  a,b,c,d=v['metrics'][:,ix,2*i-2].astype(float).T*100
  for name,x in [('B-Rev',b-c),('FP-B',d-b),('dir_N',b-a),('dir_F',d-c),('norm_N',c-a),('int',d-b-c+a),('FP-NP',d-a)]:
   t=np.bincount(y,weights=x);leave=(t.sum()-t)/(n-C)
   row=[i,side,name,x.mean(),*np.quantile((W@t)/(W@C),[.025,.975]),(t>0).sum(),leave.min(),leave.max()];out.append(row);print(i,side,name,*np.round(row[3:],4))
with (r/'V102/factors.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split side contrast mean lo95 hi95 wins min_leave max_leave'.split());w.writerows(out)
