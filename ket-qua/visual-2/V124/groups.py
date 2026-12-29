from pathlib import Path as P
import json,numpy as np,hashlib,csv
dest=P(__file__).resolve().parent;v=dest.parent/'V067';root=v.parents[1]/'anh-anh';rows=[]
read=lambda f:json.loads(f.read_bytes());sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
def prior(j,k):
 d=root/f'P{j}';h=read(d/'manifest.json');f=d/(('terms' if j==567 else '')+str(k)+'.npz');assert sha(f)==h.get('sha256',h)[f.name];return np.load(f,allow_pickle=False)
for k,n in enumerate([14179,12694]):
 p=v/f'full2/split{k+1}';f=p/f'{n}.npz';assert sha(f)==read(f.with_suffix('.json'))['sha'];a=np.load(f,allow_pickle=False);b=prior(376,k)
 ch=read(p/'check.json');idx=read(p/'index.json');photo=read(root/f'P308/{k}encoded.json');sk=read(root/f'P376/encoded{k}.json');assert sk['model']==photo['model']==idx['ready']['checkpoint'];assert ch['ids_sha']==[str(b['psha']),sk['qsha']]==[photo['psha'],photo['qsha']];assert photo['gallery']==idx['rgb']==str(b['gallery']);assert sk['indices']==a['index'].tolist()==list(range(n));assert np.array_equal(a['label'],b['y'])
 y=a['label'];c=np.bincount(y);K=len(c);W=np.random.default_rng(42).multinomial(K,[1/K]*K,10000)
 x=dict(zip(a['modes'],a['metrics'][:,:,2*k].astype(float).T*100));s=b['scores'][:,k].astype(float)*100
 t=s[:,0]-s[:,2];u=x['FAR']-x['AR_FAR'];v1=x['FP']-x['NP_FP'];J=x['QprojSR']
 def agg(name,z,mask):
  h=np.bincount(y,weights=mask,minlength=K);m=np.bincount(y,weights=z*mask,minlength=K);D=W@h;assert D.min()>0 and h.sum()>h.max()
  loo=(m.sum()-m)/(h.sum()-h);return [k+1,name,mask.sum(),z[mask].mean(),*np.quantile(W@m/D,[.025,.975]),loo.min(),loo.max()]
 for name,mask in [('both',(u>0)&(v1>0)),('cls_only',(u>0)&(v1<=0)),('patch_only',(v1>0)&(u<=0)),('neither',(u<=0)&(v1<=0)),('all',y>=0),('drop10',t<=-10),('gain10',t>=10)]:
  if mask.sum()<25:continue
  for stat,z in [('semantic',t),('visual',u),('patch',v1),('SR',J),('gross_loss',np.minimum(t,0)),('loss_mass_per_sketch',np.minimum(t,0))]:
   if stat=='loss_mass_per_sketch':
    row=agg(name+'_'+stat,z*mask,y>=0);row[2]=mask.sum()
   else:row=agg(name+'_'+stat,z,mask)
   rows.append(row)
   if stat in ('semantic','loss_mass_per_sketch','SR'):print(k+1,row[1],row[2],np.round(row[3:6],2))
with (dest/'groups.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split effect n mean lo95 hi95 min_leave max_leave'.split());w.writerows(rows)
