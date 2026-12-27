from pathlib import Path as P
import csv,json,hashlib,numpy as np
r=P(__file__).resolve().parent;rows=[]
for i in (1,2):
 def load(d):
  f=max((d/f'full1/split{i}').glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];return np.load(f,allow_pickle=False)
 z=load(r);x=load(r.parent/'V022');np.testing.assert_array_equal(z['score_sha'],x['score_sha']);y=z['label'];C=len(set(y));w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000);s=x['src'];h=z['metrics'][:,:,2*i-2].max(1)<.5;mask=2*(np.bincount(s,h)[s]-h)>np.bincount(s)[s]-1
 for k,mode in [(1,'V016'),(2,'QprojSR')]:
  scores=z['levels'][:,:,k]*100;assert z['methods'][k]==[7,13][k-1]
  for key,m in [('all',y>=0),('majority',mask),('rest',~mask)]:
   n=np.bincount(y[m],minlength=C);den=w@n;assert den.min()>0
   for name,u in [('actual',scores[:,0]),('gain200',scores[:,2]-scores[:,0]),('gain201_1000',scores[:,4]-scores[:,2]),('left_at1000',100-scores[:,4])]:
    v=np.bincount(y[m],u[m],minlength=C);ci=np.quantile((w@v)/den,[.025,.975]);rows.append([i,mode,key,m.sum(),name,u[m].mean(),*ci,u[m].sum()/len(m)])
    if mode=='QprojSR':print(i,key,m.sum(),name,np.round(rows[-1][5:],3))
with (r/'cohorts.csv').open('w',encoding='utf-8-sig',newline='') as f:
 o=csv.writer(f);o.writerow('split mode group n metric value lo hi contribution'.split());o.writerows(rows)
