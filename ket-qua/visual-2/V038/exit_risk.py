import numpy as np,json,csv,hashlib
from pathlib import Path as P
root=P(__file__).resolve().parent;out=[];old=[0,1,2,3,4,5,6,12,2,3,21,11,22,17,18]
def load(f):
 g=max(f.glob('*.npz'));assert hashlib.sha256(g.read_bytes()).hexdigest()==json.loads(g.with_suffix('.json').read_bytes())['sha'];return dict(np.load(g))
for i in [1,2]:
 z,x,t=[load(root.parent/q/f'split{i}') for q in ['V038/replay1','V037/pilot1','V022/full1']];ix=z['index'];y=z['label'];c=len(set(y));w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000);b=lambda v:np.bincount(y,v,minlength=c)
 np.testing.assert_array_equal(z['base_sha'],x['score_sha']);np.testing.assert_array_equal(z['old_sha'],t['score_sha'][ix]);g=np.unpackbits(z['packed'],axis=2).astype(bool);np.testing.assert_array_equal(g.sum(2),z['hits']);idx=np.arange(len(ix));src=g[idx,:,z['src']];np.testing.assert_array_equal(src,z['source'][:,:,0]<=200);g[idx,:,z['src']]=False;u=g[:,old].any(1);s=t['src'];h=t['metrics'][:,:,2*i-2].max(1)<.5;hard=(2*(np.bincount(s,h)[s]-h)>np.bincount(s)[s]-1)[ix]
 panel=sorted(set(old)-{12});assert len(panel)==12
 agree=g[:,panel].sum(1)>6
 total=np.stack([(g[:,12]&agree).sum(1),(g[:,12]&~agree).sum(1)],1);assert (total.sum(1)==z['hits'][:,12]-src[:,12]).all()
 for k in [7,13,14,15,16]:
  gone=g[:,12]&~g[:,k];lost=np.stack([(gone&agree).sum(1),(gone&~agree).sum(1)],1);assert (lost<=total).all()
  def sums(x):return np.stack([b(x[:,j]) for j in [0,1]],1)
  den=sums(total);num=sums(lost);boot=100*(w@num)/(w@den);risk=100*num.sum(0)/den.sum(0);diff=boot[:,1]-boot[:,0]
  paired=total.min(1)>0;val=100*(lost[paired]/total[paired]);net=val[:,1]-val[:,0];cnt=b(paired);v=np.bincount(y[paired],weights=net,minlength=c);ok=w@cnt>0
  row=[i,z['modes'][k],*den.sum(0),*num.sum(0),*risk,risk[1]-risk[0],*np.quantile(diff,[.025,.975]),paired.sum(),net.mean(),*np.quantile((w[ok]@v)/(w[ok]@cnt),[.025,.975])];out.append(row);print(i,row[1],*np.round(row[2:],3))
with (root/'exit_risk.csv').open('w',encoding='utf-8-sig',newline='') as f:
 o=csv.writer(f);o.writerow('split mode high low exits_high exits_low pct_high pct_low delta lo hi common_queries mean_paired paired_lo paired_hi'.split());o.writerows(out)
