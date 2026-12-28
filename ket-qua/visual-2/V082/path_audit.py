from pathlib import Path as P
import numpy as np,json,hashlib,csv
r=P(__file__).resolve().parents[1];rows=[]
for i in (1,2):
 def get(j):
  p=max((r/f'V{j:03}/pilot1/split{i}').glob('*.npz'))
  assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
  with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in ['label','src','photo_labels','index','top_ids','metrics','hits','modes','top_delta','comps']}
 a=get(81);z=get(82)
 for k in ['label','index','src','photo_labels','modes']:np.testing.assert_array_equal(a[k],z[k])
 for k in [1,17,18,19]:np.testing.assert_array_equal(a['metrics'][:,k],z['metrics'][:,k])
 np.testing.assert_array_equal(a['top_ids'][:,5],z['top_ids'][:,5])
 y=z['label'];g=z['photo_labels'];cols=[]
 for b,c,t,v in zip(a['top_ids'],z['top_ids'],y,z['src']):
  good=lambda x:set(x[(g[x]==t)&(x!=v)])
  F,B,E,S,Q=map(good,[c[5],c[1],c[6],c[7],b[1]])
  cols.append([len(F-Q),len(F-E),len((F-Q)-E),len((F-E)&B),len((F-E)&S),len((F-E)-Q),len((F-B)-E),len((F-S)-E)])
 u=np.array(cols);print(i,u.sum(0));assert u[:,0].sum()==[5723,4928][i-1]
 n=np.bincount(y);C=len(n);w=np.random.default_rng(42).multinomial(C,[1/C]*C,size=10000)
 for name,k,l in [('lost81_also_lost_first',2,0),('restored_cross',3,1),('restored_self',4,1),('lost_first_also_lost81',5,1)]:
  h=np.bincount(y,weights=u[:,k]);t=np.bincount(y,weights=u[:,l]);loo=(h.sum()-h)/(t.sum()-t)
  row=[i,name,int(h.sum()),int(t.sum()),h.sum()/t.sum(),*np.quantile((w@h)/(w@t),[.025,.975]),loo.min(),loo.max()];rows.append(row);print(name,*np.round(row[4:],5))
with (r/'V082/path_audit.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split metric numerator denominator fraction lo hi min_leave max_leave'.split());w.writerows(rows)
