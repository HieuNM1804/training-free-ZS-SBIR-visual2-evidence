from pathlib import Path as P
import numpy as np,json,csv,hashlib
r=P(__file__).resolve().parent
rows=[];results=[]
def load(p):
 f=max(p.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];return np.load(f,allow_pickle=False)
for i in (1,2):
 q='pilot1/split'+str(i);z=load(r/q);ref=load(r.parent/'V062'/q)
 for k in ['path','index','src','label']:np.testing.assert_array_equal(z[k],ref[k])
 for k in [0,1,12,17,18]:np.testing.assert_array_equal(z['metrics'][:,k],ref['metrics'][:,k])
 prev=load(r.parent/'V064'/q)
 np.testing.assert_array_equal(z['top_ids'][:,[0,2]],prev['top_ids'][:,[0,2]])
 y=z['label'];src=z['src'];g=z['photo_labels']; c=len(set(y));t=z['top_ids'];n=len(y);assert (z['peak']>0).all()
 assert (z['factor']>=0).all() and z['factor'].max()<1.00001
 masks=np.zeros((3,n,len(g)),bool)
 for j,k in enumerate([12,7,17]):
  masks[j,np.arange(n)[:,None],t[:,j]]=True
  assert np.all(masks[j].sum(1)==200)
  np.testing.assert_array_equal((g[t[:,j]]==y[:,None]).sum(1),z['hits'][:,k])
 old,b,strong=masks;pos=y[:,None]==g[None,:];elig=pos.copy();elig[np.arange(n),src]=False
 new=b&~old;wrong=(new&~pos).any(0);adds=new&elig;kept=b&old&elig
 mat=[]
 for l in range(c):
  row=[i,l];rates=[]
  for mask in (adds,kept):
   m=mask[y==l];den=m.sum();num=(m&wrong).sum();row.extend([den,num,int(m.any(0).sum())]);rates.append(100*num/den if den else np.nan)
  rows.append(row+rates);mat.append(rates)
 a=np.array(mat);a=a[np.isfinite(a).all(1)];v=a[:,0]-a[:,1];w=np.random.default_rng(42).multinomial(len(v),[1/len(v)]*len(v),10000)/len(v)
 results.append([i,len(v),adds.sum(),adds.any(0).sum(),(adds&wrong).sum(),*a.mean(0),v.mean(),*np.quantile(w@v,[.025,.975]),sum(v>0)])
 print(i,results[-1]);print('deep moves',z['vs_strong'][:,0].sum(0)[:,:,0])

for name,fields,records in [('recurrence.csv','split classes entered unique_photos entered_elsewhere pct_entered pct_kept delta lo hi wins',results),('per_class.csv','split label entered entered_elsewhere unique_entered kept kept_elsewhere unique_kept pct_entered pct_kept',rows)]:
 with (r/name).open('w',newline='',encoding='utf-8-sig') as dest:
  writer=csv.writer(dest);writer.writerow(fields.split());writer.writerows(records)
