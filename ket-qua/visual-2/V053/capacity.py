from pathlib import Path as P
import numpy as np, json, hashlib, csv, time
d=P(__file__).resolve().parent;start=time.perf_counter();rows=[];out=[]
for i in (1,2):
 p=d.parent/f'V048/replay1/split{i}';f=max(p.glob('*.npz'));h=hashlib.sha256(f.read_bytes()).hexdigest()
 assert h==json.loads(f.with_suffix('.json').read_bytes())['sha'];print(i,h)
 with np.load(f,allow_pickle=False) as z:
  y=z['label'];src=z['src'];ids,rank=z['deepids'].astype(int).transpose(1,0,2)
  assert z['modes'][12]=='V016' and (np.bincount(y)==12).all()
  counts=z['hits'][:,12];np.testing.assert_array_equal(counts,(rank<=200).sum(1))
 C=len(set(y));w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)
 for name,x in [('top',rank<=200),('deep',rank>1000)]:
  data=[];rng=np.random.default_rng(42)
  for k in range(C):
   a=y==k;s=src[a];id0=ids[a][0];assert (ids[a]==id0).all()
   y0=x[a][:,(id0!=65535)&~np.isin(id0,s)].astype(float);N=y0.shape[1]
   p,q=np.where(np.triu(s[:,None]!=s,1));assert len(p)>0
   h=y0.sum(1);exp=h[p]*h[q]/N;true=(y0@y0.T)[p,q]
   sim=rng.permuted(np.broadcast_to(y0,(256,*y0.shape)),axis=2)
   assert (sim.sum(2)==h).all()
   mc=(sim@sim.transpose(0,2,1))[:,p,q].mean(1)
   data.append([true.mean(),exp.mean(),*mc]);rows.append([i,name,k,N,len(p),true.mean(),exp.mean(),mc.mean()])
  m=np.array(data);a,b=m[:,:2].T;S=m[:,2:].mean(0)
  assert abs(S.mean()-b.mean())<6*S.std(ddof=1)/16
  boot=(w@a)/(w@b);loo=(a.sum()-a)/(b.sum()-b)
  out.append([i,name,a.mean(),b.mean(),S.mean(),a.sum()/b.sum(),*np.quantile(boot,[.025,.975]),loo.min(),loo.max(),int((a>b).sum())]);print(out[-1])
for name,title,values in [('pairs','split metric class photos pairs actual expected simulation',rows),('capacity','split metric actual expected simulation ratio lo hi min_leave max_leave wins',out)]:
 with (d/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as g:
  wr=csv.writer(g);wr.writerow(title.split());wr.writerows(values)
print(time.perf_counter()-start)
