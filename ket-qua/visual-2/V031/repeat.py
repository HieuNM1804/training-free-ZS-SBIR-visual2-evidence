from pathlib import Path as P
import csv,numpy as np,json,hashlib
r=P(__file__).resolve().parent;rows=[];classes=[]
for i in [1,2]:
 samples=[];used=set();names=None
 for tag,mode in [('V030','MeanOnly'),('V031','BothPaths')]:
  d=r.parent/tag/f'pilot1/split{i}';f=max(d.glob('*.npz'));z=dict(np.load(f,allow_pickle=False));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  assert used.isdisjoint(z['path']);used.update(z['path']);n=json.loads((d/'check.json').read_bytes())['names'];assert names is None or n==names;names=n
  assert z['modes'][16]==mode and z['modes'][12]=='V016';y=z['label'];m=z['metrics'].astype('d')*100
  assert np.all(np.bincount(y)==12);a=m[:,16]-m[:,12];tail=(z['late'][:,12]-z['late'][:,16])*100
  other=z['hits'][:,[16,12]].astype(float)-(z['source'][:,[16,12],0]<=200)
  g=np.column_stack([a[:,0],a[:,2],a[:,0]-tail,tail,other[:,0]-other[:,1]])
  samples.append(np.array([g[y==j].mean(0) for j in range(len(names))]))
 C=len(names);w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)/C
 for k,t in enumerate(['APall','AP200','front1000','tail','other200']):
  a,b=[g[:,k] for g in samples];h=(a+b)/2;ci=np.quantile(w@h,[.025,.975]);loo=(h.sum()-h)/(C-1)
  rows.append([i,t,a.mean(),b.mean(),h.mean(),*ci,sum((a>0)&(b>0)),sum((a<0)&(b<0)),C,loo.min(),loo.max()]);print(i,t,*np.round(rows[-1][2:],3))
  classes.extend([[i,t,j,aa,bb] for j,aa,bb in zip(names,a,b)])
for f,cols,x in [('repeat','split metric v030 v031 pooled lo hi positive_both negative_both classes min_leave max_leave',rows),('repeat_classes','split metric name v030 v031',classes)]:
 with (r/(f+'.csv')).open('w',encoding='utf-8-sig',newline='') as out:
  q=csv.writer(out);q.writerow(cols.split());q.writerows(x)
