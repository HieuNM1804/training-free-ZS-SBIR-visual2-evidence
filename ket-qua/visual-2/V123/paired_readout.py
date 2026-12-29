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
  for space in ['','Had']:
   base=space or 'raw'
   gains={}
   for name in 'AR_FAR FAR_AR FAR NP_FP FP_NP FP'.split():
    assert np.array_equal(x[name],v['metrics'][idx,list(v['modes']).index(name),j].astype(float)*100)
    gains[name]=x['Root'+name]-x[space+name]
    stat(base+'_root_gain_'+name,gains[name])
   for tag,nc,pc in [('sketch','AR_FAR','NP_FP'),('photo','FAR_AR','FP_NP')]:
    clin=gains[nc]-gains['FAR'];patch=gains[pc]-gains['FP']
    stat(base+'_'+tag+'_cls_minus_patch',clin-patch)
    if j==2*i-2:print(i,rows[-1][2],np.round(rows[-1][3:],4))
for fn,header,data in [('paired_readout.csv','split cut effect mean lo95 hi95 wins min_leave max_leave',rows),('paired_classes.csv','split cut effect class_id mean leave_out',cl)]:
 with (d/fn).open('w',newline='') as f:
  w=csv.writer(f);w.writerow(header.split());w.writerows(data)
