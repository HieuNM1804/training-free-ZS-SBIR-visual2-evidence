from pathlib import Path as P
import json,numpy as np,hashlib,csv
dest=P(__file__).resolve().parent;v=dest.parent/'V067';root=v.parents[1]/'anh-anh';rows=[];gain_detail=[]
read=lambda f:json.loads(f.read_bytes());sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
def prior(j,k):
 d=root/f'P{j}';h=read(d/'manifest.json');f=d/(('terms' if j==567 else '')+str(k)+'.npz');assert sha(f)==h.get('sha256',h)[f.name];return np.load(f,allow_pickle=False)
for k,n in enumerate([14179,12694]):
 p=v/f'full2/split{k+1}';f=p/f'{n}.npz';assert sha(f)==read(f.with_suffix('.json'))['sha'];a=np.load(f,allow_pickle=False);b=prior(376,k);c=prior(567,k)
 ch=read(p/'check.json');idx=read(p/'index.json');photo=read(root/f'P308/{k}encoded.json');sk=read(root/f'P376/encoded{k}.json');assert sk['model']==photo['model']==idx['ready']['checkpoint'];assert ch['ids_sha']==[str(b['psha']),sk['qsha']]==[photo['psha'],photo['qsha']];assert photo['gallery']==idx['rgb']==str(b['gallery']);assert sk['indices']==a['index'].tolist()==list(range(n));assert np.array_equal(a['label'],b['y'])
 def stats(sample,cut,y,vals):
  C=np.bincount(y);K=len(C);assert K==[25,21][k];W=np.random.default_rng(42).multinomial(K,[1/K]*K,10000)
  for name,x in vals.items():
   T=np.bincount(y,weights=x);L=(T.sum()-T)/(len(y)-C);r=[k+1,sample,cut,name,len(y),x.mean(),*np.quantile(W@T/(W@C),[.025,.975]),sum(T>0),K,L.min(),L.max()];rows.append(r);print(k+1,sample,cut,name,np.round(r[5:],4))
 assert ch['ids_sha']==[str(c['psha']),str(c['qsha'])] and np.array_equal(c['y'],a['label']) and max(c['check'])<2e-5
 x=dict(zip(a['modes'],a['metrics'][:,:,2*k].astype(float).T*100));s=b['scores'][:,k].astype(float)*100
 base,_,_,_,photo_cap,query_cap=c['x'].astype(float).T*100
 assert np.abs(base-s[:,0]).mean()<0.001
 y=a['label'];K=len(np.unique(y));C=np.bincount(y);W=np.random.default_rng(42).multinomial(K,[1/K]*K,10000)
 def metric(nat,fixed):
  loss=np.bincount(y,weights=100-nat);gain=np.bincount(y,weights=fixed-nat)
  wins=np.bincount(y,weights=100.*(fixed>nat));ties=np.bincount(y,weights=100.*(fixed==nat))
  return [(gain,loss,100),(wins,C,1),(ties,C,1)]
 def estimates(t):
  g,c,m=t;assert (c>0).all();return np.r_[g.sum()/c.sum(),(W@g)/(W@c),(g.sum()-g)/(c.sum()-c)]*m
 for tag,u,t in [('visual',x['AR_FAR'],x['FAR']),('semantic',s[:,2],s[:,0])]:
  z=t-u;gain_detail.append([k+1,tag,len(z),sum(z>0),sum(z<0),sum(z==0),np.maximum(z,0).mean(),np.minimum(z,0).mean(),z.mean()])
 for j,t in enumerate(zip(metric(x['AR_FAR'],x['FAR']),metric(s[:,2],s[:,0]))):
  vis,sem=map(estimates,t)
  for name,h in zip(('visual','semantic','difference'),(vis,sem,vis-sem)):
   row=[k+1,['error_removed_pct','win_pct','tie_pct'][j],name,h[0],*np.quantile(h[1:10001],[.025,.975]),min(h[10001:]),max(h[10001:])];rows.append(row);print(*row[:3],np.round(row[3:],3))
with (dest/'headroom.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split statistic comparison estimate ci_lo ci_hi min_leave max_leave'.split());w.writerows(rows)
with (dest/'gain_detail.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split space n wins losses ties gross_gain gross_loss net'.split());w.writerows(gain_detail)
