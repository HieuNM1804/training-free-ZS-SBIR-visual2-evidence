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
 for name,h,v in [('positive',t>0,None),('shuffled',f>0,None),('centered',b>0,None),('common',m,a),('cosine',a,scale)]:
  cls=lambda q:np.bincount(y,q.mean(1));num=cls(h);den=cls(np.ones_like(a) if v is None else v);ci=np.quantile(w@num/(w@den),[.025,.975]);jack=(num.sum()-num)/(den.sum()-den);row=[i,name,num.sum()/den.sum(),*ci,jack.min(),jack.max(),int((h>0).sum())];out.append(row);print(*row[:2],*np.round(row[2:],6))
with (r/'V041/signs.csv').open('w',encoding='utf-8-sig',newline='') as g:
 wr=csv.writer(g);wr.writerow('split measure ratio lo hi min_leave max_leave positive_patches'.split());wr.writerows(out)
