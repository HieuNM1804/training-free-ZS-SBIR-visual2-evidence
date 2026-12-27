from pathlib import Path as P
import numpy as np,csv,json,hashlib,tarfile,sys
root=P(__file__).resolve().parents[3];d=root/'ket-qua/visual-2'
read=lambda p:json.loads(p.read_bytes());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def table(p,h,rows):
 with p.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(h);w.writerows(rows)
def load(p,i):
 assert read(p/'launch.json')['sha']==sha(p/'code.tgz') and sha(p/'results.zip')==(p/'receipt.sha256').read_text().split()[0]
 r=p/f'split{i}';f=max(r.glob('*.npz'));z=dict(np.load(f,allow_pickle=False));ck=read(r/'check.json');idx=read(r/'index.json');plan=read(r/'proof/plan.json');assert read(r/'proof/result.json')['passed']
 with tarfile.open(p/'code.tgz') as tar:
  assert tar.extractfile('plan.md').read()==(p.parent/'plan.md').read_bytes()
  for k,h in plan['lock'].items():assert hashlib.sha256(tar.extractfile('image/'+k).read()).hexdigest()==h
 assert sha(f)==read(f.with_suffix('.json'))['sha'] and (r/'worker.stderr').stat().st_size==0
 assert all(read(r/f'proof/{k}-exit.json')==dict(rejected=True,status=0) for k in range(6))
 assert all(m['passed'] and m['aligned']['exact'] for x in (r/'proof').glob('*-?.json') for m in read(x)['checks'].values())
 y=z['label'];a=z['metrics'].astype(float)*100;M=list(z['modes']);cl=ck['names'];C=len(cl);cnt=np.bincount(y)
 assert z['index'].tolist()==ck['selected'] and len(set(z['path']))==len(y)==read(r/'done.json')['n'] and len(cnt)==C and min(cnt)>0
 assert idx['ready']['photos']==ck['nphoto'] and idx['ready']['checkpoint']==plan['checkpoint']
 mat=np.stack([a[y==k].mean(0) for k in range(C)]); v=mat[:,:,0 if i==1 else 2]
 b=np.random.default_rng(42).multinomial(C,[1/C]*C,size=10000)*cnt;b=b/b.sum(1,keepdims=True)
 def stats(x):
  mu=np.average(x,weights=cnt);leave=(mu*len(y)-cnt*x)/(len(y)-cnt)
  return [mu,*np.quantile(b@x,[.025,.975]),int((x>0).sum()),leave.min(),leave.max()]
 table(r/'summary.csv',['mode',*idx['fields'],'lo','hi'],([fn,*a[:,j].mean(0),*stats(v[:,j])[1:3]] for j,fn in enumerate(M)))
 table(r/'paired.csv',['a','b','diff','lo','hi','wins','min_leave','max_leave'],([fn,ref,*stats(v[:,j]-v[:,k])] for j,fn in enumerate(M) for k,ref in enumerate(M)))
 table(r/'leave.csv',['omitted','a','b','diff'],([c,fn,ref,np.average(np.delete(v[:,j]-v[:,k],l),weights=np.delete(cnt,l))] for j,fn in enumerate(M) for k,ref in enumerate(M) for l,c in enumerate(cl) if fn in ('SR','B')))
 table(r/'classes.csv',['class','n','mode',*idx['fields']],([cl[k],cnt[k],fn,*mat[k,j]] for k in range(C) for j,fn in enumerate(M)))
 if 'pairs' in z:
  table(r/'pairs.csv',['old','new','scope','loss_loss','loss_tie','fix','tie_loss','tie_tie','tie_win','harm','win_tie','win_win'],([M[a0],M[a1],scope,*z['pairs'][:,j,k].sum(0).ravel()] for j,(a0,a1) in enumerate(z['comps']) for k,scope in enumerate(['all','non_source','deep_non_source'])))
  j=1;print('diag',i,'deep',z['deep'][:,j].sum(0),'mass',z['mass'][:,j].mean(0),'top',z['top_delta'][:,j].sum(0),'late',z['late'][:,[0,5,7]].mean(0),'source',z['source'][:,[5,7],6].mean(0),'ap',a[:,[5,7]].mean(0))
 else:print(i,M,a.mean(0),z['trans'].sum(0))
 print('cost',i,idx['ready']['seconds'],idx['ready']['peak'],np.quantile(z['dt'],[.5,.95]),read(r/'done.json')['seconds'])
 return z
if __name__=='__main__':
 for run in sys.argv[1:]:
  p=d/run
  for i in (1,2):load(p,i)
