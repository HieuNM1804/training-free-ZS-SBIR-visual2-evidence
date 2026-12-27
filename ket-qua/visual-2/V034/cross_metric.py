from pathlib import Path as P
import hashlib,csv,numpy as np,json
r=P(__file__).resolve().parent
rows=[]
for i in (1,2):
 f=max((r/f'pilot1/split{i}').glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 z=np.load(f,allow_pickle=False);y=z['label'];C=len(set(y));n=np.bincount(y);w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000);a=z['metrics'].astype('d')*100;assert list(z['modes'][12:17])==['V016','Null','Angle','QueryOnly','PhotoOnly']
 for k,b in [(7,12),(13,12),(14,12),(16,12),(7,13),(13,16),(13,14),(13,17),(13,18),(15,12),(16,7),(16,15),(16,17),(16,18),(16,5),(16,4),(16,13),(16,14),(15,17),(15,18),(15,21),(7,21),(16,21),(21,12),(7,15),(7,16),(15,13),(15,14),(15,19),(-1,12)]:
  d=(a[:,k]-a[:,b]) if k>=0 else a[:,7]-a[:,15]-a[:,16]+a[:,12];d=np.column_stack([d,d[:,2]-d[:,0]]);g=np.stack([np.bincount(y,u) for u in d.T],1);bs=(w@g)/(w@n)[:,None];loo=(g.sum(0)-g)/(n.sum()-n)[:,None]
  for j,metric in enumerate(['APall','P100','AP200','P200','AP200_minus_APall']):
   rows.append([i,z['modes'][k] if k>=0 else 'Interaction',z['modes'][b] if k>=0 else 'zero',metric,d[:,j].mean(),*np.quantile(bs[:,j],[.025,.975]),(g[:,j]>0).sum(),loo[:,j].min(),loo[:,j].max()]);
  if k==13 or (k==7 and b==12): print(i,z['modes'][k],z['modes'][b], 'all/200/delta',np.round(np.stack([d.mean(0),*np.quantile(bs,[.025,.975],axis=0)])[:,[0,2,4]].T,3).tolist())
with (r/'cross_metric.csv').open('w',encoding='utf-8-sig',newline='') as out:
 wr=csv.writer(out);wr.writerow('split method ref metric delta lo hi wins min_leave max_leave'.split());wr.writerows(rows)
