from pathlib import Path as P
import numpy as np,json,tarfile
r=P(__file__).resolve().parent;old=r.parent/'V011/pilot1';new=r/'speed2'
read=lambda p:json.loads(p.read_bytes())
with tarfile.open(old/'code.tgz') as a,tarfile.open(new/'code.tgz') as b:
 assert a.getnames()==b.getnames()
 assert {k for k in a.getnames() if a.extractfile(k).read()!=b.extractfile(k).read()}=={'plan.md','image/run.py'}
T=[]
for i in [1,2]:
 a,b=[d/f'split{i}' for d in [old,new]]
 x,y=[np.load(max(j.glob('*.npz'))) for j in (a,b)]
 assert set(x.files)==set(y.files) and read(a/'check.json')==read(b/'check.json')
 for k in x.files:
  if k!='dt':np.testing.assert_array_equal(x[k],y[k],err_msg=k)
 for f in [a,b]:
  idx=read(f/'index.json');t=read(f/'done.json')['seconds'];ti=idx['ready']['seconds'];assert read(f/'proof/result.json')['passed'];T.append([ti,t-ti,t])
 assert read(a/'index.json')['rgb']==read(b/'index.json')['rgb']
print('All fields except timing matched')
a=np.array(T).reshape(2,2,3);print(a);u,v=a.max(0);print('reduction %',100*(1-v/u))
