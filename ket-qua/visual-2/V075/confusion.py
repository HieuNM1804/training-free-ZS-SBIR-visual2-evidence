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
 def hist(ids):
  a=np.stack([np.bincount(arr,minlength=c) for arr in g[ids]])
  a[np.arange(N),y]=0
  return a/np.maximum(a.sum(1,keepdims=True),1)
 anchor=hist(top[0]);valid=(anchor.sum(1)>0)
 sim=np.zeros((N,N));num=np.zeros_like(sim)
 for ids in top[1:]:
  t=hist(ids);ok=valid[:,None]&(t.sum(1)>0)[None,:]
  sim+=np.minimum(anchor[:,None,:],t[None,:,:]).sum(2)*ok;num+=ok
 same=sim.diagonal()/np.maximum(num.diagonal(),1)
 for group,mask in [('all',valid),('hard28',hard&valid),('hard36',(best<.5)&valid)]:
  peers=(y[:,None]==y[None,:])&(src[:,None]!=src[None,:])&mask[None,:]&(num>0)
  keep=mask&(peers.sum(1)>0)&(num.diagonal()>0)
  rival=((sim/np.maximum(num,1))*peers).sum(1)/peers.sum(1).clip(min=1)
  wt=w[:,y] *keep;wt=wt[wt.sum(1)>0];delta=(same-rival)*100
  row=[i,group,keep.sum(),len(set(y[keep])),100*same[keep].mean(),100*rival[keep].mean(),delta[keep].mean(),*np.quantile(wt@delta/wt.sum(1),[.025,.975])];rows.append(row);print(*row[:2],*np.round(row[2:],3))
with (r/'V075/confusion.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split subset n classes same peer delta lo95 hi95'.split());w.writerows(rows)
