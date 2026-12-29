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
  if j!=2*i-2:continue
  for name in 'AR FAR AR_FAR NP FP NP_FP QprojSR'.split():
   np.testing.assert_array_equal(x[name],v['metrics'][idx,list(v['modes']).index(name),j].astype(float)*100)
  u=x['FAR']>x['AR_FAR'];w=x['FP']>x['NP_FP']
  for name,mask in [('all',y>=0),('both',u&w),('neither',~u&~w),('mixed',u^w)]:
   h=np.bincount(y,weights=mask,minlength=K);den=W@h;valid=den>0;assert valid.sum()>=9990 and h.max()<h.sum()
   for mode in 'B Q P RootB RootQ RootP Reverse Sensitivity Sum Angle Null GateCLIP GateCQ GateCP'.split():
    for ref in (['CLIP'] if mode.startswith('Gate') else ['QprojSR','RootB','V105','V107','Angle','RootP'] if mode in ('B','Sensitivity') else ['QprojSR']):
     z=x[mode]-x[ref];t=np.bincount(y,weights=z*mask,minlength=K);l=(t.sum()-t)/(mask.sum()-h)
     row=[i,name,mode,ref,mask.sum(),sum(h>0),valid.sum(),z[mask].mean(),*np.quantile((W@t)[valid]/den[valid],[.025,.975]),sum(t>0),l.min(),l.max()];rows.append(row)
     if mode=='B' and (name=='all' or ref=='QprojSR'):print(*row[:7],np.round(row[7:],3))
     cl.extend([i,name,mode,ref,k,int(h[k]),t[k]/h[k] if h[k] else '',l[k]] for k in range(K))
for fn,head,data in [('contrast.csv','split group mode ref n classes valid mean lo95 hi95 wins min_leave max_leave',rows),('contrast_class.csv','split group mode ref label n gain leave_out',cl)]:
 with (d/fn).open('w',newline='') as f:
  out=csv.writer(f);out.writerow(head.split());out.writerows(data)
