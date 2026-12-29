from pathlib import Path as P
import csv,io,hashlib,json,zipfile,subprocess,numpy as np
d=P(__file__).resolve().parent;repo=d.parents[2]/'.review/evidence-fp';rows=[]
if not repo.is_dir():repo=d.parents[2]
def arc(run,sha):
 b=subprocess.check_output(['git','-C',str(repo),'show','aa00c0ad358e203c418c7757e59dc8f365409fa4:ket-qua/visual-2/'+run+'/results.zip'])
 assert hashlib.sha256(b).hexdigest()==sha
 return zipfile.ZipFile(io.BytesIO(b))
a=arc('V022/full1','b0c45913a981b669555a613b3fc0a570a9325e4101c362d7dea7988f78db845d')
b=arc('V114/full1','916cfcc9b352216abf214fc843e7123b9b6ec01d3e6de6c0246e06b91e99cf0a')
for i,N in [(1,14179),(2,12694)]:
 def load(z):
  p=f'split{i}/{N:05}';raw=z.read(p+'.npz');assert hashlib.sha256(raw).hexdigest()==json.loads(z.read(p+'.json'))['sha']
  with np.load(io.BytesIO(raw),allow_pickle=False) as f:return {k:f[k] for k in ('src','label','index','metrics','modes') if k in f}
 x,t=load(a),load(b);y=t['label'];src=x['src'];K=len(set(y));ix=t['index']
 np.testing.assert_array_equal(ix,np.arange(N));np.testing.assert_array_equal(y,x['label']);np.testing.assert_array_equal(x['index'],ix)
 assert len(set(zip(y,src)))==len(set(src))
 for m in ['FP','CLIP','QprojSR','QprojSham']:
  np.testing.assert_array_equal(x['metrics'][:,list(x['modes']).index(m)],t['metrics'][:,list(t['modes']).index(m)])
 ids=[17,1,2,5,18,21,22,23,24,7];ap=t['metrics'][:,ids,2*i-2].astype(float)*100
 hard=ap.max(1)<50;wh=np.bincount(y);n=np.bincount(src)[src];ok=n>1
 W=np.random.default_rng(42).multinomial(K,[1/K]*K,10000)
 print(i,N,len(set(src)),sum(hard),sum(ok&hard))
 def stat(tag,z,mask):
  C=np.bincount(y,weights=mask);T=np.bincount(y,weights=z*mask);den=W@C;assert den.min()>0
  loo=(T.sum()-T)/(C.sum()-C);a=[i,tag,int(C.sum()),(C>0).sum(),T.sum()/C.sum(),*np.quantile((W@T)/den,[.025,.975]),(T>0).sum(),loo.min(),loo.max()];rows.append(a);print(tag,np.round(a[4:],3))
 assert np.all(src>=0)
 for name,z in [('max',ap.max(1)),('QprojSR',ap[:,0]),('below50',hard*100.)]:
  totals=np.bincount(src,weights=z)[src];sums=np.bincount(y,weights=z)[y]
  same=(totals-z)/np.maximum(n-1,1);other=(sums-totals)/(wh[y]-n)
  for j in np.random.default_rng(42).choice(np.flatnonzero(ok),100,replace=False):
   peers=src==src[j];diff=(y==y[j])&~peers;peers[j]=False
   np.testing.assert_allclose([same[j],other[j]],[z[peers].mean(),z[diff].mean()],atol=1e-8)
  for group,mask in [('hard',hard&ok),('rest',~hard&ok),('all',ok)]:
   for key,val in [('same',same),('diff',other),('gap',same-other),('own',z)]:stat(name+'_'+group+'_'+key,val,mask)
with (d/'sibling_full.csv').open('w',newline='') as out:
 w=csv.writer(out);w.writerow('split statistic n classes mean lo95 hi95 positive_classes min_leave max_leave'.split());w.writerows(rows)
