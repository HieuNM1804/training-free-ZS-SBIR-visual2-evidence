from pathlib import Path
import json,hashlib,csv,numpy as np
root=Path(__file__).resolve().parent
rows=[]
for i in (1,2):
 def load(d):
  f=max((d/'pilot1'/f'split{i}').glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  with np.load(f,allow_pickle=False) as z:return dict(z)
 old=load(root.parent/'V072');a=load(root)
 for f in ('label','index','path'):np.testing.assert_array_equal(a[f],old[f])
 for f in ('metrics','hits','source','margins','late'):
  np.testing.assert_array_equal(a[f][:,20],old[f][:,7]);np.testing.assert_array_equal(a[f][:,1],old[f][:,1])
 n=np.bincount(a['label']);c=len(n);b=np.random.default_rng(42).multinomial(c,[1/c]*c,10000)/c
 for k in (0,2):
  z=a['metrics'][:,:,k].astype(float)*100;raw,den,num,both=z[:,[1,7,19,20]].T
  for label,x in [('den',den-raw),('num',num-raw),('num_at_den',both-den),('den_at_num',both-num),('interaction',both-num-den+raw),('num_shapley',(num-raw+both-den)/2),('den_shapley',(den-raw+both-num)/2)]:
   v=np.bincount(a['label'],x)/n;loo=(v.sum()-v)/(c-1);rows.append([i,['all','200'][k//2],label,x.mean(),*np.quantile(b@v,[.025,.975]),sum(v>0),loo.min(),loo.max()]);
   if k==2*i-2:print(i,label,np.round(rows[-1][3:],3))
with (root/'separate.csv').open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f);w.writerow('split metric contrast delta lo hi wins min_leave max_leave'.split());w.writerows(rows)
