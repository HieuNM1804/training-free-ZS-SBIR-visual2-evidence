from submit import *
import csv,numpy as np
p=d/sys.argv[1]
def read(f):return json.loads(f.read_bytes())
assert sha((p/'code.tgz').read_bytes())==read(p/'launch.json')['sha']
assert sha((p/'results.zip').read_bytes())==(p/'receipt.sha256').read_text().split()[0]
for i in (1,2):
 r=p/f'split{i}'; ck=read(r/'check.json'); idx=read(r/'index.json'); proof=read(r/'proof/result.json'); print(i,proof,idx['rgb'],idx['ready'],read(r/'done.json')['seconds']);assert proof['passed']
 f=max(r.glob('*.npz'));assert sha(f.read_bytes())==read(f.with_suffix('.json'))['sha'];z=dict(np.load(f)); y=z['label'];C=len(ck['names']);n=len(y);M=list(z['modes']);a=z['metrics'].astype('d')*100
 assert z['index'].tolist()==ck['selected'] and len(set(z['path']))==n==12*C and (np.bincount(y)==12).all()
 np.testing.assert_allclose(a.mean(0),np.array(read(r/'done.json')['mean'])*100,atol=0.00004)
 mat=np.array([a[y==k].mean(0) for k in range(C)]);v=mat[:,:,0 if i==1 else 2]; boot=np.random.default_rng(42).multinomial(C,[1/C]*C,size=10000)/C
 def report(x):return [x.mean(),*np.quantile(boot@x,[.025,.975]),int((x>0).sum()),((x.sum()-x)/(C-1)).min(),((x.sum()-x)/(C-1)).max()]
 for name,b,labels in [('class',mat,ck['names']),('query',a,z['path'])]:
  with (r/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as s:
   w=csv.writer(s);w.writerow([name,'mode',*idx['fields']]);w.writerows([lab,M[j],*row] for lab,rows in zip(labels,b) for j,row in enumerate(rows))
 with (r/'effects.csv').open('w',newline='') as s:
  w=csv.writer(s); w.writerow(['mode','ref','delta','lo','hi','wins','loo_min','loo_max']);w.writerows([fn,ref,*report(v[:,j]-v[:,k])] for j,fn in enumerate(M) for k,ref in enumerate(M))
 for j,fn in enumerate(M):print(fn,*np.round(a[:,j].mean(0),4),'B-ref',np.round(report(v[:,7]-v[:,j]),4),'late,source@10',np.round([z['late'][:,j].mean()*100,z['source'][:,j,9].mean()*100],3))
