from pathlib import Path as P
import numpy as np,json,csv,hashlib
r=P(__file__).resolve().parent
out=[]
for i in (1,2):
 d=r/f'pilot1/split{i}';f=max(d.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];z=np.load(f);names=list(z['modes']);assert [names[j] for j in (1,2,3,7)]==['FP','Qproj','P01','B'];assert (z['sample'][:,0]!=z['src'][:,None]).all()
 for k in ['metrics','margins','hits','source']:
  assert z[k][:,[2,3]].tobytes()==z[k][:,[8,9]].tobytes()
 a=z['metrics'][:,:,2*i-2].astype(float)*100;y=z['label'];cnt=np.bincount(y);c=len(cnt);b=np.random.default_rng(42).multinomial(c,[1/c]*c,10000)
 def emit(key,x):
  v=np.bincount(y,x);lo,hi=np.quantile((b@v)/(b@cnt),[.025,.975]);loo=(v.sum()-v)/(len(y)-cnt);row=[i,key,x.sum(),x.mean(),lo,hi,int((v>0).sum()),loo.min(),loo.max()];print(*row);out.append(row)
 emit('interaction_AP',a[:,7]-a[:,2]-a[:,3]+a[:,1]);m=z['margins'].astype(float);print('sample',m.shape,'ties',(m[:,[1,2,3,7]]==0).sum())
 for sign,label in [(1,'repair'),(-1,'damage')]:
  fp,q,p,both=[m[:,j]*sign for j in (1,2,3,7)];base=fp<0
  for key,h in [('both', (q>0)&(p>0)),('Q_only',(q>0)&(p<0)),('P_only',(q<0)&(p>0)),('neither',(q<0)&(p<0))]:
   sel=base&h;print(i,label,key,sel.sum(),(sel&(both>0)).sum());out.append([i,label+'_'+key,int(sel.sum()),int((sel&(both>0)).sum())])
with (r/'overlap.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('split stat sum_or_eligible mean_or_changed lo hi wins loo_min loo_max'.split());w.writerows(out)
