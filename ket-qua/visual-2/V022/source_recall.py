from pathlib import Path as P
import csv,hashlib,json,numpy as np
r=P(__file__).resolve().parent
rows=[]
for i in (1,2):
 d=r/f'full1/split{i}';f=max(d.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 z=np.load(f,allow_pickle=False);y=z['label'];m=z['metrics'][:,:,2*i-2].astype(float)*100
 assert z['modes'][7]=='B' and z['source_indices'].tolist()==[0,4,5,6,7,8,9]
 x=z['source'][:,7];np.testing.assert_allclose(x[:,1],x[:,3]-x[:,4]);hit=x[:,0]<=200
 hard=m.max(1)<50;C=len(np.unique(y));w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)
 for cohort,mask in [('all',m[:,0]>=0),('hard',hard),('other',~hard),('native_low',m[:,0]<50)]:
  for name,g in [('any',mask),('in200',mask&hit),('out200',mask&~hit)]:
   n=np.bincount(y[g],minlength=C);b=w@n;valid=b>0
   ci=lambda v:np.quantile((w[valid]@np.bincount(y[g],weights=v[g],minlength=C))/b[valid],[.025,.975])
   row=[i,cohort,name,g.sum(),hit[g].sum(),100*hit[g].mean(),*ci(100.*hit),m[g,7].mean(),x[g,2].mean(),x[g,3].mean(),x[g,4].mean(),x[g,1].mean(),*ci(x[:,1]),(100*z['late'][g,7]).mean(),valid.sum()];rows.append(row)
   if cohort in ['hard','other']:print(row[:5],np.round(row[5:-1],5))
with (r/'source_recall.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('split group origin n hits pct lo hi primary_ap source other_pos negative gap gap_lo gap_hi late_loss_all valid'.split());w.writerows(rows)
