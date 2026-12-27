import numpy as np,json,csv,hashlib
from pathlib import Path as P
root=P(__file__).resolve().parent;out=[];old=[0,1,2,3,4,5,6,12,2,3,21,11,22,17,18]
def load(f):
 g=max(f.glob('*.npz'));assert hashlib.sha256(g.read_bytes()).hexdigest()==json.loads(g.with_suffix('.json').read_bytes())['sha'];return dict(np.load(g))
for i in [1,2]:
 z,x,t=[load(root.parent/q/f'split{i}') for q in ['V038/replay1','V037/pilot1','V022/full1']];ix=z['index'];y=z['label'];c=len(set(y));w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000);b=lambda v:np.bincount(y,v,minlength=c)
 np.testing.assert_array_equal(z['base_sha'],x['score_sha']);np.testing.assert_array_equal(z['old_sha'],t['score_sha'][ix]);g=np.unpackbits(z['packed'],axis=2).astype(bool);np.testing.assert_array_equal(g.sum(2),z['hits']);idx=np.arange(len(ix));src=g[idx,:,z['src']];np.testing.assert_array_equal(src,z['source'][:,:,0]<=200);g[idx,:,z['src']]=False;u=g[:,old].any(1);s=t['src'];h=t['metrics'][:,:,2*i-2].max(1)<.5;hard=(2*(np.bincount(s,h)[s]-h)>np.bincount(s)[s]-1)[ix]
 names=json.loads((root/f'replay1/split{i}/check.json').read_bytes())['names']
 assert len(names)==c and np.all(np.bincount(y)==12)
 fresh=g[:,[7,13,14,15,16]]&~u[:,None];a=fresh[:,0];new=a.sum(1);counts=b(new);challenge=b((a&~fresh[:,1:].any(1)).sum(1));active=b(new>0);gain=b((g[:,7]&~g[:,12]).sum(1)-(g[:,12]&~g[:,7]).sum(1));neg=b(fresh[:,1].sum(1));newid=a.any(0).sum()
 l=np.argsort(-counts);newfrac=counts[l[:3]].sum()/counts.sum();corr=np.corrcoef(counts,gain)[0,1]
 assert np.all(counts>0);print('top 3',i,[names[j] for j in l[:3]],newfrac)
 delta=z['metrics'][:,:,2*i-2].astype('d')*100
 for omit in [0,3]:
  keep=np.sort(l[omit:]);num=b((g[:,7]&~g[:,12]).sum(1))[keep];den=num.sum();ww=np.random.default_rng(42).multinomial(len(keep),[1/len(keep)]*len(keep),10000)
  def ratio(t,k):return np.quantile(t/k,[.025,.975])
  ci=ratio(100*(ww@counts[keep]),ww@num)
  for j in (12,17,18):
   diff=b(delta[:,7]-delta[:,j])[keep]/12;vals=ww@diff/len(keep);jack=(diff.sum()-diff)/(len(keep)-1)
   o=[i,omit,z['modes'][j],den,counts[keep].sum(),100*counts[keep].sum()/den,*ci,gain[keep].sum(),diff.mean(),*np.quantile(vals,[.025,.975]),(diff>0).sum(),jack.min(),jack.max()];out.append(o);print(i,omit,o[2],*np.round(o[3:],3))
with (root/'sensitivity.csv').open('w',encoding='utf-8-sig',newline='') as f:
 o=csv.writer(f);o.writerow('split omit_largest ref entered_vs_v016 unseen pct pct_lo pct_hi net_vs_v016 delta lo hi wins min_loo max_loo'.split());o.writerows(out)
