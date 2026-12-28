from pathlib import Path
import json,hashlib,numpy as np,csv
d=Path(__file__).resolve().parent
out=[]
for i,n in [(1,300),(2,252)]:
 f=d/f'pilot1/split{i}/{n:05}.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  y=z['label'];g=z['photo_labels'];v=z['positive_ranks'];src=z['src'];k=len(np.unique(y));assert (np.bincount(y)==12).all() and len(set(src))==n
  assert list(z['modes'][[17,22,7,1,18,0]])==['QprojSR','V104','B','FP','QprojSham','CLIP']
 W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 rows=[]
 for t in range(n):
  J=np.flatnonzero((y==y[t])&(np.arange(n)!=t));pos=np.flatnonzero(g==y[t]);m=len(pos)
  assert len(J)==11 and t not in J
  eligible=~np.isin(pos,src[J])&(pos!=src[t]);assert eligible.sum()==m-12
  H=(v[J,:3,:m]>1000).all(1).sum(0)>=6
  hard=eligible&H;other=eligible&~H
  assert hard.any() and other.any()
  a=v[t,:,:m]>1000;obs=np.vstack((a[:3].all(0),a[0],a[3],a[4],a[5],v[t,0,:m]<=200))
  rows.append([hard.sum(),other.sum(),*obs[:,hard].mean(1),*obs[:,other].mean(1)])
 rows=np.array(rows);print(i,'mean counts H and other',rows[:,:2].mean(0))
 for j,name in enumerate(['triple','QprojSR','FP','Sham','CLIP','QprojSR_top200']):
  a,b=rows[:,j+2]*100,rows[:,j+8]*100;delta=a-b;by=np.bincount(y,weights=delta)/12
  leave=(by.sum()-by)/(k-1);rec=[i,name,a.mean(),b.mean(),delta.mean(),*np.quantile(W@by/k,[.025,.975]),(by>0).sum(),leave.min(),leave.max()];out.append(rec);print(i,name,np.round(rec[2:],3))
with (d/'held_out.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split event hard_pct other_pct delta lo95 hi95 positive_classes leave_min leave_max'.split());w.writerows(out)
