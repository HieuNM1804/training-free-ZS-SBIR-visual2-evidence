from pathlib import Path as P
import csv,json,hashlib,numpy as np
r=P(__file__).resolve().parent;rows=[]
for i in (1,2):
 def load(d):
  f=max((d/f'full1/split{i}').glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];return np.load(f,allow_pickle=False)
 z=load(r);x=load(r.parent/'V022');np.testing.assert_array_equal(z['score_sha'],x['score_sha']);y=z['label'];C=len(set(y));w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000);s=x['src'];h=z['metrics'][:,:,2*i-2].max(1)<.5;mask=2*(np.bincount(s,h)[s]-h)>np.bincount(s)[s]-1
 for k,mode in [(1,'V016'),(2,'QprojSR'),(3,'QprojSham')]:
  score=z['metrics'][:,z['methods'][k],2*i-2].astype(float)*100
  for name,q in [('majority',mask),('all15',h),('only_hard_with_successful_sibling',h&((np.bincount(s,h)[s])<np.bincount(s)[s]))]:
   perfect=np.where(q,100,score);need=(80-score.mean())/q.mean();upper=perfect.mean();n=np.bincount(y);u=np.bincount(y,perfect);jack=(perfect.sum()-u)/(len(q)-n);ci=np.quantile(w@u/(w@n),[.025,.975]);needed_elsewhere=(80-upper)/(~q).mean()
   row=[i,mode,name,len(q),q.sum(),score.mean(),score[q].mean(),score[~q].mean(),need,upper,*ci,jack.min(),jack.max(),needed_elsewhere];rows.append(row)
   if mode=='QprojSR' or name=='majority':print(i,mode,name,np.round(row[3:],4))
  if i==1:
   for key,q in [('majority',mask),('rest',~mask)]:
    print(mode,key,'K=200,500,1000',np.round(z['levels'][q,2:,k].mean(0)*100,3))
with (r/'scope.csv').open('w',encoding='utf-8-sig',newline='') as f:
 o=csv.writer(f);o.writerow('split mode group N n actual group_mean rest_mean need_if_group_only perfect_group lo hi min_leave max_leave min_gain_rest'.split());o.writerows(rows)
