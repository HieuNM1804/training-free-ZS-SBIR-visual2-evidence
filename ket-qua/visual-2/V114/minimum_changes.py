from pathlib import Path
import numpy as np,json,hashlib,csv,math
d=Path(__file__).resolve().parent;rows=[]
for i,n in [(1,14179),(2,12694)]:
 f=d/f'full1/split{i}/{n:05}.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as a:
  x=a['bounds'][:,i-1];label=a['label']
 assert np.all((x>=0)&(x<=1))
 for k in [-1,*np.unique(label)]:
  v=x[label!=k];m=len(v);target=.8*m;gain=np.sort(1-v)[::-1];base=math.fsum(v)
  count=int(np.searchsorted(np.r_[0.,np.cumsum(gain)],target-base))
  def relaxed(j):return 100*(j+math.fsum(np.partition(v,j)[j:]))/m
  assert relaxed(count)>=80 and (count==0 or relaxed(count-1)<80)
  rows.append([i,k,m,100*base/m,count,relaxed(count-1) if count else None,relaxed(count)])
  if k==-1:print(rows[-1])
 print(i,'leave range',min(t[4] for t in rows if t[0]==i and t[1]!=-1),max(t[4] for t in rows if t[0]==i and t[1]!=-1))
with (d/'minimum_changes.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split excluded_class n cap min_queries relaxed_before relaxed_after'.split());w.writerows(rows)
