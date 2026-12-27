from pathlib import Path as P
import csv,hashlib,json,numpy as np
r=P(__file__).resolve().parent;out=[];details=[]
for i in (1,2):
 d=r/f'full1/split{i}';f=max(d.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];z=np.load(f);y=z['label'];m=z['metrics'][:,:,2*i-2].astype(float)*100;src=z['src'];a=m.max(1)<50;n=np.bincount(src);c=np.bincount(y);h=np.bincount(src,a);C=len(c);names=json.loads((d/'check.json').read_bytes())['names'];assert len(set(zip(src,y)))==len(set(src)) and (n[src]==1).sum()==(i==1) and (c[y]>n[src]).all();eligible=n[src]>1;print(i,'hard',sum(a),'mixed',sum((h>0)&(h<n)),'always hard with repeats',sum((n>1)&(h==n)),'sketches always',sum(eligible&(h[src]==n[src])))
 b=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)
 for key,v in [('both_low',a.astype(float)*100),('ap',m[:,7]),('positive',z['source'][:,7,3]),('negative',z['source'][:,7,4]),('source',z['source'][:,7,2])]:
  ss=np.bincount(src,v)[src];cc=np.bincount(y,v)[y];same=np.divide(ss-v,n[src]-1,out=np.full(len(y),np.nan),where=eligible);other=(cc-ss)/(c[y]-n[src]);diff=same-other
  for group,g in [('hard',a),('easy',~a),('native_low',m[:,0]<50)]:
   g=g&eligible
   assert np.isfinite(diff[g]).all()
   num=np.bincount(y[g],diff[g],minlength=C);den=np.bincount(y[g],minlength=C);ci=np.quantile((b@num)/(b@den),[.025,.975]);row=[i,key,group,g.sum(),same[g].mean(),other[g].mean(),diff[g].mean(),*ci,int((num>0).sum())];out.append(row)
   if group=='hard':print(*row)
 for j,cl in enumerate(names):
  g=y==j;details.append([i,cl,g.sum(),a[g].sum(),len(set(src[g])),len(set(src[g & eligible & (h[src]==n[src])])),int((g & ~eligible).sum())])
for file,header,rows in [('source_repeat','split metric group N same other delta lo hi wins',out),('source_class','split class N hard sources always_hard singleton',details)]:
 with (r/(file+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(header.split());w.writerows(rows)
