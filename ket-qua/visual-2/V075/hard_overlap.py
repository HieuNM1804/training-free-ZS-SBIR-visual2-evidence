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
 counts=[]
 for j in range(len(ix)):
  pools=[set(map(int,u[j]))-{int(src[j])} for u in top];good=set(np.flatnonzero(g==y[j]));allhits=set.union(*pools)&good
  counts.append([len(pools[0]&good),len(allhits),len(set.intersection(*pools)-good),len(allhits)>=200])
 for name,mask in [('all',y>=0),('hard',hard),('still_hard',best<.5),('hard_no_source',hard&~sm),('hard_source',hard&sm)]:
  row=[i,name,sum(mask),*np.mean(np.array(counts)[mask],axis=0),np.sum(best[mask]>=.5)];rows.append(row);print(*row[:3],*np.round(row[3:],3))
with (r/'V075/hard_overlap.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split group n mean_correct_SR mean_correct_union mean_wrong_common share_ge200 above50'.split());w.writerows(rows)
