from pathlib import Path as P
import numpy as np,csv,hashlib,json
root=P(__file__).resolve().parent;rows=[]
for i in [1,2]:
 d=root/f'pilot1/split{i}';f=max(d.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 z=dict(np.load(f,allow_pickle=False));y=z['label'];m=z['metrics'].astype('d')*100;h=z['hits'].astype(int);C=len(set(y))
 w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000);den=w@np.bincount(y);rank=z['source'][:,:,0];src=(rank<=200).astype(int);assert (rank>=1).all() and (rank==rank.astype(int)).all()
 np.testing.assert_allclose(h,m[:,:,3]*2,atol=1e-5);np.testing.assert_allclose(m[:,:,0]+100*z['loss'],100,atol=1.e-4)
 back=z['late']*100;front=100-m[:,:,0]-back
 for a,b in [(12,7),(12,13),(12,15),(12,16),(12,21),(13,7),(0,7),(13,14),(14,7),(7,15),(15,12)]:
  cmp=str(z['modes'][b])+' vs '+str(z['modes'][a]);k=list(map(tuple,z['comps'])).index((a,b));ch=z['top_delta'][:,k]
  np.testing.assert_array_equal(h[:,b]-h[:,a],ch[:,0]-ch[:,1]);inc=(src[:,b]>src[:,a]);out=(src[:,b]<src[:,a]);assert (ch[:,0]>=inc).all() and (ch[:,1]>=out).all()
  print(i,cmp,'source +/-',inc.sum(),out.sum(),'other +/-',ch[:,0].sum()-inc.sum(),ch[:,1].sum()-out.sum())
  for name,t in [('APall',m[:,:,0]),('AP200',m[:,:,2]),('gain_1_1000',-front),('gain_gt1000',-back),('origin_pct',100*src),('other_hits',h-src),('margin',z['source'][:,:,4])]:
   x=t[:,b]-t[:,a];ci=np.quantile((w@np.bincount(y,weights=x))/den,[.025,.975]);rows.append([i,cmp,name,x.mean(),*ci,sum(x>0),sum(x<0),sum(x==0)])
   if a==12 and b==7:print(name,*np.round(rows[-1][3:6],5),rows[-1][6:])
with (root/'rank_loss.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('split contrast metric delta lo hi up down unchanged'.split());w.writerows(rows)
