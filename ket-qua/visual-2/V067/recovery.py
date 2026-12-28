from pathlib import Path
import numpy as np, hashlib, json, csv
p=Path(__file__).resolve().parent
rows=[]
for i,N in [(1,14179),(2,12694)]:
 f=p/f'full2/split{i}/{N}.npz'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  a=z['metrics'][:,:,2*i-2].astype(float)*100;y=z['label'];m=z['modes'].tolist();assert np.array_equal(z['index'],np.arange(N))
 n=np.bincount(y);C=len(n);assert len(a)==N and C==[25,21][i-1] and np.all((a>=0)&(a<=100.00001))
 W=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)
 for ref in ['QprojSR','QprojSham']:
  x=a[:,m.index(ref)]
  for name in ['CLIP','AR','FAR','NP','FP','all28']:
   b=a.max(1) if name=='all28' else a[:,m.index(name)]
   mask=b>x;gain=np.maximum(0,b-x);lift=(100-x)*mask
   assert np.all(gain<=lift+1e-5)
   t=[i,ref,name,N,int(mask.sum()),x.mean()]
   for h in (gain,lift):
    agg=np.bincount(y,weights=h);left=(agg.sum()-agg)/(N-n)
    t.extend([h.mean(),*np.quantile((W@agg)/(W@n),[.025,.975]),(agg>0).sum(),left.min(),left.max(),x.mean()+h.mean()])
   rows.append(t)
   if name in ('CLIP','AR','all28'):print(i,ref,name,mask.sum(),np.round(t[5:],4))
with (p/'recovery.csv').open('w',newline='') as out:
 w=csv.writer(out);w.writerow('split reference alternate n wins baseline'.split()+[a+'_'+v for a in ['switch','perfect'] for v in ['gain','lo','hi','classes','loo_min','loo_max','score']]);w.writerows(rows)
