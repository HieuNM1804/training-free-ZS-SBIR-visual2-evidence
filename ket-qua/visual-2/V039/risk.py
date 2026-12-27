import numpy as np,json,csv,hashlib
from pathlib import Path as P
root=P(__file__).resolve().parent;out=[];old=[0,1,2,3,4,5,6,12,2,3,21,11,22,17,18]
def load(f):
 g=max(f.glob('*.npz'));assert hashlib.sha256(g.read_bytes()).hexdigest()==json.loads(g.with_suffix('.json').read_bytes())['sha'];return dict(np.load(g))
for i in [1,2]:
 z,x,t=[load(root.parent/q/f'split{i}') for q in ['V038/replay1','V037/pilot1','V022/full1']];ix=z['index'];y=z['label'];c=len(set(y));w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000);b=lambda v:np.bincount(y,v,minlength=c)
 np.testing.assert_array_equal(z['base_sha'],x['score_sha']);np.testing.assert_array_equal(z['old_sha'],t['score_sha'][ix]);g=np.unpackbits(z['packed'],axis=2).astype(bool);np.testing.assert_array_equal(g.sum(2),z['hits']);idx=np.arange(len(ix));src=g[idx,:,z['src']];np.testing.assert_array_equal(src,z['source'][:,:,0]<=200);g[idx,:,z['src']]=False;u=g[:,old].any(1);s=t['src'];h=t['metrics'][:,:,2*i-2].max(1)<.5;hard=(2*(np.bincount(s,h)[s]-h)>np.bincount(s)[s]-1)[ix]
 v=load(root/f'replay1/split{i}');assert set(v)==set(z)|{'top0'}
 for key in z:
  if key!='dt':np.testing.assert_array_equal(v[key],z[key],err_msg=key)
 ids=v['top0'];assert ids.shape==(len(ix),200) and (np.diff(np.sort(ids,axis=1),axis=1)>0).all()
 q=idx[:,None];present=g[q,12,ids];np.testing.assert_array_equal(present.sum(1),g[:,12].sum(1));panel=sorted(set(old)-{12});assert len(panel)==12
 hi=g[:,panel].sum(1)[q,ids]>6;high=present&hi;low=present&~hi;ones=np.ones((1,c));leave=1-np.eye(c);T=np.vstack([ones,leave,w]);cm=(y[:,None]==np.arange(c)).T.astype(float)
 for j in [7,13,14,16]:
  gone=~g[q,j,ids]
  for meth in ['rank','within10']:
   def aggregate(a):return cm@a if meth=='rank' else a.reshape(len(ix),20,10).sum(2)
   a,h,l,u=map(aggregate,[low,high,low&gone,high&gone]);res=[]
   if meth=='within10':
    denom=np.maximum(a+h,1);num=cm@((l*h-u*a)/denom).sum(1);wt=cm@((a*h)/denom).sum(1);res=100*(T@num)/(T@wt)
   else:
    for chunk in np.array_split(T,25):
     A,H,L,U=map(lambda m:chunk@m,(a,h,l,u));den=np.maximum(A+H,1);res.extend(100*((L*H-U*A)/den).sum(1)/((A*H)/den).sum(1))
   res=np.array(res);assert np.isfinite(res).all();ci=np.quantile(res[c+1:],[.025,.975]);jack=res[1:c+1];row=[i,z['modes'][j],meth,int(((a.sum(0)>0)&(h.sum(0)>0)).sum()) if meth=='rank' else int(((a>0)&(h>0)).sum()),int(l.sum()),int(u.sum()),res[0],*ci,jack.min(),jack.max()];out.append(row);print(*row[:6],*np.round(row[6:],4))
with (root/'risk.csv').open('w',encoding='utf-8-sig',newline='') as f:
 o=csv.writer(f);o.writerow('split mode match strata low_lost high_lost delta lo hi min_leave max_leave'.split());o.writerows(out)
