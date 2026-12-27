from pathlib import Path as P
import numpy as np,hashlib,json,csv
root=P(__file__).resolve().parent;rows=[];details=[]
def load(d):
 f=max(d.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];return dict(np.load(f,allow_pickle=False))
for i in (1,2):
 p=root/f'replay1/split{i}';z=load(p);x=load(root.parent/f'V039/replay1/split{i}');assert set(z)==set(x)|{'negid','negvote','debits'}
 for k in x:
  if k!='dt':np.testing.assert_array_equal(z[k],x[k],err_msg=k)
 del x
 y=z['label'];ids=z['negid'];top=z['top0'];N=len(y);C=len(set(y));w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000);b=lambda v:np.bincount(y,v,minlength=C)
 np.testing.assert_array_equal(top,ids[:,12]);assert np.all(np.diff(np.sort(ids.astype(int),axis=2),axis=2)>0)
 neg=~np.take_along_axis(np.unpackbits(z['packed'][:,12],axis=1),top,1).astype(bool)
 assert np.all(neg.sum(1)==200-z['hits'][:,12]);panel=[0,1,2,3,4,5,6,11,17,18,21,22]
 def member(k):return np.stack([np.isin(a,c) for a,c in zip(top,ids[:,k])])
 votes=sum(member(j).astype(int) for j in panel);np.testing.assert_array_equal(votes,z['negvote']);H=neg&(votes>=7);L=neg&~H;arr=z['debits'];assert (arr>=0).all() and (arr[:,::2]>=arr[:,1::2]).all()
 def record(mode,name,num,den):
  a=b(num);c=b(den);ci=np.quantile(100*(w@a)/(w@c),[.025,.975]);loo=100*(a.sum()-a)/(c.sum()-c);row=[i,mode,name,a.sum(),c.sum(),100*a.sum()/c.sum(),*ci,loo.min(),loo.max()];rows.append(row)
  if mode in ('B','V016'):print(i,mode,name,np.round(row[3:],4))

 for j,k in enumerate([12,7,13,14,16]):
  name=z['modes'][k];a=z['source'][:,k];den=1-1/a[:,12]-a[:,8];src=(a[:,0]-a[:,1])/(a[:,0]*a[:,12]);np.testing.assert_allclose(den+src,z['loss'][:,k],atol=1e-10)
  base=arr[:,2*j+1];allmass=arr[:,2*j];h=(base*H).sum(1);l=(base*L).sum(1);rest=den-h-l
  assert np.min(rest)>-1.e-9 and np.max((allmass-base).sum(1)-src)<1.e-9
  assert not np.any(allmass[~neg]);np.testing.assert_allclose(1-z['metrics'][:,k,0],src+h+l+rest,atol=1e-6)
  keep=member(k)
  for mask,tag in [(H,'H'),(L,'L')]:record(name,'retained_'+tag,(mask&keep).sum(1),mask.sum(1))
  for label,val in [('H',h),('L',l),('rest',rest),('H_plus_L',h+l)]:record(name,label,val,den)
  if j==0:record(name,'H_count',H.sum(1),neg.sum(1))
  for n,a0 in enumerate(zip(h,l,rest,src)):details.append([i,name,int(z['index'][n]),int(y[n]),*a0])
for f,cols,data in [('negatives.csv','split mode group numerator denominator pct lo hi minleave maxleave',rows),('per_query.csv','split mode query cls H L rest src',details)]:
 with (root/f).open('w',encoding='utf-8-sig',newline='') as o:
  s=csv.writer(o);s.writerow(cols.split());s.writerows(data)
