import numpy as np,json,csv,hashlib
from pathlib import Path as P
root=P(__file__).resolve().parent;out=[];old=[0,1,2,3,4,5,6,12,2,3,21,11,22,17,18]
def load(f):
 g=max(f.glob('*.npz'));assert hashlib.sha256(g.read_bytes()).hexdigest()==json.loads(g.with_suffix('.json').read_bytes())['sha'];return dict(np.load(g))
for i in [1,2]:
 z,x,t=[load(root.parent/q/f'split{i}') for q in ['V038/replay1','V037/pilot1','V022/full1']];ix=z['index'];y=z['label'];c=len(set(y));w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000);b=lambda v:np.bincount(y,v,minlength=c)
 np.testing.assert_array_equal(z['base_sha'],x['score_sha']);np.testing.assert_array_equal(z['old_sha'],t['score_sha'][ix]);g=np.unpackbits(z['packed'],axis=2).astype(bool);np.testing.assert_array_equal(g.sum(2),z['hits']);idx=np.arange(len(ix));src=g[idx,:,z['src']];np.testing.assert_array_equal(src,z['source'][:,:,0]<=200);g[idx,:,z['src']]=False;u=g[:,old].any(1);s=t['src'];h=t['metrics'][:,:,2*i-2].max(1)<.5;hard=(2*(np.bincount(s,h)[s]-h)>np.bincount(s)[s]-1)[ix]
 for k in [7,13,14,15,16]:
  for name,m in [('all',y>=0),('majority',hard),('other',~hard)]:
   a=g[:,k]&~g[:,12];f=b((a&~u).sum(1)*m);n=b(a.sum(1)*m);ok=w@n>0;ci=np.quantile(100*(w[ok]@f)/(w[ok]@n),[.025,.975]);loo=100*(f.sum()-f)/(n.sum()-n);row=[i,z['modes'][k],name,m.sum(),n.sum(),f.sum(),100*f.sum()/n.sum(),*ci,loo.min(),loo.max(),(src[:,k]&~src[:,old].any(1)&m).sum(),(g[:,12]&~g[:,k])[m].sum()];out.append(row)
   if name=='all' or k==7:print(i,row[1],name,*np.round(row[3:],3))
with (root/'unseen.csv').open('w',encoding='utf-8-sig',newline='') as f:
 o=csv.writer(f);o.writerow('split method group n entered new pct lo hi minloo maxloo new_source removed'.split());o.writerows(out)
