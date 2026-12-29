from pathlib import Path as P
import hashlib,csv,json,numpy as np
d=P(__file__).resolve().parent;rows=[];cl=[]
for i,n in [(1,300),(2,252)]:
 p=d/f'pilot1/split{i}/{n:05}.npz';assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
 with np.load(p,allow_pickle=False) as a:
  y=a['label'];m=list(a['modes']);c=np.bincount(y);K=len(c);assert len(m)==66 and (c==12).all()
  W=np.random.default_rng(42).multinomial(K,[1/K]*K,10000);den=W@c
  x=a['metrics'][:,:,2*i-2].astype(float)*100;best=x.max(1);ref=x[:,m.index('B')]
  for key,z in [('oracle',best),('gap',best-ref),('loss',100-best),('loss_below_50',(100-best)*(best<50)),('loss_50_80',(100-best)*((best>=50)&(best<80))),('loss_above_80',(100-best)*(best>=80))]:
   t=np.bincount(y,weights=z);l=(t.sum()-t)/(n-c);row=[i,key,n,(z>0).sum(),z.mean(),*np.quantile(W@t/den,[.025,.975]),l.min(),l.max()];print(i,key,np.round(row[2:],4));rows.append(row);cl.extend([i,key,j,t[j]/c[j],l[j]] for j in range(K))
  print('counts',[(best<b).sum() for b in [25,50,80]],'best fixed',x.mean(0).max(),m[x.mean(0).argmax()])
for file,header,data in [('ceiling','split measure n positive mean lo95 hi95 min_leave max_leave',rows),('ceiling_classes','split measure class_id mean leave_out',cl)]:
 with (d/(file+'.csv')).open('w',newline='') as f:
  w=csv.writer(f);w.writerow(header.split());w.writerows(data)
