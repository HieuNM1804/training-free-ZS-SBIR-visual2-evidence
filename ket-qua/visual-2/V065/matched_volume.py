from pathlib import Path as P
import numpy as np,csv,json,hashlib
p=P(__file__).resolve().parent
rows=[];summ=[]
for i in (1,2):
 data=[]
 for folder in [p.parent/'V064',p]:
  f=max((folder/f'pilot1/split{i}').glob('*.npz'))
  assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  data.append(np.load(f,allow_pickle=False))
 z=data[0];y=z['label'];g=z['photo_labels'];c=len(set(y));n=len(y)
 for key in ('index','label','photo_labels','src'):np.testing.assert_array_equal(z[key],data[1][key])
 np.testing.assert_array_equal(z['top_ids'][:,0],data[1]['top_ids'][:,0]);idx=np.arange(n)
 good=y[:,None]==g;elig=good.copy();elig[idx,z['src']]=False
 def groups(z):
  old,b=np.zeros((2,n,len(g)),bool)
  for m,k in [(old,0),(b,1)]:m[idx[:,None],z['top_ids'][:,k]]=True
  new=b&~old
  return [new&~good,new&elig,b&old&elig]
 tables=[groups(a) for a in data];counts=np.array([[m.sum(1) for m in arm] for arm in tables]);target=counts.min(0)
 for h,arm in enumerate(tables):
  keep=target/np.maximum(1,counts[h]);assert np.allclose(keep*counts[h],target)
  prob=1-np.prod(1-arm[0]*keep[0,:,None],axis=0)
  rates=[]
  for k in [1,2]:
   num=np.bincount(y,weights=(arm[k]@prob)*keep[k]);den=np.bincount(y,weights=target[k]);rates.append(100*num/np.where(den>0,den,np.nan))
  if h==0:a=np.array(rates).T
  else:b=np.array(rates).T
 v=(b[:,0]-b[:,1])-(a[:,0]-a[:,1]);valid=np.isfinite(v);v=v[valid];k=len(v)
 w=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)/k
 summ.append([i,k,*target.sum(1),*a[valid].mean(0),*b[valid].mean(0),v.mean(),*np.quantile(w@v,[.025,.975])]);print(summ[-1])
 for j in range(c):rows.append([i,j,*a[j],*b[j]])

for name,fields,records in [('matched_volume.csv','split classes negatives entered kept v062_enter v062_keep v065_enter v065_keep delta lo hi',summ),('matched_classes.csv','split label v062_enter v062_keep v065_enter v065_keep',rows)]:
 with (p/name).open('w',newline='',encoding='utf-8-sig') as out:
  writer=csv.writer(out);writer.writerow(fields.split());writer.writerows(records)
