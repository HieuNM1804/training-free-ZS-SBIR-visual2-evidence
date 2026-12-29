from pathlib import Path as P
import json,numpy as np,hashlib,csv
dest=P(__file__).resolve().parent;v=dest.parent/'V067';root=v.parents[1]/'anh-anh';rows=[]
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
 vals={}
 for tag,names in [('cls','AR AR_FAR FAR_AR FAR'),('patch','NP NP_FP FP_NP FP')]:
  nn,nf,fn,ff=[x[m] for m in names.split()]
  vals.update({tag+'_'+key:z for key,z in dict(NN=nn,NF=nf,FN=fn,FF=ff,Q_N=fn-nn,Q_F=ff-nf,P_N=nf-nn,P_F=ff-fn,interaction=ff-nf-fn+nn).items()})
 t=s[:,0]-s[:,2];diff=vals['cls_Q_F']-t;asym=query_cap-photo_cap
 vals.update(semantic_NF=s[:,2],semantic_FF=s[:,0],semantic_Q_F=t,matched=diff,asymmetry=asym,rounding=base-s[:,0])
 # Exploratory within-class association, each class has equal influence.
 for label,y in [('within_class',a['label'])]:
  corr=[]
  for i in np.unique(y):
   ii=y==i;v1=diff[ii];v2=asym[ii];corr.append(np.corrcoef(v1,v2)[0,1])
  stats(label,['all','200'][k],np.arange(len(corr)),dict(r=np.array(corr)))
 stats('full',['all','200'][k],a['label'],vals)
with (dest/'matching.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split sample cut contrast n mean lo95 hi95 positive classes min_leave max_leave'.split());w.writerows(rows)
