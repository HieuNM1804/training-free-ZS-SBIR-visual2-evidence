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
 sim=np.zeros((N,N));num=np.zeros_like(sim)
 for ids in top[1:]:
  other=wrong(ids)
  for a1,a2 in zip(*np.where(y[:,None]==y[None,:])):
   left=anchor[a1]-other[a2];right=other[a2]-anchor[a1]
   if not left or not right:continue
   assert left.isdisjoint(right)
   p=np.bincount(g[list(left)],minlength=c)/len(left)
   q=np.bincount(g[list(right)],minlength=c)/len(right)
   sim[a1,a2]+=np.minimum(p,q).sum();num[a1,a2]+=1
 same=sim.diagonal()/np.maximum(num.diagonal(),1)
 for group,mask in [('all',valid),('hard28',hard&valid),('hard36',(best<.5)&valid)]:
  peers=(y[:,None]==y[None,:])&(src[:,None]!=src[None,:])&mask[None,:]&(num>0)
  keep=mask&(peers.sum(1)>0)&(num.diagonal()>0)
  rival=((sim/np.maximum(num,1))*peers).sum(1)/peers.sum(1).clip(min=1)
  wt=w[:,y] *keep;wt=wt[wt.sum(1)>0];delta=(same-rival)*100
  row=[i,group,keep.sum(),len(set(y[keep])),100*same[keep].mean(),100*rival[keep].mean(),delta[keep].mean(),*np.quantile(wt@delta/wt.sum(1),[.025,.975])];rows.append(row);print(*row[:2],*np.round(row[2:],3))
with (r/'V075/disjoint.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split subset n classes same peer delta lo95 hi95'.split());w.writerows(rows)
