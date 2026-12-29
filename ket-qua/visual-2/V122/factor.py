from pathlib import Path as P
import csv,json,hashlib,numpy as np
d=P(__file__).resolve().parent;rows=[];checks=[];classes=[]
def load(p):
 assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
 with np.load(p,allow_pickle=False) as a:return {k:a[k] for k in ('index','label','metrics','modes')}
for i,n,N in [(1,300,14179),(2,252,12694)]:
 a=load(d/f'pilot1/split{i}/{n:05}.npz');v=load(d.parent/f'V067/full2/split{i}/{N}.npz');idx=a['index'];y=a['label'];c=np.bincount(y);K=len(c);assert (c==12).all()
 W=np.random.default_rng(42).multinomial(K,[1/K]*K,10000);den=W@c
 np.testing.assert_array_equal(v['index'][idx],idx);np.testing.assert_array_equal(v['label'][idx],y)
 for j,name in enumerate(a['modes']):
  if name not in v['modes'] or 7<=j<=11:continue
  t=v['metrics'][idx,list(v['modes']).index(name)].astype(float);z=a['metrics'][:,j].astype(float)-t
  checks.append([i,name,(np.abs(z).max(1)>0).sum(),*np.max(np.abs(z),axis=0)*100,*np.mean(z,0)*100])
 for metric,h in [('all',0),('200',2)]:
  x=a['metrics'].astype(float)[:,:,h]*100
  for tag,ix in [('both',[15,33,34,7,32,35,36,19,40,41,37,1]),('sketch',[26,27,28,8,29,30,31,19,42,43,38,39])]:
   nn,nf,fn,ff,ar,nfr,fnr,far,nl,fl,np0,fp=x[:,ix].T
   def stat(name,z):
    t=np.bincount(y,weights=z);l=(t.sum()-t)/(n-c);s=[i,metric,tag,name,z.mean(),*np.quantile(W@t/den,[.025,.975]),sum(t>0),l.min(),l.max()];rows.append(s)
    classes.extend([i,metric,tag,name,k,t[k]/c[k],l[k]] for k in range(K))
    if h==2*(i-1) and name in ['residual','direction_interaction','length_interaction','mlp','bias_LN','total']:print(*s[:4],np.round(s[4:],3))
   def split(name,a,b,c,d):
    direction=(c-a+d-b)/2;length=(b-a+d-c)/2
    np.testing.assert_allclose(d-a,direction+length,atol=1.e-10)
    for key,vec in [('direction',direction),('length',length),('query',d-a),('cross',d-b-c+a)]:stat(key+name,vec)
    return direction,length
   d0,l0=split('_off',nn,nf,fn,ff);d1,l1=split('_on',ar,nfr,fnr,far)
   res=(far-ar)-(ff-nn);mlp=(ff-nn)-(fl-nl);bias=(fl-nl)-(fp-np0)
   total=(far-ar)-(fp-np0);np.testing.assert_allclose(res+mlp+bias,total,atol=1.e-10)
   np.testing.assert_allclose((d1-d0)+(l1-l0),res,atol=1.e-10)
   for name,t in [('residual',res),('direction_interaction',d1-d0),('length_interaction',l1-l0),('direction_minus_length',d1-d0-l1+l0),('direction_dominance_on',d1-l1),('mlp',mlp),('bias_LN',bias),('total',total),('patch',fp-np0),('linear',fl-nl),('drop_residual_N',nn-ar),('drop_residual_F',ff-far)]:stat(name,t)
   if tag=='both':
    for j in [1,13,14,17,18,22,23]:stat('B_minus_'+str(a['modes'][j]),ff-x[:,j])
for file,header,data in [('factor','split metric side effect mean lo95 hi95 wins min_leave max_leave',rows),('ref067','split name mismatches max_all max_p100 max_ap200 max_p200 delta_all delta_p100 delta_ap200 delta_p200',checks),('factor_class','split metric side effect class_id average leave_out',classes)]:
 with (d/(file+'.csv')).open('w',newline='') as f:
  w=csv.writer(f);w.writerow(header.split());w.writerows(data)
