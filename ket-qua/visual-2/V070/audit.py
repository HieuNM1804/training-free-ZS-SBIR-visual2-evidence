"""Audit an offline Visual-2 pilot and report class-paired comparisons."""
from pathlib import Path as P
import sys, csv, hashlib, json, tarfile, zipfile
import numpy as np
sys.path.insert(0,str(P(__file__).resolve().parents[1]))
from read_git import open_run
r=P(__file__).resolve().parents[1]
p=r/sys.argv[1]; u=p/'pilot2'
read=lambda f: json.loads(f.read_bytes())
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
def load(q):
 f=max(q.glob('*.npz'));assert sha(f)==read(f.with_suffix('.json'))['sha']
 with np.load(f,allow_pickle=False) as z:return dict(z)
def save(f,fields,rows):
 with f.open('w',encoding='utf-8-sig',newline='') as dest:
  w=csv.writer(dest);w.writerow(fields.split());w.writerows(rows)
assert sha(u/'results.zip')==(u/'receipt.sha256').read_text().split()[0]
assert sha(u/'code.tgz')==read(u/'launch.json')['sha']
with tarfile.open(u/'code.tgz') as f:assert f.extractfile('plan.md').read()==(p/'plan.md').read_bytes()
with zipfile.ZipFile(u/'results.zip') as arc:
 assert all((u/name).read_bytes()==arc.read(name) for name in arc.namelist())
cost=[]; results=[]; examples=[]; gates=[]
with open_run('V046/full1') as baseline:
 assert sha(baseline/'results.zip')=='c4091055b29694967cde5254e54a0f906189811f70ad18593650111140590e59'
 for i in [1,2]:
  d=u/f'split{i}'; old=baseline/d.name; ref=load(old); z=load(d);ix=z['index'];meta=read(d/'check.json');md=read(d/'index.json')
  pr=d/'proof'; assert read(pr/'result.json')['passed']
  for j in range(6):assert read(pr/f'{j}-exit.json')==dict(status=0,rejected=True)
  assert md['rgb']==read(old/'index.json')['rgb'] and meta['ids_sha']==read(old/'check.json')['ids_sha']
  assert len(ix)==len(set(ix))==[300,252][i-1] and meta['selected']==ix.tolist()
  for k in ['label','path']:np.testing.assert_array_equal(z[k],ref[k][ix])
  a=z['metrics'].astype(float)*100; modes=z['modes'].tolist();hosts=ref['modes'].tolist()
  print('Ref modes',hosts,'pilot',modes,flush=True)
  for k,h in [(j,j) for j in range(7)]+[(12,7),(17,13),(18,14)]:
   np.testing.assert_array_equal(z['metrics'][:,k],ref['metrics'][ix,h],err_msg=modes[k])
  for k in ['metrics','hits','late','source','margins']:
   np.testing.assert_array_equal(z[k][:,12],z[k][:,16],err_msg=k)
  y=z['label']; c=len(meta['names']); n=np.bincount(y);assert (n==12).all()
  w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000);den=w@n
  def stats(x):
   t=np.bincount(y,weights=x);loo=(t.sum()-t)/(n.sum()-n)
   return [np.mean(x),*np.quantile(w@t/den,[.025,.975]),(t>0).sum(),loo.min(),loo.max()]
  main=a[:,:,2*i-2];src=(z['source'][:,:,0]<=200).astype(int);h=z['hits'].astype(int)
  np.testing.assert_allclose(h,2*a[:,:,3],rtol=0,atol=1.e-5)
  np.testing.assert_allclose(a[:,:,0]+100*z['loss'],100,rtol=0,atol=1.e-4)
  cost.append([i,md['ready']['seconds'],md['ready']['peak'],*np.quantile(1000*z['dt'],[.5,.95]),read(d/'done.json')['seconds']])
  save(d/'summary.csv','mode ap_all p100 ap200 p200 lo hi',[[m,*a[:,j].mean(0),*stats(main[:,j])[1:3]] for j,m in enumerate(modes)])
  save(d/'classes.csv','class n mode ap_all p100 ap200 p200',[[name,n[l],m,*a[y==l,j].mean(0)] for l,name in enumerate(meta['names']) for j,m in enumerate(modes)])
  rows=[];leave=[]
  for j,m in enumerate(modes):
   delta=main[:,7]-main[:,j];s=stats(delta);rows.append([m,'B',*s]);results.append([i,*rows[-1]])
   leave.extend([name,m,'B',np.mean(delta[y!=l])] for l,name in enumerate(meta['names']))
   if j in [0,1,7,12,13,14,15,17,18]: print(i,m,round(main[:,j].mean(),4),np.round(s,4))
  save(d/'paired.csv','a b diff lo hi wins min_leave max_leave',rows)
  save(d/'leave.csv','omitted a b diff',leave)
  tables=[];groups=[]
  for j,name in enumerate(modes):
   s=100*z['shift'][:,[16,7,15,17,18,13,14].index(j),0,2,2,3] if j in [16,7,15,17,18,13,14] else None
   if s is not None:
    val=100*z['shift'][:,1,0,2,2,3]-s;groups.append([i,name,'stay_deep_delta',*stats(val)])
   other=h-src
   groups.append([i,name,'net_other',*stats(other[:,7]-other[:,j])]);groups.append([i,name,'margin',*stats(z['source'][:,7,4]-z['source'][:,j,4])]);
  for k,(j,b) in enumerate(z['comps']):
   ch=z['top_delta'][:,k];np.testing.assert_array_equal(h[:,b]-h[:,j],ch[:,0]-ch[:,1]);v=src[:,b]-src[:,j];enter=(v>0).sum();exit=(v<0).sum()
   fixed,broken=z['pairs'][:,k,1].sum(0)[[0,2],[2,0]];tables.append([modes[j],modes[b],enter,exit,ch[:,0].sum()-enter,ch[:,1].sum()-exit,fixed,broken]);
   if j in (12,17) and b==7: print(i,tables[-1])
  save(d/'moves.csv','old new source_in source_out other_in other_out fixed_other broken_other',tables)
  save(d/'effects.csv','split comparator metric diff lo hi wins min_leave max_leave',groups)
  for row in groups:
   if row[1] in ['Null','Reverse','V016','QprojSR'] and row[2] in ['net_other','stay_deep_delta']:print(*row[:3],np.round(row[3:6],4))
  for j in [np.argmin(main[:,7]-main[:,17]),np.argmax(main[:,7]-main[:,17])]:examples.append([i,z['path'][j],main[j,17],main[j,7],h[j,7]-src[j,7],h[j,17]-src[j,17]])
  for k in [0,1,2,3,7,12,13,15,17,18]:gates.append([i,modes[k],*a[:,k].mean(0)])
save(u/'examples.csv','split query base B B_other base_other',examples)
save(u/'cost.csv','split index_s peak_index_bytes p50_ms p95_ms worker_eval_s',cost)
save(p/'results.csv','split mode ap_all p100 ap200 p200',gates)
print('verified',p.name,cost)
