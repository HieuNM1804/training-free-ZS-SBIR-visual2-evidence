from pathlib import Path as P
import csv,io,hashlib,json,zipfile,subprocess,numpy as np
d=P(__file__).resolve().parent;repo=d.parents[2]/'.review/evidence-fp';rows=[]
if not repo.is_dir():repo=d.parents[2]
def arc(run,sha):
 b=subprocess.check_output(['git','-C',str(repo),'show','aa00c0ad358e203c418c7757e59dc8f365409fa4:ket-qua/visual-2/'+run+'/results.zip'])
 assert hashlib.sha256(b).hexdigest()==sha
 return zipfile.ZipFile(io.BytesIO(b))
a=arc('V022/full1','b0c45913a981b669555a613b3fc0a570a9325e4101c362d7dea7988f78db845d')
b=arc('V125/pilot1','775944d03958e474ee8a53b9287f7774e58633d0284a26f00e74a3c11f0e9086')
for i,n,N in [(1,300,14179),(2,252,12694)]:
 def load(z,m):
  p=f'split{i}/{m:05}';raw=z.read(p+'.npz');assert hashlib.sha256(raw).hexdigest()==json.loads(z.read(p+'.json'))['sha']
  with np.load(io.BytesIO(raw),allow_pickle=False) as f:return {k:f[k] for k in ['label','path','src','index','metrics','modes']}
 x,t=load(a,N),load(b,n);ix=t['index'];y=t['label'];src=t['src'];K=len(set(y));assert len(set(src))==n
 for key in ['path','index','label','src']:np.testing.assert_array_equal(x[key][ix],t[key])
 assert len(set(zip(x['label'],x['src'])))==len(set(x['src']))
 j=list(x['modes']).index('QprojSR');np.testing.assert_array_equal(x['metrics'][ix,j],t['metrics'][:,17]);print(i,'aligned',len(ix),x['modes'])
 W=np.random.default_rng(42).multinomial(K,[1/K]*K,10000);count=np.bincount(x['src'])[src]-1;keep=count>0
 hard=t['metrics'][:,:,2*i-2].max(1)<0.5;print('hard/eligible',hard.sum(),sum(keep&hard));print('sizes',np.unique(count,return_counts=True))
 assert keep.all()
 def means(z):
  vals=np.bincount(x['src'],weights=z)[src];total=np.bincount(x['label'],weights=z)[y];nclass=np.bincount(x['label'])[y]
  same=(vals-z[ix])/count;other=(total-vals)/(nclass-count-1)
  for j0,j1 in enumerate(ix):
   peers=(x['src']==src[j0]);diff=(x['label']==y[j0])&~peers;peers[j1]=False
   np.testing.assert_allclose([same[j0],other[j0]],[z[peers].mean(),z[diff].mean()],atol=1e-8)
  return same,other
 def stat(name,z,mask):
  C=np.bincount(y,weights=mask,minlength=K);T=np.bincount(y,weights=z*mask,minlength=K);den=W@C;ok=den>0;loo=(T.sum()-T)/(mask.sum()-C)
  row=[i,name,mask.sum(),(C>0).sum(),ok.sum(),z[mask].mean(),*np.quantile((W@T)[ok]/den[ok],[.025,.975]),loo.min(),loo.max()];rows.append(row)
  if name.startswith('hard_QprojSR'):print(i,name,np.round(row[2:],4))
 for mode in ['QprojSR','FP','CLIP']:
  z=x['metrics'][:,list(x['modes']).index(mode),2*i-2].astype('d')*100
  for tag,y0 in [('ap',z),('below50',100.*(z<50))]:
   sib,other=means(y0)
   for key,mask in [('hard',hard),('rest',~hard),('all',keep)]:
    for what,t0 in [('same',sib),('diff',other),('gap',sib-other),('own',y0[ix])]:stat('_'.join([key,mode,tag,what]),t0,mask)
with (d/'sibling.csv').open('w',newline='') as out:
 w=csv.writer(out);w.writerow('split statistic n classes valid mean lo95 hi95 min_leave max_leave'.split());w.writerows(rows)
