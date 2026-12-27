from pathlib import Path
import json,csv,hashlib,zipfile,tarfile,re,subprocess
import numpy as np
r=Path(__file__).resolve().parent
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def identical(p,archive,k):
 with p.open('rb') as local,archive.open(k) as saved:
  while True:
   buf=local.read(262144)
   if buf!=saved.read(262144):return False
   if not buf:return True
read=lambda p:json.loads(p.read_bytes())
from read_git import audit_tree
local=r
with audit_tree(local) as r:
 refs={};seen=[set(),set()];out=[];checks=[];errs=[]
 for f in sorted(r.glob('V*/*/receipt.sha256')):
  u=f.parent;t=u.parent;tag=t.name;full=tag in ('V003','V022','V046');info=read(u/'launch.json');assert sha(u/'code.tgz')==info['sha'] and sha(u/'results.zip')==f.read_text().split()[0]
  with zipfile.ZipFile(u/'results.zip') as a:assert all(identical(u/k,a,k) for k in a.namelist())
  branch=re.search(r'research/(visual2-[a-z-]+)',(t/'README.md').read_text('utf-8-sig'))[1];w=local.parents[1]/'.method-worktrees'/branch
  def git(*a):return subprocess.check_output(['git','-C',str(w),*a]).decode().strip()
  head=git('rev-parse','HEAD');assert git('branch','--show-current')=='research/'+branch
  with tarfile.open(u/'code.tgz') as a:
   assert a.extractfile('plan.md').read()==(t/'plan.md').read_bytes()
   for k in a.getnames():
    if k.endswith('.py'):assert a.extractfile(k).read()==(w/'visual2'/k).read_bytes().replace(b'\r\n',b'\n'),(branch,k)
  checks.append([tag,u.name,branch,head,sha(t/'plan.md'),info['sha'],sha(u/'results.zip'),info['path'],git('status','--porcelain')])
  def verify_split(i):
   p=u/f'split{i}';zfile=max(p.glob('*.npz'));assert sha(zfile)==read(zfile.with_suffix('.json'))['sha'];z=np.load(zfile,allow_pickle=False) if full else dict(np.load(zfile,allow_pickle=False));pr=p/'proof';assert read(pr/'result.json')['passed'];assert all(read(pr/f'{h}-exit.json')==dict(status=0,rejected=True) for h in range(6))
   orig=r/f'V003/full1/split{i}';x=np.load(max(orig.glob('*.npz')));ix=z['index'];a=z['metrics'];y=z['label'];assert np.array_equal(z['path'],x['path'][ix]);np.testing.assert_array_equal(a[:,:7],x['metrics'][ix]);assert read(p/'index.json')['rgb']==read(orig/'index.json')['rgb']
   assert len(set(z['path']))==len(ix)==read(p/'done.json')['n'];assert read(p/'check.json')['selected']==ix.tolist()
   if tag=='V046':
    assert u.name=='full1' and ix.tolist()==list(range(len(x['path'])))
    assert read(p/'check.json')['ids_sha']==read(orig/'check.json')['ids_sha']
    with np.load(max((r/f'V022/full1/split{i}').glob('*.npz'))) as ref:
     for key in ('score_sha','modes','metrics','path','index','label'):np.testing.assert_array_equal(z[key],ref[key],err_msg=key)
    assert z['methods'].tolist()==[0,7,13,14] and z['cuts'].tolist()==[0,100,200,500,1000]
    assert (np.diff(z['levels'],axis=1)>=-1.e-12).all() and np.max(z['levels'])<=1.0000001
    np.testing.assert_allclose(a[:,z['methods'],0],z['levels'][:,0],rtol=0,atol=1e-6)
   elif tag=='V022':
    assert u.name=='full1' and ix.tolist()==list(range(len(x['path'])))
    assert read(p/'check.json')['ids_sha']==read(orig/'check.json')['ids_sha']
    np.testing.assert_array_equal(y,x['label']);prior=set()
    for h in range(16,22):
     pilot=r/f'V{h:03}/pilot1/split{i}';pf=max(pilot.glob('*.npz'))
     assert sha(pf)==read(pf.with_suffix('.json'))['sha']
     with np.load(pf,allow_pickle=False) as old:
      pos=old['index'];assert prior.isdisjoint(pos);prior.update(pos)
      sel=list(old['modes']).index('B' if h==16 else 'V016')
      for key in ('path','src','label'):np.testing.assert_array_equal(z[key][pos],old[key])
      for key in ('metrics','hits','late'):np.testing.assert_array_equal(z[key][pos,7],old[key][:,sel])
      if h==16:np.testing.assert_array_equal(z['score_sha'][pos],old['score_sha'])
    assert len(prior)==[1800,1512][i-1];print('V022 full vs V016-21',i,len(prior),'OK')
   elif tag=='V048':
    assert u.name=='replay1'
    with np.load(max((r/f'V045/replay1/split{i}').glob('*.npz'))) as prev:
     assert set(z)==set(prev.files)|{'deepids'}
     for key in prev.files:
      if key!='dt':np.testing.assert_array_equal(z[key],prev[key],err_msg=key)
    ids,ranks=z['deepids'].astype(int).transpose(1,0,2);valid=ids!=65535
    np.testing.assert_array_equal(np.sort(ranks*valid,axis=1),np.sort(z['ranks0'],axis=1))
    np.testing.assert_array_equal(ranks[ids==z['src'][:,None]],z['source'][:,12,0]);assert np.all(ids[valid]<read(p/'check.json')['nphoto'])
    print(tag,i,'matched V045 incl all hashes and positive ranks')
   elif tag=='V045':
    assert u.name=='replay1'
    with np.load(max((r/f'V044/replay1/split{i}').glob('*.npz'))) as prev:
     assert set(z)==set(prev.files)|{'ranks0','prefix0'}
     for key in prev.files:
      if key!='dt':np.testing.assert_array_equal(z[key],prev[key],err_msg=key)
    ranks=z['ranks0'].astype(int);R=z['source'][:,12,12].astype(int)
    np.testing.assert_array_equal(np.sort(z['prefix0'],axis=1),np.sort(z['top0'],axis=1))
    np.testing.assert_array_equal((ranks>0).sum(1),R)
    assert ranks.max()<=read(p/'check.json')['nphoto']
    for j,rr0 in enumerate(ranks):
     k=R[j];rr0=rr0[:k];assert rr0[0]>0 and (np.diff(rr0)>0).all()
     assert abs(np.mean(np.arange(1,k+1)/rr0)-a[j,12,0])<1.e-6
     assert (rr0<=200).sum()==z['hits'][j,12] and z['source'][j,12,0] in rr0
    print(tag,i,'V044 replay, APall from positive ranks and top 200 verified')
   elif tag=='V044':
    assert u.name=='replay1'
    with np.load(max((r/f'V039/replay1/split{i}').glob('*.npz'))) as prev:
     assert set(z)==set(prev.files)|{'negid','negvote','debits'}
     for key in prev.files:
      if key!='dt':np.testing.assert_array_equal(z[key],prev[key],err_msg=key)
    ids=z['negid'];np.testing.assert_array_equal(ids[:,12],z['top0'])
    assert ids.shape==(len(ix),23,200) and ids.max()<read(p/'check.json')['nphoto']
    panel=[0,1,2,3,4,5,6,11,17,18,21,22];D=z['debits']
    for j,alltop in enumerate(ids):
     sets=[set(row) for row in alltop];assert all(len(row)==200 for row in sets)
     votes=[sum(photo in sets[k] for k in panel) for photo in alltop[12]]
     np.testing.assert_array_equal(votes,z['negvote'][j])
     bits=z['packed'][j];correct=(np.take_along_axis(bits,alltop//8,1)>>(7-alltop%8))&1
     np.testing.assert_array_equal(correct.sum(1),z['hits'][j]);assert np.all(D[j,:,correct[12].astype(bool)]==0)
    assert np.all(D[:,::2]>=D[:,1::2]) and np.all(D>=0)
    print(tag,i,'V039 replay, 23 ranked sets, 12 votes and debit masks OK')
   elif tag=='V041':
    assert u.name=='replay1'
    with np.load(max((r/f'V040/pilot1/split{i}').glob('*.npz'))) as prev:
     assert set(z)==set(prev.files)|{'trace'}
     for key in prev.files:
      if key!='dt':np.testing.assert_array_equal(z[key],prev[key],err_msg=key)
    tr=z['trace'];assert tr.shape==(len(ix),49,9) and np.isfinite(tr).all() and tr[:,:,5].max()<0
   elif tag=='V039':
    assert u.name=='replay1';prior=r/f'V038/replay1/split{i}';priorfile=max(prior.glob('*.npz'))
    assert sha(priorfile)==read(priorfile.with_suffix('.json'))['sha']
    with np.load(priorfile,allow_pickle=False) as prev:
     assert set(z)==set(prev.files)|{'top0'}
     for key in prev.files:
      if key!='dt':np.testing.assert_array_equal(z[key],prev[key],err_msg=key)
    ids=z['top0'];assert ids.shape==(len(ix),200) and (np.diff(np.sort(ids,axis=1),axis=1)>0).all()
    assert ids.min()>=0 and ids.max()<read(p/'check.json')['nphoto']
    rel=np.unpackbits(z['packed'][:,12],axis=1);hits=np.take_along_axis(rel,ids,1)
    np.testing.assert_array_equal(hits.sum(1),z['hits'][:,12]);np.testing.assert_allclose(hits[:,:100].mean(1),a[:,12,1],atol=1e-6)
    ap=((hits.cumsum(1)*hits)/np.arange(1,201)).sum(1)/np.maximum(hits.sum(1),1)
    np.testing.assert_allclose(ap,a[:,12,2],atol=1e-6)
    print(tag,i,'verified all previous arrays except time vs V038, V016 AP200 and P100 reconstructed')
   elif tag=='V038':
    assert u.name=='replay1'
    prior=r/f'V037/pilot1/split{i}';prev=np.load(max(prior.glob('*.npz')));full_file=max((r/f'V022/full1/split{i}').glob('*.npz'));fg=np.load(full_file)
    assert z['modes'].shape==(23,) and set(z)==set(prev.files)|{'packed','base_sha','old_sha'}
    np.testing.assert_array_equal(z['base_sha'],prev['score_sha']);np.testing.assert_array_equal(z['old_sha'],fg['score_sha'][ix])
    for k in prev.files:
     if k in ['score_sha','dt']:continue
     b=z[k][:21] if k=='modes' else z[k][:,:21] if k in ('metrics','hits','source','loss','late','margins') else z[k]
     np.testing.assert_array_equal(b,prev[k],err_msg=k)
    for k in ('metrics','hits','late'):
     np.testing.assert_array_equal(z[k][:,[0,1,2,3,4,5,6,12,2,3,21,11,22,17,18]],fg[k][ix])
    packed=z['packed'];src=z['src'];hits=z['hits'];srank=z['source'][:,:,0];change=z['top_delta'];comps=z['comps']
    for start in range(0,len(ix),8):
     subset=slice(start,start+8);g=np.unpackbits(packed[subset],axis=2)
     np.testing.assert_array_equal(g.sum(2),hits[subset]);np.testing.assert_array_equal(g[np.arange(len(g)),:,src[subset]],srank[subset]<=200)
     for j,(a0,b0) in enumerate(comps):
      np.testing.assert_array_equal(np.stack([(g[:,b0]>g[:,a0]).sum(1),(g[:,a0]>g[:,b0]).sum(1)],1),change[subset,j])
    del g,packed
    print(tag,i,'verified against V037 and V022 including both score SHAs and top 200')
   elif tag in ('V012','V026','V032'):
    old={'V012':'V011','V026':'V025','V032':'V031'}[tag]
    prev=r/f'{old}/pilot1/split{i}';ref=np.load(max(prev.glob('*.npz')))
    assert set(z)==set(ref.files).union({'shift'} if tag=='V032' else set()) and 'score_sha' in z and read(prev/'check.json')==read(p/'check.json')
    for key in ref.files:
     if key!='dt':np.testing.assert_array_equal(z[key],ref[key],err_msg=key)
    if tag=='V032':
     sh=z['shift'];assert sh.shape==(len(ix),5,2,3,3,17) and np.isfinite(sh).all()
     assert (sh[:,:,1,:,:,0].sum((2,3))==1).all()
     for j,b in enumerate((16,7,15,17,18)):
      np.testing.assert_allclose(sh[:,j,:,:,:,3].sum((1,2,3)),a[:,b,0]-a[:,12,0],atol=1e-6)
     with tarfile.open(u/'code.tgz') as cur,tarfile.open(prev.parent/'code.tgz') as prior:
      for h in prior.getnames():
       if h.endswith('.py') and h!='image/run.py':assert cur.extractfile(h).read()==prior.extractfile(h).read()
    print(tag,i,'verified against',old,'all fields except time, including raw score SHA')
   elif tag in ('V055','V056','V057'):
    assert u.name=='pilot1' and set(z['path']).issubset(seen[i-1])
    pf=max((r/f'V052/pilot1/split{i}').glob('*.npz'))
    assert sha(pf)==read(pf.with_suffix('.json'))['sha']
    with np.load(pf,allow_pickle=False) as ref:
     for key in ('index','path','src','label','sample'):np.testing.assert_array_equal(z[key],ref[key],err_msg=key)
     cols=[0,1,2,3,4,5,6,12,17,18]
     np.testing.assert_array_equal(z['modes'][cols],ref['modes'][cols])
     for key in ('metrics','hits','late','margins','source'):np.testing.assert_array_equal(z[key][:,cols],ref[key][:,cols],err_msg=key)
    print(tag,i,'verified same sample and controls as V052')
   elif not full:assert seen[i-1].isdisjoint(z['path']);seen[i-1].update(z['path'])
   for q in pr.glob('*-?.json'):
    for m,v in read(q)['checks'].items():
     assert v['passed'] and v['aligned']['exact']
     if not v['native']['exact']:errs.append([tag,i,q.name,m,v['max_abs'],str(v['native'])])
   m=list(z['modes']);j=m.index('SR' if tag=='V003' else 'B');k=2*(i-1);v=a[:,:,k].astype(float);v*=100;cnt=np.bincount(y);C=len(cnt);N=len(y);assert C==[25,21][i-1] and N==([14179,12694][i-1] if full else 12*C)
   B=np.random.default_rng(42).multinomial(C,[1/C]*C,10000);den=B@cnt
   paired={(l['a'],l['b']):l for l in csv.DictReader((p/'paired.csv').read_text('utf-8-sig').splitlines())}
   for b in range(len(m)):
    diff=v[:,j]-v[:,b];total=np.bincount(y,weights=diff);ci=np.quantile((B@total)/den,[.025,.975]);loo=(diff.sum()-total)/(N-cnt);ref=paired[m[j],m[b]]
    stats=[diff.mean(),*ci,(total>0).sum(),loo.min(),loo.max()];np.testing.assert_allclose(stats,[float(ref[n]) for n in ['diff','lo','hi','wins','min_leave','max_leave']],atol=1e-8,rtol=0)
    if b in [0,1,4,5] and b!=j:out.append([tag,i,N,m[j],v[:,j].mean(),m[b],v[:,b].mean(),*stats])
   print(tag,i,N,'paired OK')
   if full:z.close()
   x.close()
  for i in [1,2]:verify_split(i)
 def write_table(name,keys,rows):
  with (local/name).open('w',encoding='utf-8-sig',newline='') as f:
   w=csv.writer(f);w.writerow(keys.split());w.writerows(rows)
 write_table('checked.csv','run label branch base_commit plan_sha256 code_sha256 results_sha256 kaggle git_status',checks)
 write_table('contrasts.csv','run split N method score ref ref_score delta lo hi wins loo_min loo_max',out)
 write_table('ties.csv','run split case mode max_abs native',errs)
 print('Verified',len(checks),'distinct pilot IDs',list(map(len,seen)),'exceptions',len(errs))
