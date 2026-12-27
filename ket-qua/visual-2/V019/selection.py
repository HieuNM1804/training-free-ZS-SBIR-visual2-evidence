from pathlib import Path as P
import numpy as np,csv,json,hashlib
r=P(__file__).resolve().parent;out=[]
for i in [1,2]:
 import re
 def load(d):
  f=max(d.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];return np.load(f,allow_pickle=False)
 base=load(r.parent/f'V003/full1/split{i}');keys=['path','src','label','source','late','metrics'];parts=[]
 for rec in csv.DictReader((r.parent/'checked.csv').read_text('utf-8-sig').splitlines()):
  if not rec['label'].startswith('pilot') or rec['run']>'V019':continue
  t=load(r.parent/rec['run']/rec['label']/f'split{i}');ix=t['index'];assert np.array_equal(t['modes'][:7],base['modes'])
  for k in ['path','label','metrics']:
   np.testing.assert_array_equal(t[k][:,:7] if k=='metrics' else t[k],base[k][ix])
  parts.append({k:(t[k][:,:7] if t[k].ndim>1 else t[k]) for k in keys})
 z={k:np.concatenate([t[k] for t in parts]) for k in keys};z['modes']=base['modes'];y=z['label'];ids=z['src'];n=len(y);assert len(parts)==17 and len(set(z['path']))==n==[5100,4284][i-1]
 names=[re.sub(r'-[0-9]+$','',str(P(p).with_suffix(''))) for p in z['path']]
 assert len(set(zip(names,ids)))==len(set(names))==len(set(ids))
 c=len(np.unique(y));ap=z['metrics'][:,:,2*i-2].astype(float)*100;bad=(ap<50).all(1);C=np.random.default_rng(42).multinomial(c,[1/c]*c,10000)
 ct=np.bincount(ids);ok=ct[ids]>1;print(i,n,ok.sum(),(bad&ok).sum(),len(set(ids[bad&ok])))
 for j,name in enumerate(z['modes']):
  if name not in ['CLIP','FP','SR','Psham']:continue
  a=z['source'][:,j];v=np.stack([ap[:,j],a[:,6],-a[:,7],a[:,4],a[:,5],z['late'][:,j]*100],axis=1)
  assert np.allclose(v[:,1]+v[:,2],v[:,3]);m=np.array([np.bincount(ids,x,minlength=len(ct))[ids] for x in v.T]).T
  diff=(m-ct[ids,None]*v)/np.maximum(1,ct[ids,None]-1)
  for g,sel in [('all_low',ok&bad),('others',ok&~bad),('CLIP_low',ok&(ap[:,0]<50)),('CLIP_only_bad',ok&(ap[:,0]<25)),('all',ok)]:
   q=np.bincount(y[sel],minlength=c);den=C@q;T=np.array([np.bincount(y[sel],x[sel],minlength=c) for x in diff.T]).T
   assert np.allclose(T[:,1]+T[:,2],T[:,3]);bs=(C@T)/den[:,None];mu=T.sum(0)/sel.sum()
   for key,x,zs in zip(['AP','positive','minus_negative','margin','source','late_loss_all'],mu,bs.T):
    out.append([i,name,g,int(sel.sum()),key,x,*np.quantile(zs,[.025,.975])]);
    if name=='SR' and g in ('CLIP_low','all'):print(*out[-1])
with (r/'selection.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('split mode group n statistic change lo hi'.split());w.writerows(out)
