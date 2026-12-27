from pathlib import Path as P
import numpy as np,csv,json,hashlib
r=P(__file__).resolve().parent;rows=[];summary=[];fields=(r/'fields.txt').read_text().split()
def load(p):
 f=max(p.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];return dict(np.load(f,allow_pickle=False))
for i in (1,2):
 d=r/f'replay1/split{i}';z=load(d);x=load(r.parent/f'V031/pilot1/split{i}');assert set(z)==set(x)|{'shift'}
 for k in x:
  if k!='dt':np.testing.assert_array_equal(z[k],x[k],err_msg=k)
 y=z['label'];c=len(set(y));w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000);n=np.bincount(y)
 print('identical',i,len(y));assert len(y)==12*c
 for j,b in enumerate((16,7,15,17,18)):
  a=z['shift'][:,j];key=z['modes'][b];m=z['metrics'][:,b,0]-z['metrics'][:,12,0];np.testing.assert_allclose(a[...,3].sum((1,2,3)),m,atol=1.e-6)
  np.testing.assert_allclose(a[:,:,2,:,1].sum((1,2))-a[:,:,:,2,2].sum((1,2)),z['late'][:,12]-z['late'][:,b],atol=1e-6)
  u=a[:,0];g=u[...,3]*100;deeper=g[:,:2,2].sum(1);up=g[:,2,:2].sum(1);stay=g[:,2,2];front=g[:,:2,:2].sum((1,2));source=a[:,1,:,:,3].sum((1,2))*100
  for h in range(2):
   for old in range(3):
    for new in range(3):rows.append([i,key,h,old,new,*a[:,h,old,new,:].sum(0)])
  for metric,v in [('near',front),('fall',deeper),('rise',up),('deep',stay),('net',deeper+up),('test',stay-deeper-up),('source',source),('all',m*100)]:
   t=np.bincount(y,v);ci=np.quantile(w@t/(w@n),[.025,.975]);loo=(t.sum()-t)/(len(y)-n);row=[i,key,metric,v.mean(),*ci,int((t>0).sum()),loo.min(),loo.max()];summary.append(row)
   if j==0:print(metric,*np.round(row[3:],5))
for name,head,data in [('cells',['split','mode','source','old','new']+fields,rows),('effects','split mode group delta lo hi wins minleave maxleave'.split(),summary)]:
 with (r/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  o=csv.writer(f);o.writerow(head);o.writerows(data)
