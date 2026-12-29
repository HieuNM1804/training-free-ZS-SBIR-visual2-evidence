from pathlib import Path
import hashlib,json,numpy as np,csv
r=Path(__file__).resolve().parent;out=[]
for i,n in [(1,300),(2,252)]:
 def load(j):
  p=r.parent/f'V{j}/pilot1/split{i}/{n:05}.npz';assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
  with np.load(p,allow_pickle=False) as f:return {k:f[k] for k in ['positive_ranks','label','index','src','photo_labels','matched'] if k in f}
 a=load(118);b=load(117);hits=[]
 for k in ['label','index','src','photo_labels']:np.testing.assert_array_equal(a[k],b[k])
 for j,c in enumerate(a['label']):
  ids=np.flatnonzero(a['photo_labels']==c);v=np.vstack((a['positive_ranks'][j],b['positive_ranks'][j,1]))[:,:len(ids)].astype(int)
  h=a['matched'][j];h=h[h[:,3]>0];hh={int(t[0]):t for t in h};idx={v[0,p]:p for p in range(len(ids)) if ids[p]!=a['src'][j] and v[0,p] in hh}
  for k in sorted(idx):
   if k-1 not in idx or k+1 not in idx or not hh[k-1][3]==hh[k][3]==hh[k+1][3]:continue
   z=v[:,[idx[k-1],idx[k],idx[k+1]]];assert (z[[0,8,1],1]==hh[k][:3]).all();hits.append((j,c,z))
 y=np.array([x[1] for x in hits]);v=np.stack([x[2] for x in hits]);C=np.bincount(y);K=len(C);w=np.random.default_rng(42).multinomial(K,[1/K]*K,10000);print(i,len(y),len(set(x[0] for x in hits)),K)
 old=(v[:,8,1]>1000)&((v[:,8,[0,2]]>200)&(v[:,8,[0,2]]<=1000)).all(1);assert old.sum()==[656,662][i-1]
 for j,m in enumerate('QprojSR V118 Qproj SR FP QprojSham Q QprojNewP V117'.split()):
  miss=v[:,j]>1000;t=miss[:,1]-miss[:,[0,2]].mean(1);s=np.bincount(y,weights=t);loo=(s.sum()-s)/(len(y)-C);z=[i,m,len(t),miss[:,1].mean(),miss[:,[0,2]].mean(),t.mean(),*np.quantile(w@s/(w@C),[.025,.975]),loo.min(),loo.max(),t[old].mean()];out.append(z);print(m,np.round(z[3:],5))
with (r/'eligible.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split mode n middle neighbors gap lo95 hi95 min_leave max_leave selected_gap'.split());w.writerows(out)
