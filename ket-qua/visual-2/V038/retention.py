import numpy as np,json,csv,hashlib
from pathlib import Path as P
root=P(__file__).resolve().parent;out=[];old=[0,1,2,3,4,5,6,12,2,3,21,11,22,17,18]
def load(f):
 g=max(f.glob('*.npz'));assert hashlib.sha256(g.read_bytes()).hexdigest()==json.loads(g.with_suffix('.json').read_bytes())['sha'];return dict(np.load(g))
for i in [1,2]:
 z,x,t=[load(root.parent/q/f'split{i}') for q in ['V038/replay1','V037/pilot1','V022/full1']];ix=z['index'];y=z['label'];c=len(set(y));w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000);b=lambda v:np.bincount(y,v,minlength=c)
 np.testing.assert_array_equal(z['base_sha'],x['score_sha']);np.testing.assert_array_equal(z['old_sha'],t['score_sha'][ix]);g=np.unpackbits(z['packed'],axis=2).astype(bool);np.testing.assert_array_equal(g.sum(2),z['hits']);idx=np.arange(len(ix));src=g[idx,:,z['src']];np.testing.assert_array_equal(src,z['source'][:,:,0]<=200);g[idx,:,z['src']]=False;u=g[:,old].any(1);s=t['src'];h=t['metrics'][:,:,2*i-2].max(1)<.5;hard=(2*(np.bincount(s,h)[s]-h)>np.bincount(s)[s]-1)[ix]
 assert np.array_equal(g[:,old[2]],g[:,old[8]]) and np.array_equal(g[:,old[3]],g[:,old[9]])
 for panel,ids in [('all15',old),('distinct13',sorted(set(old))),('withoutV016',sorted(set(old)-{12}))]:
  votes=g[:,ids].sum(1);major=votes>len(ids)/2
  for k in [7,13,14,15,16]:
   leave=g[:,12]&~g[:,k];enter=g[:,k]&~g[:,12];shared=(leave&major).sum(1);total=leave.sum(1);lost=b(shared);den=b(total);ci=np.quantile(100*(w@lost)/(w@den),[.025,.975]);n=(enter&~u).sum(1);diff=b(n-shared);scale=b(np.ones(len(y)));lo,hi=np.quantile(w@diff/(w@scale),[.025,.975]);row=[i,panel,z['modes'][k],len(y),total.sum(),shared.sum(),100*lost.sum()/den.sum(),*ci,(leave&(votes==len(ids))).sum(),n.sum(),diff.sum()/len(y),lo,hi,(diff>0).sum()];out.append(row)
   if k==7 or panel=='all15':print(*row[:3],*np.round(row[3:],3))
with (root/'retention.csv').open('w',encoding='utf-8-sig',newline='') as f:
 o=csv.writer(f);o.writerow('split panel method n exits majority_lost pct lo hi unanimous_lost new_vs15 new_minus_majority_per_sketch delta_lo delta_hi positive_classes'.split());o.writerows(out)
