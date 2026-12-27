from pathlib import Path as P
import hashlib,json,csv,time,numpy as np
start=time.perf_counter();d=P(__file__).resolve().parent
out=[];classes=[];errors=[];records=[]
def load(name):
 p=d.parent/name/f'split{i}';f=max(p.glob('*.npz'));check=json.loads((p/'check.json').read_bytes());h=hashlib.sha256(f.read_bytes()).hexdigest()
 assert h==json.loads(f.with_suffix('.json').read_bytes())['sha'];print(name,h)
 assert json.loads((p/'proof/result.json').read_bytes())['passed']
 return check,np.load(f,allow_pickle=False)
def write(name,labels,data):
 with (d/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(labels.split());w.writerows(data)
def summary(kind,table,keep):
 lab=y[keep];counts=np.bincount(lab,minlength=C);assert counts.sum()>1 and np.max(counts)<counts.sum()
 total=np.stack([np.bincount(lab,x,minlength=C) for x in table],1)
 mean=total.sum(0)/counts.sum();boot=(weights@total)/(weights@counts)[:,None]
 leave=(total.sum(0)-total)/(counts.sum()-counts[:,None])
 for k in range(C):classes.append([i,mode,kind,k,counts[k],*total[k]])
 for j,field in enumerate(['P','N','N_halfP'][:len(mean)]):
  out.append([i,mode,kind,field,len(lab),mean[j],*np.quantile(boot[:,j],[.025,.975]),(total[:,j]>0).sum(),leave[:,j].min(),leave[:,j].max()])
for i in (1,2):
 a,t=load('V048/replay1');b,z=load('V055/pilot1');N=a['nphoto'];C=len(a['names'])
 assert a['ids_sha']==b['ids_sha'] and a['names']==b['names']
 assert t['modes'][12]=='V016' and z['modes'][7]=='B' and z['modes'][12]=='V016'
 ids,rank=t['deepids'].astype(int).transpose(1,0,2);c=t['label'];src=t['src'];assert (np.bincount(c)==12).all()
 top=(rank<=200);np.testing.assert_array_equal(top.sum(1),t['hits'][:,12]);lab=np.full(N,-1);hits=lab.copy()
 for k in range(C):
  rows=c==k;idx=ids[rows][0];assert (ids[rows]==idx).all();ok=idx!=65535;ix=idx[ok]
  assert (lab[ix]<0).all();lab[ix]=k;hits[ix]=top[rows][:,ok].sum(0)
 assert (lab>=0).all();use=~np.isin(z['src'],src);y=z['label'][use];u,v=z['sample'][use].transpose(1,0,2);m=z['margins'][use].astype(float)
 assert (lab[u]==y[:,None]).all() and (lab[v]!=y[:,None]).all() and np.isfinite(m).all()
 assert not np.intersect1d(z['src'][use],src).size;t.close();z.close()
 weights=np.random.default_rng(42).multinomial(C,[1/C]*C,10000);rng=np.random.default_rng(42)
 g=np.select([hits>=6,hits==0],[1,-1],0);g[src]=0
 print('split',i,'held',len(y),'H,L',sum(g==1),sum(g==-1))
 for col,mode in [(7,'B'),(13,'Null'),(14,'Angle'),(16,'AllWrites')]:
  x=m[:,col]-m[:,12]
  for kind,idx in [('positive',u),('negative',v)]:
   hi=(g[idx]==1)&(g[u]!=0)&(g[v]!=0);lo=(g[idx]==-1)&(g[u]!=0)&(g[v]!=0);keep=hi.any(1)&lo.any(1)
   def avg(mask):return ((x*mask).sum(1)/mask.sum(1).clip(1))[keep]
   H,L=avg(hi),avg(lo);summary(kind,[H,L,H-L],keep)
write('difficulty','split mode group stat n delta lo hi wins loo_min loo_max',[[*x[:3],{'P':'high','N':'low','N_halfP':'high_minus_low'}[x[3]],*x[4:]] for x in out])
write('difficulty_classes','split mode group label n sum_high sum_low sum_diff',classes)
