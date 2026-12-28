from pathlib import Path
import numpy as np,csv,json,hashlib
r=Path(__file__).resolve().parents[1];rows=[]
for i,k in [(1,0),(2,2)]:
 def get(j):
  p=max((r/f'V{j:03}'/('full2' if j==67 else 'pilot2' if j==70 else 'pilot1')/f'split{i}').glob('*.npz'))
  assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
  with np.load(p,allow_pickle=False) as t:return {x:t[x] for x in ('label','index','metrics','modes')+(('source_rank',) if j==67 else ('top_ids','photo_labels','src','hits'))}
 full=get(67);a=get(75);ix=a['index'];y=a['label'];g=a['photo_labels'];src=a['src'];assert (g[src]==y).all()
 old=full['metrics'][ix,:,k].max(1);hard=old<.5;sm=full['source_rank'][ix].min(1)<=200
 top=[a['top_ids'][:,2]];best=old.copy()
 for j in range(68,76):
  t=get(j)
  for key in ('index','src','photo_labels','label'):np.testing.assert_array_equal(t[key],a[key])
  np.testing.assert_array_equal(t['top_ids'][:,2],top[0]);assert t['modes'][7]=='B' and t['modes'][17]=='QprojSR'
  u=t['top_ids'][:,1];np.testing.assert_array_equal((g[u]==y[:,None]).sum(1),t['hits'][:,7]);top.append(u);best=np.maximum(best,t['metrics'][:,7,k])
 # For a varying set of false positive IDs, compare conditional class histograms.
 c=len(np.unique(y));N=len(y);w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000)
 # Conditional wrong-class overlap after deleting common IDs on both sides.
 np.testing.assert_array_equal(full['index'][ix],ix);np.testing.assert_array_equal(full['label'][ix],y)
 def wrong(ids):return [set(map(int,arr[g[arr]!=l])) for arr,l in zip(ids,y)]
 anchor=wrong(top[0]);valid=np.array([len(a)>0 for a in anchor])
 # Exact expected match after drawing one wrong ID per list.
 overlap=np.full((8,N,N),np.nan)
 for j,ids in enumerate(top[1:]):
  other=wrong(ids)
  for a1,a2 in zip(*np.where(y[:,None]==y[None,:])):
   left=anchor[a1]-other[a2];right=other[a2]-anchor[a1]
   if not left or not right:continue
   x=np.bincount(g[list(left)],minlength=c).astype(float)
   z=np.bincount(g[list(right)],minlength=c).astype(float)
   overlap[j,a1,a2]=(x@z)/(len(left)*len(right))
 for group,mask in [('all',valid),('hard28',hard&valid),('hard36',(best<.5)&valid)]:
  for variant in ['all','except68','except75']:
   select=np.arange(8) != {'all':-1,'except68':0,'except75':7}[variant]
   data=[]
   for a1 in np.flatnonzero(mask):
    peers=(y==y[a1])&(src!=src[a1])&mask
    same=overlap[:,a1,a1];other=overlap[:,a1,peers];good=select&np.isfinite(same)&np.isfinite(other).any(1)
    if good.any():data.append([y[a1],same[good].mean(),np.nanmean(other[good],axis=1).mean(),good.sum()])
   label,u,v,m=np.array(data).T;label=label.astype(int);delta=100*(u-v)
   weight=w[:,label];weight=weight[weight.sum(1)>0];ci=np.quantile(weight@delta/weight.sum(1),[.025,.975])
   row=[i,group,variant,len(u),len(set(label)),m.mean(),100*u.mean(),100*v.mean(),delta.mean(),*ci];rows.append(row);print(*row[:5],*np.round(row[5:],3))
with (r/'V075/matched.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split group variants n classes mean_methods same peer delta lo95 hi95'.split());w.writerows(rows)
