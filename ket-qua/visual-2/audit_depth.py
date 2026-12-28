from pathlib import Path as P
import numpy as np,hashlib,json,csv
r=P(__file__).resolve().parent
rows=[];tests=[];cross=[]
for i in [1,2]:
 for run in range(58,63):
  d=r/f'V{run:03}/pilot1';p=d/f'split{i}';f=max(p.glob('*.npz'))
  assert hashlib.sha256((d/'results.zip').read_bytes()).hexdigest()==(d/'receipt.sha256').read_text().split()[0]
  assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  z=np.load(f);a=z['metrics'].astype(float)*100; y=z['label']; c=len(set(y)); n=len(y);assert n==12*c
  if run==58: ids=z['index'];ref=a[:,17];samples=z['sample']
  np.testing.assert_array_equal(z['index'],ids);np.testing.assert_array_equal(ref,a[:,17]);np.testing.assert_array_equal(z['sample'],samples)
  w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000)/c
  def stat(delta):
   x=np.bincount(y,weights=delta)/12
   return [x.mean(),*np.quantile(w@x,[.025,.975]),int((x>0).sum()),(x.sum()-x.max())/(c-1),(x.sum()-x.min())/(c-1)]
  b=7; j=17; h=z['hits'].astype(int);ap=a[:,:,2]; d200=ap[:,b]-ap[:,j]; dh=h[:,b]-h[:,j]; arr=z['vs_strong'][:,0].sum(0); k=2*i-2
  if run==58:deep=arr[2,:,0].sum()
  assert int(arr[2,:,0].sum())==deep
  src=(z['source'][:,:,0]<=200).astype(int); net=dh-(src[:,b]-src[:,j]); m=z['vs_strong'][:,0,:,:,0]
  np.testing.assert_array_equal(m[:,:,0].sum(1)-m[:,0,:].sum(1),net)
  for label,mask in [('more',dh>0),('equal',dh==0),('less',dh<0)]:
   rows.append([run,i,label,int(mask.sum()),int(dh[mask].sum()),d200[mask].sum()/n,int(((d200>0)&mask).sum())])
  for metric,k in [('APall',0),('AP200',2),('P200',3)]:
   tests.append([run,i,metric,a[:,b,k].mean(),a[:,j,k].mean(),*stat(a[:,b,k]-a[:,j,k])])
  cross.append([run,i,int(deep),int(arr[2,0,0]),int(arr[0,2,0]),int(net.sum()),int(dh.sum())])
  if run==62:print(rows[-3:],tests[-3:])
for name,fields,records in [('depth_hits','run split hits_change queries delta_hits contribution_ap200 wins_ap200',rows),('depth_metrics','run split metric value baseline delta lo hi wins loo_lo loo_hi',tests),('depth_moves','run split deep up down delta_other delta_all',cross)]:
 with (r/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as out:
  c=csv.writer(out);c.writerow(fields.split());c.writerows(records)
print(cross)
