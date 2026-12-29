from pathlib import Path
import csv,numpy as np,json,hashlib
d=Path(__file__).resolve().parent;rows=[];classes=[];diffs=[];means=[]
for i,n,pilot in [(1,14179,300),(2,12694,252)]:
 def load(j,tag,num):
  p=d.parent/f'V{j:03}/{tag}/split{i}';f=p/f'{num:05}.npz'
  assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  with np.load(f,allow_pickle=False) as z:o=dict(z)
  o.update({name:json.loads((p/f'{name}.json').read_bytes()) for name in ['index','check','done'] if name!='index'})
  o['rgb']=json.loads((p/'index.json').read_bytes())['rgb'];assert o['done']['n']==num and o['check']['seed']==42
  return o
 a=load(114,'full1',n);b=load(67,'full2',n);v=load(113,'pilot1',pilot)
 assert a['rgb']==b['rgb']==v['rgb']
 for key in ['ids_sha','names','nphoto','nquery']:assert a['check'][key]==b['check'][key]==v['check'][key]
 assert a['check']['config']==v['check']['config']
 np.testing.assert_array_equal(a['index'],np.arange(n));np.testing.assert_array_equal(a['label'],b['label'])
 np.testing.assert_array_equal(b['index'],a['index']);np.testing.assert_array_equal(v['modes'],a['modes'])
 for key in ['score_sha','bounds','metrics','label']:np.testing.assert_array_equal(a[key][v['index']],v[key])
 for j,h in [(0,0),(1,1),(2,2),(3,3),(4,4),(5,5),(6,6),(17,13),(18,14)]:
  assert a['modes'][j]==b['modes'][h];np.testing.assert_array_equal(a['metrics'][:,j],b['metrics'][:,h])
 print(i,n,'verified vs V067 and V113');y=a['label'];c=np.bincount(y);k=len(c);ids=[17,1,2,5,18,21,22,23,24,7]
 cap,short,lo,hi,wrong,right,simple=a['bounds'].T
 ap=a['metrics'].astype(float);hits=np.rint(200*ap[:,ids,3]);assert np.isfinite(ap).all()
 assert ((lo[:,None]<=hits)&(hits<=hi[:,None])).all()
 assert (ap[:,ids,0].max(1)<=cap+1e-6).all() and (ap[:,ids,2].max(1)<=short+1e-6).all()
 W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000);ref=ap[:,17,2*i-2]*100
 def stats(v):
  t=np.bincount(y,weights=v);loo=(t.sum()-t)/(n-c)
  return [v.mean(),*np.quantile((W@t)/(W@c),[.025,.975]),loo.min(),loo.max(),(loo<80).sum(),(v<80).sum()]
 for tag,x in [('APall',cap),('AP200',short),('best10',ap[:,ids,2*i-2].max(1)),('simple',simple)]:
  rec=[i,tag,*stats(100*x)];rows.append(rec);print(i,tag,np.round(rec[2:],4))
 for l,name in enumerate(a['check']['names']):
  I=y==l;classes.append([i,name,I.sum(),ref[I].mean(),cap[I].mean()*100,short[I].mean()*100,int(wrong[I].sum()),int(right[I].sum())])
 for j,tag in enumerate(a['modes']):
  x=100*ap[:,j,2*i-2];delta=x-ref;means.append([i,tag,*ap[:,j].mean(0)*100]);t=np.bincount(y,weights=delta)
  diffs.append([i,tag,*stats(delta)[:5],(t>0).sum()])
  if j in ids:print(i,tag,np.round([x.mean(),*diffs[-1][2:]],4))
for data,name,keys in [(rows,'ceiling','metric mean lo95 hi95 loo_min loo_max loo_under80 under80'),(classes,'classes','name n ref all_cap short_cap forced_wrong forced_right'),(diffs,'vs_sr','mode delta lo95 hi95 loo_min loo_max wins'),(means,'summary','mode APall P100 AP200 P200')]:
 with (d/(name+'.csv')).open('w',newline='') as f:
  w=csv.writer(f);w.writerow(['split']+keys.split());w.writerows(data)
