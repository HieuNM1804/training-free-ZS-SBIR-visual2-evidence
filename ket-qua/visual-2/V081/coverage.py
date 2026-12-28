from pathlib import Path
import numpy as np,csv,json,hashlib
r=Path(__file__).resolve().parents[1];rows=[]
for i,k in [(1,0),(2,2)]:
 def get(j):
  p=max((r/f'V{j:03}'/('full2' if j==67 else 'pilot2' if j==70 else 'pilot1')/f'split{i}').glob('*.npz'))
  assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
  with np.load(p,allow_pickle=False) as t:return {x:t[x] for x in ('label','index','metrics','modes')+(('source_rank',) if j==67 else ('top_ids','photo_labels','src','hits'))}
 full=get(67);a=get(80);ix=a['index'];y=a['label'];g=a['photo_labels'];src=a['src'];assert (g[src]==y).all()
 old=full['metrics'][ix,:,k].max(1);hard=old<.5;sm=full['source_rank'][ix].min(1)<=200
 top=[a['top_ids'][:,2]];best=old.copy()
 for j in range(68,81):
  t=get(j)
  for key in ('index','src','photo_labels','label'):np.testing.assert_array_equal(t[key],a[key])
  np.testing.assert_array_equal(t['top_ids'][:,2],top[0]);assert t['modes'][7]=='B' and t['modes'][17]=='QprojSR'
  u=t['top_ids'][:,1];np.testing.assert_array_equal((g[u]==y[:,None]).sum(1),t['hits'][:,7]);top.append(u);best=np.maximum(best,t['metrics'][:,7,k])
 z=get(81)
 for key in ('index','label','src','photo_labels'):np.testing.assert_array_equal(z[key],a[key])
 np.testing.assert_array_equal(z['top_ids'][:,2],top[0]);np.testing.assert_array_equal(z['metrics'][:,7],z['metrics'][:,8]); L=np.stack(top,1)
 with np.load(max((r/'V081/pilot1'/f'split{i}').glob('*.npz')),allow_pickle=False) as q:change=q['score_change']
 def ids(m,j):
  u=z['top_ids'][:,m];np.testing.assert_array_equal((g[u]==y[:,None]).sum(1),z['hits'][:,j]);return u
 B=ids(1,7);FP=ids(5,1);N=ids(3,13);X=ids(4,14)
 U=[]
 for l,t,v,x,o,b,h in zip(L,y,src,B,FP,N,X):
  good=lambda p:set(map(int,p[(g[p]==t)&(p!=v)]))
  union=good(l);anchor=good(l[0]);u=good(x);f=good(o)
  U.append([len(anchor),len(union),len(u),len(u-f)-len(f-u),len(u-union),len(good(b)-union),len(good(h)-union)])
 U=np.array(U); c=y.max()+1;w=np.random.default_rng(42).multinomial(c,[1/c]*c,size=10000)
 for tag,h in [('all',np.ones(len(y),bool)),('hard28',hard),('others',~hard)]:
  n=np.bincount(y[h],minlength=c);den=w@n;denpos=den>0
  for mode,v in zip(['SR','union','B','B_minus_FP','new_B','new_Null','new_Angle','active','delta_AP_FP'],[*U.T,(change>0).astype(int),100*(z['metrics'][:,7,k].astype(float)-z['metrics'][:,1,k])]):
   t=np.bincount(y[h],weights=v[h],minlength=c);row=[i,tag,mode,h.sum(),v[h].mean(),*np.quantile((w@t)[denpos]/den[denpos],[.025,.975])];rows.append(row)
   if tag=='hard28' or mode=='active':print(*row[:4],*np.round(row[4:],4))
with (r/'V081/coverage.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split group mode n mean lo hi'.split());w.writerows(rows)
