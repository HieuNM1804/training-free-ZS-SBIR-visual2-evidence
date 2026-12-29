from pathlib import Path
import json,numpy as np,hashlib,csv,math
root=Path(__file__).resolve().parent

def load(path):
 f=root.parent/path
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as data:return dict(data),json.loads((f.parent/'check.json').read_bytes())

def penalty(R,lam):
 j=np.arange(1,R+1);q=np.maximum(0,np.floor(np.sqrt(j/(R*lam))-j)).astype(int)
 val=lambda k:k/((j+k)*R)-lam*k
 k=q+(val(q+1)>val(q))
 return math.fsum(val(k)),int(k.sum())

def bound(values,R):
 counts=np.bincount(R);need=.8*len(values)-math.fsum(values)
 if need<=0:return 0,0,0,0
 def dual(lam):
  slack=0.;cost=0
  for a in np.flatnonzero(counts):
   val,t=penalty(int(a),lam);slack+=counts[a]*val;cost+=counts[a]*t
  return (need-slack)/lam,cost,slack
 low,high=1e-10,1.
 for _ in range(64):
  mid=(low+high)/2;v,c,_=dual(mid)
  if v<c:low=mid
  else:high=mid
 floor,_,slack=dual(high)
 return int(math.ceil(floor-1e-5)),high,slack,need

if __name__=='__main__':
 a,ca=load('V114/full1/split1/14179.npz');b,cb=load('V113/pilot1/split1/00300.npz')
 assert ca['ids_sha']==cb['ids_sha'] and ca['names']==cb['names']
 y=a['label'];R=np.bincount(b['photo_labels'])[y];u=a['bounds'][:,6];rows=[]
 for k in [-1,*np.unique(y)]:
  mask=y!=k;ans=bound(u[mask],R[mask]);rows.append([k,mask.sum(),u[mask].mean()*100,*ans])
 print(rows[0],min(t[3] for t in rows[1:]),max(t[3] for t in rows[1:]),int(a['bounds'][:,4].sum()))
 with (root/'pair_floor.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow('exclude n simple_cap lower_bound lambda slack need'.split());w.writerows(rows)
