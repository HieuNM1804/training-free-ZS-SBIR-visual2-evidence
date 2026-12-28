from pathlib import Path as P
import numpy as np, itertools,csv,hashlib,json
r=P(__file__).resolve().parent
rows=[]
for i in [1,2]:
 d=r/'pilot2'/f'split{i}';f=max(d.glob('*.npz')); assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  y=z['label'];a=z['metrics'].astype('d')*100;names=z['modes'].tolist();ix=z['index']
 assert names[21:]==[a+str(k) for k in range(16) for a in 'NF']
 cnt=np.bincount(y);C=len(cnt);assert (cnt==12).all();b=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)/C
 for j,k in [(1,22),(13,22),(7,48),(14,52),(15,51),(19,21),(20,47)]:np.testing.assert_array_equal(a[:,j],a[:,k])
 for m,k in [(0,'ap_all'),(2,'ap200')]:
  gap=a[:,22::2,m]-a[:,21::2,m];phi=np.zeros((len(y),4));counts=0
  for order in itertools.permutations(range(4)):
   t=0
   for j in order:
    after=t|(1<<j);phi[:,j]+=gap[:,after]-gap[:,t];t=after
   counts+=1
  phi/=counts;np.testing.assert_allclose(phi.sum(1),gap[:,15]-gap[:,0],atol=1e-10)
  for name,x in zip(['attention_bias','residual','mlp','ln_beta','residual_minus_mlp','total'],[*phi.T,phi[:,1]-phi[:,2],gap[:,15]-gap[:,0]]):
   c=np.bincount(y,x)/cnt;depth=b@c;row=[i,k,name,x.mean(),*np.quantile(depth,[.025,.975]),sum(c>0),min((c.sum()-c)/(C-1)),max((c.sum()-c)/(C-1))];rows.append(row)
   if m==2*i-2:print(*row[:3],*[round(v,4) for v in row[3:]])
with (r/'shapley.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f);w.writerow('split metric term delta lo hi positive leave_min leave_max'.split());w.writerows(rows)
