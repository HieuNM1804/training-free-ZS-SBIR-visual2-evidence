from pathlib import Path as P
import hashlib,csv,json,numpy as np
d=P(__file__).resolve().parent;rows=[];cl=[]
def load(p):
 assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
 with np.load(p,allow_pickle=False) as a:return {k:a[k] for k in ['index','label','metrics','modes']}
for i,n,N in [(1,300,14179),(2,252,12694)]:
 a=load(d/f'pilot1/split{i}/{n:05}.npz');v=load(d.parent/f'V067/full2/split{i}/{N}.npz');idx=a['index'];y=a['label'];c=np.bincount(y);K=len(c);assert (c==12).all()
 W=np.random.default_rng(42).multinomial(K,[1/K]*K,10000);den=W@c
 np.testing.assert_array_equal(v['index'][idx],idx);np.testing.assert_array_equal(v['label'][idx],y)
 for cut,j in [('all',0),('200',2)]:
  x=dict(zip(a['modes'],a['metrics'][:,:,j].astype(float).T*100))
  def stat(name,z):
   t=np.bincount(y,weights=z);l=(t.sum()-t)/(n-c);s=[i,cut,name,z.mean(),*np.quantile(W@t/den,[.025,.975]),sum(t>0),l.min(),l.max()];rows.append(s)
   cl.extend([i,cut,name,k,t[k]/c[k],l[k]] for k in range(K))
  for tag,names in [('cls','AR AR_FAR FAR_AR FAR'),('patch','NP NP_FP FP_NP FP')]:
   for name in names.split():np.testing.assert_array_equal(x[name],v['metrics'][idx,list(v['modes']).index(name),j].astype(float)*100)
   def decompose(prefix):
    nn,nf,fn,ff=[x[prefix+m] for m in names.split()];return {'Q_N':fn-nn,'Q_F':ff-nf,'P_N':nf-nn,'P_F':ff-fn,'joint':ff-nn,'interaction':ff-fn-nf+nn}
   r,h,u=map(decompose,['','Had','Root'])
   for key in r:
    for prefix,z in [('raw',r[key]),('root',u[key]),('rotated',h[key]),('raw_minus_root',r[key]-u[key]),('rotated_minus_root',h[key]-u[key])]:stat(tag+'_'+key+'_'+prefix,z)
  for name in ['QprojSR','FP','V105','V107','Null','Angle','Reverse','Q','P']:stat('B_minus_'+name,x['B']-x[name])
  for name in ['RootCQ','RootCP','RootCLIP']:stat(name+'_minus_CLIP',x[name]-x['CLIP'])
  for name in ['Q','P']:stat(name+'_minus_QprojSR',x[name]-x['QprojSR'])
for fn,header,data in [('power.csv','split cut effect mean lo95 hi95 wins min_leave max_leave',rows),('power_class.csv','split cut effect class_id mean leave_out',cl)]:
 with (d/fn).open('w',newline='') as f:
  w=csv.writer(f);w.writerow(header.split());w.writerows(data)
for i,c,m,*x in rows:
 if c==['all','200'][i-1] and (m.startswith('cls_Q_F') or m in ['B_minus_QprojSR','B_minus_V105','B_minus_V107','B_minus_Null','B_minus_Angle','patch_Q_F_raw_minus_root','cls_P_F_raw_minus_root']): print(i,m,np.round(x,3))
