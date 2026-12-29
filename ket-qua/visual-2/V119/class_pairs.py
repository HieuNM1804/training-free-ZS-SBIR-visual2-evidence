from pathlib import Path
import numpy as np,hashlib,json,csv
d=Path(__file__).resolve().parent;out=[]
for i,n in [(1,300),(2,252)]:
 f=d/f'pilot1/split{i}/{n:05}.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  y=z['label'];g=z['photo_labels'];top=z['top_ids'];m=z['modes'];hits=z['hits']
 k=len(set(y));c=np.bincount(y);assert (c==12).all()
 W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000);L=1-np.eye(k);A=np.vstack((np.ones(k),W,L));den=A.sum(1)**2-(A*A).sum(1);assert min(den)>0
 rows={}
 for col,j in enumerate([12,7,17,13,14,1,19,15]):
  x=top[:,col];np.testing.assert_array_equal((g[x]==y[:,None]).sum(1),hits[:,j]);assert all(len(set(a))==200 for a in x)
  C=np.stack([np.bincount(x[y==l].ravel(),minlength=len(g)) for l in range(k)]).astype(float)
  within=(C*(C-1)).sum(1)/(12*11);cross=C@C.T/144;np.fill_diagonal(cross,0)
  u=((A@cross)*A).sum(1)/den;v=A@within/A.sum(1);rows[m[j]]=[u,v,v-u]
  for key,z0 in [('within',v),('across',u)]:
   with (d/'overlap.csv').open() as f1:ref,=[t for t in csv.DictReader(f1) if int(t['split'])==i and t['mode']==m[j] and t['statistic']==key]
   assert abs(z0[0]-float(ref['mean']))<.00005
 for key in ['B','QprojSR','Angle','FP','MeanInput','Null','Reverse','B-QprojSR','MeanInput-QprojSR','B-MeanInput']:
  for t,tag in enumerate(['across','within','gap']):
   u=rows[key][t] if key in rows else rows[key.split('-')[0]][t]-rows[key.split('-')[1]][t]
   out.append([i,key,tag,u[0],*np.quantile(u[1:10001],[.025,.975]),min(u[-k:]),max(u[-k:])]);print(*out[-1][:3],np.round(out[-1][3:],4))
with (d/'class_pairs.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split mode statistic mean lo hi min_leave max_leave'.split());w.writerows(out)
