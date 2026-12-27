from pathlib import Path as P
import numpy as np, json, csv,hashlib,tarfile
r=P(__file__).resolve().parents[1];u=r/'V046/full1';old=r/'V022/full1';rows=[];cost=[];classes=[];hold=[]
read=lambda p:json.loads(p.read_bytes())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):
 f=max(p.glob('*.npz'));assert sha(f)==read(f.with_suffix('.json'))['sha'];return np.load(f,allow_pickle=False)
for q in [u,old]:assert sha(q/'code.tgz')==read(q/'launch.json')['sha'] and sha(q/'results.zip')==(q/'receipt.sha256').read_text().split()[0]
with tarfile.open(u/'code.tgz') as a,tarfile.open(old/'code.tgz') as b:
 for key in b.getnames():
  if key.endswith('.py') and key!='image/run.py':assert a.extractfile(key).read()==b.extractfile(key).read()
for i in [1,2]:
 p=u/f'split{i}';z=load(p);x=load(old/p.name);test=load(r.parent/'visual-2/V045/replay1'/p.name)
 for key in ['modes','score_sha','metrics','path','index','label']:np.testing.assert_array_equal(z[key],x[key],err_msg=key)
 y=z['label'];C=len(set(y));n=np.bincount(y);N=len(y);m=z['metrics'];L=z['levels'];t=z['ties'];ix=test['index'];w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)
 assert z['methods'].tolist()==[0,7,13,14] and z['cuts'].tolist()==[0,100,200,500,1000];assert (np.diff(L,axis=1)>=-1e-12).all();np.testing.assert_allclose(L[:,0],m[:,z['methods'],0],atol=1e-6)
 a=test['ranks0'].astype(int);hit=a>0;J=np.arange(1,a.shape[1]+1)
 for j,k in enumerate(z['cuts']):
  count=((a<=k)&hit).sum(1);p2=np.where(a<=k,J,a-(k-count[:,None]));sim=((J/p2)*hit).sum(1)/hit.sum(1);np.testing.assert_allclose(sim,L[ix,j,1],rtol=0,atol=1e-12)
  for col,name in enumerate(['CLIP','V016','QprojSR','QprojSham']):
   score=L[:,j,col]*100
   for kind,v in [('level',score),('gain',score-L[:,0,col]*100)]:
    b=np.bincount(y,v);jack=(b.sum()-b)/(N-n);ci=np.quantile((w@b)/(w@n),[.025,.975]);row=[i,name,k,kind,N,v.mean(),*ci,(b>0).sum(),jack.min(),jack.max()];rows.append(row)
    if name=='V016' and (kind=='level' or k==200):print(*row[:4],*np.round(row[5:],4))
    for h,nm in enumerate(read(p/'check.json')['names']):classes.append([i,name,k,kind,nm,n[h],b[h]/n[h],jack[h]])
   if k==200:hold.append([i,name,N,*t[:,col].sum(0),len(ix)])
 ready=read(p/'index.json')['ready'];cost.append([i,ready['seconds'],ready['peak'],*np.quantile(z['dt']*1000,[.5,.95]),read(p/'done.json')['seconds']]);assert (u/f'log{i}').read_text().strip().endswith('complete')
 print('matches',i,N,len(ix));z.close();x.close();test.close()
for dest,header,data in [(u.parent/'prefix.csv','split mode k metric n value lo hi positive_classes min_leave max_leave',rows),(u.parent/'classes.csv','split mode k metric class n mean leave',classes),(u.parent/'ties.csv','split mode n order_changes set_changes pilot_n',hold),(u/'cost.csv','split index_s peak_index_bytes p50_ms p95_ms worker_eval_s',cost)]:
 with dest.open('w',encoding='utf-8-sig',newline='') as f:
  writer=csv.writer(f);writer.writerow(header.split());writer.writerows(data)
