from pathlib import Path
import hashlib,json,csv,numpy as np

def effects(x):
    a,b,c,f=x.T
    return {'direction':(b-a+f-c)/2,'radius':(c-a+f-b)/2,'interaction':f-b-c+a,'direction_minus_radius':b-c,'half_recovery':b-(a+f)/2,'direction_minus_full':b-f}

def measure(i,y,x):
    counts=np.bincount(y);k=len(counts);assert np.all(counts==12) and k==[25,21][i-1]
    W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
    for name,v in effects(x).items():
        t=np.bincount(y,weights=v);loo=(t.sum()-t)/(len(y)-counts)
        yield [i,name,v.mean(),*np.quantile((W@t)/(W@counts),[.025,.975]),int((t>0).sum()),loo.min(),loo.max()]

def load(j,i,n):
    f=Path(__file__).resolve().parent.parent/f'V{j}/pilot1/split{i}/{n:05}.npz'
    assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
    with np.load(f,allow_pickle=False) as z:return dict(z)

if __name__=='__main__':
    rows=[]
    for i,n in [(1,300),(2,252)]:
        a=load(116,i,n);b=load(115,i,n)
        for key in ('index','label','path','src','photo_labels','sample'):np.testing.assert_array_equal(a[key],b[key])
        ids=[17,7,19,26];assert list(a['modes'][ids])==['QprojSR','B','Radius','Full']
        for key in ('metrics','hits','margins','source'):
            np.testing.assert_array_equal(a[key][:,[17,26]],b[key][:,[17,7]])
        rows.extend(measure(i,a['label'],100*a['metrics'][:,ids,2*i-2].astype(float)))
    with Path(__file__).with_suffix('.csv').open('x',newline='') as out:
        w=csv.writer(out);w.writerow('split effect mean lo95 hi95 wins min_leave max_leave'.split());w.writerows(rows)
