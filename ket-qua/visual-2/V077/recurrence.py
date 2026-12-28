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
 t=get(77)
 for key in ('index','src','photo_labels','label'):np.testing.assert_array_equal(a[key],t[key])
 np.testing.assert_array_equal(t['top_ids'][:,2],top[0]);assert (best<.5).sum()==[56,48][i-1]
 def repeat(j,k):
  T=t['top_ids'][:,j];np.testing.assert_array_equal((g[T]==y[:,None]).sum(1),t['hits'][:,k]);out=[]
  for u,v in zip(anchor,wrong(T)):
   x,z=u-v,v-u
   if not x or not z:out.append(np.nan);continue
   hist=lambda m:np.bincount(g[list(m)],minlength=c).astype(float)/len(m)
   out.append(100*hist(x)@hist(z))
  return np.array(out)
 b=repeat(1,7);ap=t['metrics'][:,:,k].astype(float)*100
 for name,tidx,m in [('Null',3,13),('Angle',4,14),('V016',0,12)]:
  control=repeat(tidx,m)
  for group,mask in [('all',y>=0),('hard36',best<.5),('hard28-with-source',hard&sm),('hard28-without-source',hard&~sm)]:
   for measure,x1,x0 in [('wrong_repeat_pp',b,control),('AP',ap[:,7],ap[:,m])]:
    keep=mask&np.isfinite(x1+x0);weight=w[:,y[keep]];weight=weight[weight.sum(1)>0]
    delta=(x1-x0)[keep];ci=np.quantile(weight@delta/weight.sum(1),[.025,.975]);row=[i,name,group,measure,sum(keep),len(set(y[keep])),x1[keep].mean(),x0[keep].mean(),delta.mean(),*ci];rows.append(row);print(*row[:6],*np.round(row[6:],4))
with (r/'V077/recurrence.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split control subset outcome n classes B ref delta lo95 hi95'.split());w.writerows(rows)
