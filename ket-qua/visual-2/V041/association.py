from pathlib import Path as P
import sys,hashlib,json,numpy as np,csv
r=P(__file__).resolve().parents[1];out=[]
def load(f):
 g=max(f.glob('*.npz'));assert hashlib.sha256(g.read_bytes()).hexdigest()==json.loads(g.with_suffix('.json').read_bytes())['sha'];return dict(np.load(g,allow_pickle=False))
for i in [1,2]:
 x=load(r/f'V040/pilot1/split{i}');z=load(r/f'V041/replay1/split{i}');assert set(z)==set(x)|{'trace'}
 for k in x:
  if k!='dt':np.testing.assert_array_equal(z[k],x[k],err_msg=k)
 y=z['label'];c=len(set(y));w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000);a,b,d,e,m,t,f,n,o=z['trace'].astype('d').transpose(2,0,1)
 scale=np.sqrt(n*o);assert (scale>0).all();resid=np.max(abs(a-b-d-e+m)/scale);assert resid<2e-5 and np.max(abs(t*np.sqrt(n)-a)/scale)<2e-5
 print(i,'matched',len(y),a.size,'max error',resid,'proj range',t.min(),t.max(),'centered',b.min(),b.max())
 ap=z['metrics'][:,:,2*i-2].astype(float)*100
 def demean(x):return x-(np.bincount(y,x)/np.bincount(y))[y]
 den=scale.mean(1);mean=m[:,0];local=-b.mean(1);G=z['source'][:,12,4]
 mat=np.stack([demean(q) for q in (local,ap[:,12],G,ap[:,7]-ap[:,12],den,mean)],1)
 S=np.stack([mat[y==j].T@mat[y==j] for j in range(c)])
 def assoc(W,adjust):
  cov=(W@S.reshape(c,-1)).reshape(-1,6,6);u=cov[:,:4,:4]
  if adjust:u=u-cov[:,:4,4:]@np.linalg.solve(cov[:,4:,4:],cov[:,4:,:4])
  return u[:,0,1:]/np.sqrt(u[:,0,:1]*np.diagonal(u,axis1=1,axis2=2)[:,1:])
 for adj in [False,True]:
  a=assoc(np.vstack([np.ones(c),1-np.eye(c),w]),adj);assert np.isfinite(a).all()
  for j,name in enumerate(['V016_AP','V016_gap','V040_AP_delta']):
   row=[i,adj,name,a[0,j],*np.quantile(a[c+1:,j],[.025,.975]),a[1:c+1,j].min(),a[1:c+1,j].max()];out.append(row);print(*row[:3],*np.round(row[3:],4))
with (r/'V041/association.csv').open('w',encoding='utf-8-sig',newline='') as q:
 o=csv.writer(q);o.writerow('split adjusted measure correlation lo hi min_leave max_leave'.split());o.writerows(out)
