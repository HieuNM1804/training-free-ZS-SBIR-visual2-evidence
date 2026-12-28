"""Fixed top list, delete source and advance rank 201. Never use source at inference."""
import numpy as np,hashlib,json,csv
from pathlib import Path as P
r=P(__file__).resolve().parent

def interval(a,k,maybe,cut=200):
    # No rank assumption. The loss at later hit number i is at most 1/(4*i-2).
    harm=np.r_[0.,0.,np.cumsum(1/(4*np.arange(2,cut+1)-2))]
    a0=np.maximum(0,a-1.1e-6);a1=np.minimum(1,a+1.1e-6)
    lo=np.maximum(0,k*a0-1-harm[k]);hi=np.maximum(0,k*a1-1/cut)
    def replace(u):return (u+k/cut)/np.maximum(k,1)
    def empty(u):return np.where(k<=1,0,u/np.maximum(k-1,1))
    return (np.where(maybe,np.minimum.reduce((a0,empty(lo),replace(lo))),a0),np.where(maybe,np.minimum(1,np.maximum.reduce((a1,empty(hi),replace(hi)))),a1))

def test():
    for cut in range(1,11):
        h=(np.arange(2**(cut+1))[:,None]>>np.arange(cut+1))&1
        ap=lambda m:(m.cumsum(1)*m/np.arange(1,cut+1)).sum(1)/np.maximum(1,m.sum(1))
        old=h[:,:cut];k=old.sum(1);a=ap(old)
        for t in range(cut+1):
            sel=h[:,t]>0;v=ap(np.delete(h[sel],t,axis=1))
            l,u=interval(a[sel],k[sel],t<cut,cut)
            assert ((l<=v)&(v<=u)).all()
    print('All binary lists through cutoff 10 passed')

def audit():
    rows=[]
    for i in (1,2):
        p=max((r/'full2'/f'split{i}').glob('*.npz'))
        assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
        with np.load(p,allow_pickle=False) as z:
            y=z['label'];m=list(z['modes']);x=z['metrics'].astype(float);edges=z['edges'];v=z['move']
            assert len(y)==(14179,12694)[i-1]
            n=np.bincount(y);c=len(n);assert n.min()>0
            w=np.random.default_rng(42).multinomial(c,[1/c]*c,size=10000)*n
            w=w/w.sum(1,keepdims=True)
            k=np.rint(200*x[:,:,3]).astype(int);np.testing.assert_allclose(k,200*x[:,:,3],atol=1e-4,rtol=0)
            # A saved transition proves membership and nonmembership for its two endpoints.
            # Propagate differences through the graph even if topk(200) and topk(n) break ties differently.
            allowed=k>0
            for _ in range(len(edges)+1):
                for j,(a,b) in enumerate(edges):
                    gain=v[:,j,4].astype(bool);loss=v[:,j,5].astype(bool)
                    assert not (gain&loss).any()
                    both=allowed[:,a]&allowed[:,b]&~gain&~loss
                    allowed[:,a]=gain|both;allowed[:,b]=loss|both
            for j,(a,b) in enumerate(edges):
                np.testing.assert_array_equal(allowed[:,a].astype(int)-allowed[:,b],v[:,j,4]-v[:,j,5])
            for rule,maybe in [('agnostic',k>0),('moves',allowed)]:
                l,u=interval(x[:,:,2],k,maybe)
                assert (l<=u).all()
                for a,b in [('FP','NP'),('FP','AR'),('QprojSR','FP')]:
                    A=m.index(a);B=m.index(b)
                    for bound,d in [('lower',l[:,A]-u[:,B]),('upper',u[:,A]-l[:,B])]:
                        d=d*100;t=np.bincount(y,weights=d);leave=(t.sum()-t)/(len(y)-n)
                        row=[i,rule,a,b,bound,d.mean(),*np.quantile(w@(t/n),[.025,.975]),(t>0).sum(),leave.min(),leave.max()];rows.append(row)
                        if b=='NP' or rule=='moves':print(*row[:5],*np.round(row[5:],5))
    with (r/'drop_source.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow('split rule new old endpoint mean lo95 hi95 positive min_leave max_leave'.split());w.writerows(rows)
if __name__=='__main__':test();audit()
