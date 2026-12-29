from pathlib import Path
import numpy as np,hashlib,json,csv
d=Path(__file__).resolve().parent
rows=[];detail=[]
for i,n in [(1,300),(2,252)]:
 f=d/f'pilot1/split{i}/{n:05}.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  y=z['label'];g=z['photo_labels'];ids=z['top_ids'];m=z['modes'];hits=z['hits'];src=z['src']
 c=np.bincount(y);k=len(c);assert (c==12).all() and len(set(src))==n
 W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
 for a,b in enumerate([12,7,17,13,14,1,19,15]):
  x=ids[:,a];assert np.all(np.diff(np.sort(x.astype(int),1),axis=1)>0)
  np.testing.assert_array_equal((g[x]==y[:,None]).sum(1),hits[:,b])
  q=np.zeros((n,len(g)),np.float32);q[np.arange(n)[:,None],x]=1
  o=q@q.T;assert (o.diagonal()==200).all();np.fill_diagonal(o,0)
  same=y[:,None]==y;v=(o*same).sum(1)/11;u=(o*~same).sum(1)/(n-12)
  count=q.sum(0);top=np.sort(count)[-200:].sum()/n
  for tag,t in [('within',v),('across',u),('gap',v-u)]:
   by=np.bincount(y,weights=t)/12;loo=(by.sum()-by)/(k-1)
   row=[i,m[b],tag,t.mean(),*np.quantile(W@by/k,[.025,.975]),loo.min(),loo.max()];rows.append(row)
  detail.append([i,m[b],(count>0).sum(),top,count.max(),u.mean(),v.mean()]);print(i,m[b],np.round(detail[-1][2:],4))
for file,tab,head in [('overlap',rows,'split mode statistic mean lo95 hi95 min_leave max_leave'),('coverage',detail,'split mode unique mean_in_popular200 max_queries across within')]:
 with (d/(file+'.csv')).open('w',newline='') as f:
  w=csv.writer(f);w.writerow(head.split());w.writerows(tab)
