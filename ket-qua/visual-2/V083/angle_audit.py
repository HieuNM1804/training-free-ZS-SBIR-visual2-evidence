from pathlib import Path as P
import numpy as np,json,hashlib,csv
r=P(__file__).resolve().parents[1];rows=[]
for i in (1,2):
 def get(j):
  p=max((r/f'V{j:03}/pilot1/split{i}').glob('*.npz'))
  assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
  with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in ['label','src','photo_labels','index','top_ids','metrics','hits','modes','top_delta','comps']}
 a=get(82);z=get(83)
 for k in ['label','index','src','photo_labels','modes']:np.testing.assert_array_equal(a[k],z[k])
 for k,j in [(1,1),(7,15),(15,13),(17,17),(18,18)]:np.testing.assert_array_equal(a['metrics'][:,k],z['metrics'][:,j])
 for k,j in [(1,7),(7,3),(5,5)]:np.testing.assert_array_equal(a['top_ids'][:,k],z['top_ids'][:,j])
 y=z['label'];g=z['photo_labels'];cols=[]
 for b,c,t,v in zip(a['top_ids'],z['top_ids'],y,z['src']):
  good=lambda x:set(x[(g[x]==t)&(x!=v)])
  lost=good(b[5])-good(b[6]);cols.append([len(lost)]+[len(lost&good(c[j])) for j in (3,4,7,1,6)])
 u=np.array(cols);print(i,u.sum(0));assert u[:,0].sum()==[5707,4754][i-1]
 n=np.bincount(y);C=len(n);w=np.random.default_rng(42).multinomial(C,[1/C]*C,size=10000)
 def report(name,x,t):
  h=np.bincount(y,weights=x);t=np.bincount(y,weights=t);loo=(h.sum()-h)/(t.sum()-t);assert (w@t>0).all()
  row=[i,name,h.sum()/t.sum(),*np.quantile((w@h)/(w@t),[.025,.975]),loo.min(),loo.max()];rows.append(row);print(name,*np.round(row[2:],5))
 ap=z['metrics'][:,:,2*i-2].astype(float)*100
 for j,k in [(13,14),(7,19),(13,15),(14,15)]:report(z['modes'][j]+' minus '+z['modes'][k],ap[:,j]-ap[:,k],np.ones(len(y)))
 for j,name in enumerate(['Null','Angle','Reverse','B','Equal'],1):report('recovered '+name,u[:,j],u[:,0])
 report('recovered Null minus Angle',u[:,1]-u[:,2],u[:,0])
with (r/'V083/angle_audit.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split contrast estimate lo95 hi95 min_leave max_leave'.split());w.writerows(rows)
