from pathlib import Path
import json,hashlib,numpy as np,csv
d=Path(__file__).resolve().parent
out=[]
for i,n in [(1,300),(2,252)]:
 f=d.parent/'V106'/f'pilot1/split{i}/{n:05}.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  y=z['label'];g=z['photo_labels'];v=z['positive_ranks'];src=z['src'];k=len(np.unique(y));assert (np.bincount(y)==12).all() and len(set(src))==n
  assert list(z['modes'][[17,22,7,1,18,0]])==['QprojSR','V104','B','FP','QprojSham','CLIP']
 W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 f=d/f'pilot1/split{i}/{n:05}.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  for key,old in [('label',y),('photo_labels',g),('src',src)]:np.testing.assert_array_equal(z[key],old)
  ids=[17,7,2,5,1,18,8,20];U=z['positive_ranks'];X=z['metrics'][:,ids,0]
  assert list(z['modes'][ids])==['QprojSR','B','Qproj','SR','FP','QprojSham','Q','Opposite']
  np.testing.assert_array_equal(U[:,[0,4,5]],v[:,[0,3,4]])
  for t in range(n):
   m=(g==y[t]).sum();rr=U[t,:,:m].astype(float);assert (rr>0).all()
   np.testing.assert_allclose(((rr.argsort(1).argsort(1)+1)/rr).mean(1),X[t],atol=1.e-6)
 for h,tag in enumerate(['base','gatePhoto','FPphoto','FPsketch','FPboth','sham','gateSketch','gateBoth']):
  if h==0:continue
  for scheme in ('triple','CLIP'):
   rows=[]
   for t in range(n):
    J=np.flatnonzero((y==y[t])&(np.arange(n)!=t));pos=np.flatnonzero(g==y[t]);m=len(pos)
    assert len(J)==11 and t not in J
    eligible=~np.isin(pos,src[J])&(pos!=src[t]);assert eligible.sum()==m-12
    mask=v[J,:,:m]>1000
    H=(mask[:,:3].all(1) if scheme=='triple' else mask[:,5]).sum(0)>=6
    hard=eligible&H;other=eligible&~H
    assert hard.any() and other.any()
    R=U[t,[0,h],:m].astype(float)
    L=(R-R.argsort(1).argsort(1)-1)/R/m
    delta=[]
    for group in (hard,other):
     for cutoff in (1000,200):
      old,new=R[:,group]<=cutoff
      delta.extend([(new&~old).sum(),(~new&old).sum(),100*(new.mean()-old.mean())])
     delta.append(100*(L[0,group]-L[1,group]).sum())
    rows.append(delta)
   rows=np.array(rows)
   for j in (2,5,6,9,12,13):
    x=rows[:,j];by=np.bincount(y,weights=x)/12;loo=(by.sum()-by)/(k-1)
    row=[i,tag,scheme,'hard' if j<7 else 'other',{2:'top1000',5:'top200',6:'APall'}[j%7],x.mean(),*np.quantile(W@by/k,[.025,.975]),(by>0).sum(),loo.min(),loo.max()];out.append(row);
    if j==2:print(*row[:5],np.round(row[5:],4))
with (d/'held_groups.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split method scheme group event delta_QprojSR lo95 hi95 wins leave_min leave_max'.split());w.writerows(out)
