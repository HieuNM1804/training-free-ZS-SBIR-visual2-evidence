from pathlib import Path as P
import numpy as np,csv,json,hashlib,tarfile,sys
d=P(__file__).resolve().parents[1]
read=lambda p:json.loads(p.read_bytes());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def table(p,h,rows):
 with p.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(h);w.writerows(rows)
sys.path.insert(0,str(d))
from read_git import open_run
fields=['effect','lo95','hi95','wins','loo_min','loo_max']
summary=[];errors=[];sides=[];cost=[];examples=[]
def load(p,i,baseline):
 assert read(p/'launch.json')['sha']==sha(p/'code.tgz') and sha(p/'results.zip')==(p/'receipt.sha256').read_text().split()[0]
 r=p/f'split{i}';f=max(r.glob('*.npz'));z=dict(np.load(f,allow_pickle=False));ck=read(r/'check.json');idx=read(r/'index.json');plan=read(r/'proof/plan.json');assert read(r/'proof/result.json')['passed']
 with tarfile.open(p/'code.tgz') as tar:
  assert tar.extractfile('plan.md').read()==(p.parent/'plan.md').read_bytes()
  for k,h in plan['lock'].items():assert hashlib.sha256(tar.extractfile('image/'+k).read()).hexdigest()==h
 assert sha(f)==read(f.with_suffix('.json'))['sha'] and (r/'worker.stderr').stat().st_size==0
 assert all(read(r/f'proof/{k}-exit.json')==dict(rejected=True,status=0) for k in range(6))
 assert all(m['passed'] and m['aligned']['exact'] for x in (r/'proof').glob('*-?.json') for m in read(x)['checks'].values())
 y=z['label'];a=z['metrics'].astype(float)*100;M=list(z['modes']);cl=ck['names'];C=len(cl);cnt=np.bincount(y)
 assert z['index'].tolist()==ck['selected'] and len(set(z['index']))==len(y)==read(r/'done.json')['n'] and len(cnt)==C and min(cnt)>0
 assert idx['ready']['photos']==ck['nphoto'] and idx['ready']['checkpoint']==plan['checkpoint']
 mat=np.stack([a[y==k].mean(0) for k in range(C)]); v=mat[:,:,0 if i==1 else 2]
 b=np.random.default_rng(42).multinomial(C,[1/C]*C,size=10000)*cnt;b=b/b.sum(1,keepdims=True)
 def stats(x):
  mu=np.average(x,weights=cnt);leave=(mu*len(y)-cnt*x)/(len(y)-cnt)
  return [mu,*np.quantile(b@x,[.025,.975]),int((x>0).sum()),leave.min(),leave.max()]
 table(r/'summary.csv',['mode',*idx['fields'],'lo','hi'],([fn,*a[:,j].mean(0),*stats(v[:,j])[1:3]] for j,fn in enumerate(M)))
 table(r/'paired.csv',['a','b','diff','lo','hi','wins','min_leave','max_leave'],([fn,ref,*stats(v[:,j]-v[:,k])] for j,fn in enumerate(M) for k,ref in enumerate(M)))
 table(r/'leave.csv',['omitted','a','b','diff'],([c,fn,ref,np.average(np.delete(v[:,j]-v[:,k],l),weights=np.delete(cnt,l))] for j,fn in enumerate(M) for k,ref in enumerate(M) for l,c in enumerate(cl) if fn in ('FP','NP','FAR')))
 table(r/'classes.csv',['class','n','mode',*idx['fields']],([cl[k],cnt[k],fn,*mat[k,j]] for k in range(C) for j,fn in enumerate(M)))

 old=baseline/r.name
 np.testing.assert_equal(ck['ids_sha'],read(old/'check.json')['ids_sha'])
 assert idx['rgb']==read(old/'index.json')['rgb']
 fn=max(old.glob('*.npz')); assert sha(fn)==read(fn.with_suffix('.json'))['sha']
 with np.load(fn,allow_pickle=False) as ref:
  for key in ['label','index']:np.testing.assert_array_equal(z[key],ref[key])
  assert M[:15]==ref['modes'].tolist()
  np.testing.assert_array_equal(z['metrics'][:,:15],ref['metrics']);paths=ref['path'].copy()
 assert len(y)==[14179,12694][i-1] and C==[25,21][i-1]
 assert np.all(z['changes'].sum(-1)==16) and np.isfinite(a).all()
 np.testing.assert_allclose(read(r/'done.json')['mean'],a.mean(0)/100,atol=2e-6,rtol=0)
 cost.append([i,idx['ready']['seconds'],idx['ready']['peak'],*np.quantile(1000*z['dt'],[.5,.95]),read(r/'done.json')['seconds']])
 for k,key in [(0,'ap_all'),(2,'ap200')]:
  x={m:mat[:,j,k] for j,m in enumerate(M)}
  for u,l in [('NP','AR'),('FP','NP'),('FAR','AR'),('FP','FAR'),('FP','CLIP')]:
   q=x[u+'_'+l]-x[l];p0=x[l+'_'+u]-x[l];both=x[u]-x[l]
   for n,e0 in [('both',both),('sketch',q),('photo',p0),('sketch-photo',q-p0),('interaction',both-q-p0)]:
    sides.append([i,key,u,l,n,*stats(e0)])
   summary.append([i,key,u+'-'+l,*stats(both)])
  summary.append([i,key,'interaction',*stats(x['FAR']-x['AR']-x['FP']+x['NP'])])
 for j,(u,l) in enumerate(z['edges']):
  h=z['changes'][:,j].sum(0);v=z['move'][:,j].sum(0)
  errors.append([i,M[u],M[l],*v,h[6],h[2],h[1]+h[3]+h[4]+h[5]+h[7],(z['margin'][:,u]-z['margin'][:,l]).mean(),100*(z['loss_src'][:,l]-z['loss_src'][:,u]).mean(),100*(z['loss_deep'][:,l]-z['loss_deep'][:,u]).mean()])
  delta=a[:,u,2*i-2]-a[:,l,2*i-2]
  for j0 in [np.argmax(delta),np.argmin(delta)]:examples.append([i,M[u],M[l],paths[j0],delta[j0],z['source_rank'][j0,u],z['source_rank'][j0,l]])
if __name__=='__main__':
 run=d/'V067/full2'
 with open_run('V046/full1') as old:
  assert sha(old/'results.zip')=='c4091055b29694967cde5254e54a0f906189811f70ad18593650111140590e59'
  for i in [1,2]:load(run,i,old)
 table(run/'contrasts.csv',['split','metric','contrast',*fields],summary)
 table(run/'sides.csv',['split','metric','new','old','side',*fields],sides)
 table(run/'changes.csv','split new old in out deep_in deep_out source_in source_out sampled_fix sampled_break sampled_tie margin_delta source_APall_gain deep_APall_gain'.split(),errors)
 table(run/'examples.csv','split new old query delta new_source_rank old_source_rank'.split(),examples)
 table(run/'cost.csv','split index_s peak_bytes median_ms p95_ms elapsed_s'.split(),cost)
 print('V046 per-query reproduction OK',len(summary))
