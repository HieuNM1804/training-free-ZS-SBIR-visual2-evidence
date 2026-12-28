from pathlib import Path
import numpy as np,hashlib,json,csv
d=Path(__file__).resolve().parent
rows=[]
for i,n in [(1,300),(2,252)]:
 f=d/f'pilot1/split{i}/{n:05}.npz';assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  y=z['label'];g=z['photo_labels'];v=z['positive_ranks'].astype(int);src=z['src'];k=len(set(y));assert (np.bincount(y)==12).all() and len(set(src))==n
  assert list(z['modes'][[17,7,2,5,1,18,8,20]])==['QprojSR','B','Qproj','SR','FP','QprojSham','Q','Opposite']
  sel=np.unpackbits(z['chosen'],axis=-1,count=len(g))
  fp=~sel[:,1].astype(bool);sr=~sel[:,0].astype(bool)
  assert not np.any(fp.any(0)&sr.any(0)) and np.all(fp.any(0)|sr.any(0))
  use=fp.any(0);print(i,'selected FP',use.sum(),len(g))
  np.testing.assert_array_equal(z['metrics'][:,7],z['metrics'][:,9])
  top=z['top_ids'];assert (top.shape==(n,8,200)) and list(z['modes'][[7,17]])==['B','QprojSR']
  I=np.arange(n)[:,None];old=np.zeros((n,len(g)),bool);new=old.copy();old[I,top[:,2]]=1;new[I,top[:,1]]=1
  assert (old.sum(1)==200).all() and (new.sum(1)==200).all()
  right=y[:,None]==g;eligible=np.ones_like(right);eligible[np.arange(n),src]=False
  assert (~eligible).sum()==n and right[~eligible].all()
  with (f.parent/"moves.csv").open(encoding="utf-8-sig") as q:
   ref,=[l for l in csv.DictReader(q) if l["old"]=="QprojSR" and l["new"]=="B"]
  W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
  for name,choice in [('all',np.ones(len(g),bool)),('FP',use),('SR',~use)]:
   for group,m in [('correct',eligible&right),('incorrect',~right),('source',~eligible)]:
    enter=(m&choice&new&~old).sum(1);leave=(m&choice&old&~new).sum(1)
    if name=="all" and group!="incorrect":
     tag="other" if group=="correct" else "source"
     assert (enter.sum(),leave.sum())==(int(ref[tag+"_in"]),int(ref[tag+"_out"]))
    x=(enter-leave);a=np.bincount(y,weights=x)/12;loo=(a.sum()-a)/(k-1)
    row=[i,name,group,choice.sum(),enter.sum(),leave.sum(),x.mean(),*np.quantile(W@a/k,[.025,.975]),(a>0).sum(),loo.min(),loo.max()]
    print(*row[:6],np.round(row[6:],4));rows.append(row)
  both=np.zeros(len(g),bool);other=new&~old&eligible
  both[:]=np.any(other&right,axis=0)&np.any(other&~right,axis=0)
  print('Entrants also newly incorrect',((other&right)&both).sum(),(other&right).sum(),both.sum())
with (d/'entrants.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split path group photos enter exit net_each lo95 hi95 wins leave_min leave_max'.split());w.writerows(rows)
