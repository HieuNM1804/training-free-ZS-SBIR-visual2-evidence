from pathlib import Path
import numpy as np,csv,hashlib,json
r=Path(__file__).resolve().parents[1]; rows=[]
for i,n in [(1,300),(2,252)]:
 def load(j):
  p=r/f'V{j:03}/pilot1/split{i}/00{n}.npz'
  assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
  return np.load(p,allow_pickle=False)
 with load(93) as v:
  y=v['label']; k=len(np.unique(y));assert (np.bincount(y)==12).all()
  m=lambda j:v['metrics'][:,j,2*i-2].astype(float)*100
  assert list(v['modes'][21:])==['PatchOnly','ClsOnly','FPRelay']
  a,b,c,d,t,g=map(m,[17,21,22,7,1,23])
  W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)/k
  for name,x in [('00',a),('01',b),('10',c),('11',d),('01-10',b-c),('01-00',b-a),('11-10',d-c),('10-00',c-a),('11-01',d-b),('interaction',d-c-b+a),('FPRelay-FP',g-t),('B-Equal',d-m(19)),('P-SR',m(9)-a),('Opposite-SR',m(20)-a)]:
   avg=np.bincount(y,weights=x)/12;leave=(avg.sum()-avg)/(k-1)
   row=[i,name,x.mean(),*np.quantile(W@avg,[.025,.975]),int((avg>0).sum()),leave.min(),leave.max()];rows.append(row);print(i,name,*[round(float(z),4) for z in row[2:]])
with (r/'V093/relay.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split cls_patch effect lo hi wins leave_min leave_max'.split());w.writerows(rows)
