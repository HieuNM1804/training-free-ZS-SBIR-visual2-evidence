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
 print('split',i,'classes with new, more than Null, net positive',sum(counts>0),sum(counts>neg),sum(gain>0),'queries',active.sum(),'unique photos',newid,'top3',newfrac,'only B',challenge.sum(),'per-class cor',corr)
 print([(names[j],int(counts[j]),int(neg[j]),int(gain[j])) for j in l[:5]])
 assert int(counts.sum())==[774,655][i-1] and int(gain.sum())==[13,396][i-1]
 for j in l:out.append([i,names[j],int(active[j]),int(counts[j]),int(neg[j]),int(challenge[j]),int(gain[j])])
with (root/'by_class.csv').open('w',encoding='utf-8-sig',newline='') as f:
 o=csv.writer(f);o.writerow('split name n_query_with_new new_B new_Null only_B net_B_vs_V016'.split());o.writerows(out)
