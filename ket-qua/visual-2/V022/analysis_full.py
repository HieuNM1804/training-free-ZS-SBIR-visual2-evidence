from pathlib import Path as P
import numpy as np,csv,json,hashlib
r=P(__file__).resolve().parent;rows=[]
for i in (1,2):
 d=r/f'full1/split{i}';f=max(d.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];z=np.load(f);names=list(z['modes']);assert names[7]=='B' and names[5]=='SR' and z['comps'][1].tolist()==[5,7]
 m=z['metrics'].astype(float)*100;ap=m[:,:,2*i-2];tail=z['late']*100;mass=z['mass'][:,1]*100;y=z['label'];C=len(set(y));ct=np.bincount(y);w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000);den=w@ct
 def emit(name,x):
  t=np.bincount(y,x);lo,hi=np.quantile((w@t)/den,[.025,.975]);loo=(t.sum()-t)/(len(y)-ct);row=[i,name,x.mean(),lo,hi,(t>0).sum(),loo.min(),loo.max()];rows.append(row);print(*row)
 delta=m[:,7,0]-m[:,5,0];net=mass[:,0]-mass[:,1];td=tail[:,5]-tail[:,7]
 for key,x in [('all_AP',delta),('rank_over_1000',td),('rank_le_1000',delta-td),('fixed_minus_damaged',net),('remaining_and_ties',delta-net),('primary',ap[:,7]-ap[:,5]),('optimistic_max',ap.max(1)),('all_rows_below_50',(ap.max(1)<50)*100.)]:emit(key,x)
 for j,k in ((13,5),(14,5),(13,14),(13,0),(14,0),(7,0)):
  x=ap[:,j]-ap[:,k];emit(names[j]+'-'+names[k],x)
  a=next(a for a in csv.DictReader((d/'paired.csv').read_text('utf-8-sig').splitlines()) if a['a']==names[j] and a['b']==names[k]);np.testing.assert_allclose(rows[-1][2:],[float(a[k]) for k in ('diff','lo','hi','wins','min_leave','max_leave')],rtol=0,atol=1e-8)
with (r/'analysis_full.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('split measure mean lo hi wins loo_min loo_max'.split());w.writerows(rows)
