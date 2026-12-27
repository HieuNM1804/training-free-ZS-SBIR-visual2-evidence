from pathlib import Path as P
import hashlib,json,csv,numpy as np
root=P(__file__).resolve().parent;rows=[]
for i in [1,2]:
 f=max((root.parent/f'V022/full1/split{i}').glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 z=np.load(f,allow_pickle=False);y=z['label'];g=z['src'];m=z['metrics'][:,:,2*i-2].astype(float)*100;x=z['source'][:,7];C=len(set(y));assert z['source_indices'].tolist()==[0,4,5,6,7,8,9] and len(set(zip(y,g)))==len(set(g))
 w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000);cnt=np.bincount(y);ng=np.bincount(g)[g];b=lambda v:np.bincount(y,v,minlength=C);cen=lambda v:v-np.bincount(g,v)[g]/ng
 def stat(name,val,base):
  v=b(val);t=b(base);assert (t>0).all();a=(w@v)/(w@t);q=(v.sum()-v)/(t.sum()-t);rows.append([i,name,v.sum()/t.sum(),*np.quantile(a,[.025,.975]),q.min(),q.max()]);print(i,name,*np.round(rows[-1][2:5],4))
 for key,j in [('V016',7),('QprojSR',13),('QprojSham',14),('CLIP',0)]:
  a=m[:,j];d=cen(a);t=a-b(a)[y]/cnt[y];stat(key+'_within_source_pct_of_within_class',100*d*d,t*t)
  np.testing.assert_allclose((t*t).sum(),(d*d).sum()+((t-d)**2).sum())
 a=m[:,7];d=cen(a);pos=cen(x[:,3]);neg=cen(x[:,4]);gap=pos-neg;np.testing.assert_allclose(gap,cen(x[:,1]),atol=1.e-7)
 stat('positive_share_of_AP_gap_covariance_pct',100*d*pos,d*gap)
 stat('negative_share_of_AP_gap_covariance_pct',-100*d*neg,d*gap)
 hard=m.max(1)<50;other=np.bincount(g,hard)[g]-hard;mask=(ng>1)&(2*other>=ng-1);loss=100-a
 for key,filt in [('self',hard),('sibling_majority_or_tie',mask),('hard_no_hard_sibling',hard&(ng>1)&(other==0))]:
  stat(key+'_pct_loss',100*loss*filt,loss);stat(key+'_pct_count',100.*filt,np.ones(len(g)))
with (root/'within_source.csv').open('w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out);w.writerow('split metric estimate lo hi loo_min loo_max'.split());w.writerows(rows)
