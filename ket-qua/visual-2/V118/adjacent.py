from pathlib import Path
import hashlib,numpy as np,json,csv
r=Path(__file__).resolve().parent;rows=[]
for i,n in [(1,300),(2,252)]:
 def load(j):
  f=r.parent/f'V{j}/pilot1/split{i}/{n:05d}.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];return np.load(f,allow_pickle=False)
 a,b=load(118),load(117);out=[]
 for k in ['label','src','photo_labels','index']:np.testing.assert_array_equal(a[k],b[k])
 for j,c in enumerate(a['label']):
  ids=np.flatnonzero(a['photo_labels']==c);p=a['positive_ranks'][j,:,:len(ids)].astype(int);v=b['positive_ranks'][j,1,:len(ids)]
  where={int(x[0]):x for x in a['matched'][j] if x[3]>0}
  idx={p[0,h]:h for h in range(len(ids)) if ids[h]!=a['src'][j] and p[0,h] in where}
  for k,h in idx.items():
   assert [k,v[h],p[1,h]]==list(where[k][:3]);
   if not (v[h]>1000 and k-1 in idx and k+1 in idx):continue
   z=[idx[k-1],h,idx[k+1]];l,t,u=v[z]
   if not (200<l<=1000 and 200<u<=1000 and where[k-1][3]==where[k][3]==where[k+1][3]):continue
   out.append([j,c,*(p[y,z].astype(int).tolist()[1] for y in [1,4]),*(float(p[y,h]>1000)-np.mean(p[y,z[::2]]>1000) for y in range(len(p)))])
 x=np.array(out);print(i,len(out),len(set(x[:,0])));ref=next(q for q in csv.DictReader((r/'within_query.csv').open()) if q['split']==str(i) and q['metric']=='fell118' and q['rule'].endswith('adjacent'));assert len(out)==int(ref['n']);assert abs(x[:,5].mean()-float(ref['delta']))<1e-12
 y=x[:,1].astype(int);k=len(set(y));W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000);den=np.bincount(y)
 for mode,z in zip(['QprojSR','V118','Qproj','SR','FP','QprojSham','Q','QprojNewP'],x[:,4:].T):
  s=np.bincount(y,weights=z);loo=(s.sum()-s)/(len(z)-den);q=[z.mean(),*np.quantile(W@s/(W@den),[.025,.975]),min(loo),max(loo)];rows.append([i,mode,len(z),*q]);print(mode,np.round(q,5))
with (r/'adjacent.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split mode n gap lo hi minleave maxleave'.split());w.writerows(rows)
