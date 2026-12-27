from pathlib import Path as P
import numpy as np,json,csv,hashlib
r=P(__file__).resolve().parent;out=[];means=[];adj=[]
def load(d):
 f=max(d.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha'];return dict(np.load(f))
for i in (1,2):
 z=load(r/f'pilot1/split{i}');x=load(r.parent/f'V022/full1/split{i}');ix=z['index'];y=z['label'];C=len(set(y));w=np.random.default_rng(42).multinomial(C,[1/C]*C,10000)
 for k in ('metrics','hits','late'):
  np.testing.assert_array_equal(z[k][:,23],z[k][:,12]);np.testing.assert_array_equal(z[k][:,[12,17,18]],x[k][ix][:,[7,13,14]])
 np.testing.assert_array_equal(z['source'][:,23],z['source'][:,12]);np.testing.assert_array_equal(z['path'],x['path'][ix]);print(i,'verified',z['modes']);s=x['src'];m=x['metrics'][:,:,2*i-2]*100;hard=m.max(1)<50;n=np.bincount(s)[s]-1;h=np.bincount(s,hard)[s]-hard
 for grp,g in [('mixed_miss',hard&(h<n)&(x['source'][:,7,0]>200)),('majority',(n>0)&(2*h>n)),('siblings',(n>0)&(2*h>=n))]:
  mask=g[ix];b=lambda a:np.bincount(y,weights=a,minlength=C);cnt=b(mask);nt=b(~mask);d=w@cnt;e=w@nt;ok=(d>0)&(e>0);print(grp,sum(mask),sum(cnt>0))
  for read,cols in [('Qproj',[13,14,7,15,12]),('FP',[19,20,16,21,22])]:
   gap=z['source'][:,cols,4];ap=z['metrics'][:,cols,2*i-2].astype(float)*100
   for name,metric in [('gap',gap),('AP',ap)]:
    for group,mm in [('focus',mask),('others',~mask),('all',n[ix]>=0)]:means.append([i,grp,read,name,group,sum(mm),*metric[mm].mean(0)])
    inc=np.diff(metric,axis=1);a=np.column_stack([inc,inc[:,1]+inc[:,3],inc[:,0]+inc[:,2]])
    for k,val in enumerate(['Attn10','MLP10','Attn11','MLP11','MLPs','Attns']):
     u=b(a[:,k]*mask);v=b(a[:,k]*~mask);boot=(w[ok]@v)/e[ok]-(w[ok]@u)/d[ok];loo=(v.sum()-v)/(nt.sum()-nt)-(u.sum()-u)/(cnt.sum()-cnt);delta=v.sum()/nt.sum()-u.sum()/cnt.sum();out.append([i,grp,read,name,val,delta,*np.quantile(boot,[.025,.975]),loo.min(),loo.max(),ok.sum()]);
     valid=(cnt>0)&(nt>0);j=np.flatnonzero(valid);wc=w[:,j];keep=wc.sum(1)>0
     classdiff=v[j]/nt[j]-u[j]/cnt[j];ci=np.quantile((wc[keep]@classdiff)/wc[keep].sum(1),[.025,.975]);jack=(classdiff.sum()-classdiff)/(len(j)-1)
     adj.append([i,grp,read,name,val,len(j),classdiff.mean(),*ci,(classdiff>0).sum(),jack.min(),jack.max()])
     if k==4 and name=='gap':print('within',grp,read,*np.round(adj[-1][5:],5))
     if k==4:print(read,name,*np.round(out[-1][5:10],4))

for name,cols,rows in [('depth_means.csv','split group read metric cohort n B9 A10 B10 A11 B11',means),('depth_change.csv','split group read metric block delta lo hi min_leave max_leave valid',out)]:
 with (r/name).open('w',encoding='utf-8-sig',newline='') as f:
  o=csv.writer(f);o.writerow(cols.split());o.writerows(rows)

with (r/'within_class.csv').open('w',encoding='utf-8-sig',newline='') as f:
 o=csv.writer(f);o.writerow('split group read metric block classes delta lo hi wins min_leave max_leave'.split());o.writerows(adj)
