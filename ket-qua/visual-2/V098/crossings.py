from pathlib import Path
import numpy as np,hashlib,json,csv
r=Path(__file__).resolve().parents[1];out=[]
for split,n in [(1,300),(2,252)]:
 for run in (97,98):
  f=r/f'V{run:03}/pilot1/split{split}/{n:05}.npz'
  assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  with np.load(f,allow_pickle=False) as z:
   y=z['label'];a=z['metrics'].astype(float);v=z['vs_strong'];m=z['modes']
   assert m[7]=='B' and m[17]=='QprojSR'
   C=np.bincount(y);k=len(C);W=np.random.default_rng(42).multinomial(k,[1/k]*k,10000)
   np.testing.assert_allclose(v[...,3].sum((1,2,3)),a[:,7,0]-a[:,17,0],atol=1e-6)
   assert (v[:,1,:,:,0].sum((1,2))==1).all()
   for kind in (0,1):
    for h,cut in enumerate([200,1000],1):
     x=v[:,kind,h:,:h,:].sum((1,2));b=v[:,kind,:h,h:,:].sum((1,2))
     net=x[:,0]-b[:,0];ap=100*(x[:,3]+b[:,3]);t=np.bincount(y,weights=net);u=np.bincount(y,weights=ap)
     ci=lambda s:np.quantile((W@s)/(W@C),[.025,.975]);l=(t.sum()-t)/(n-C)
     out.append([split,run,kind,cut,int(x[:,0].sum()),int(b[:,0].sum()),net.mean(),*ci(t),int((t>0).sum()),l.min(),l.max(),ap.mean(),*ci(u)])
     print(out[-1][:6],np.round(out[-1][6:],4))
with (r/'V098/crossings.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split run source cutoff enter exit net_each lo95 hi95 wins leave_min leave_max ap_all lo_ap hi_ap'.split());w.writerows(out)
