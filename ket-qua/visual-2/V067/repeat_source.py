from matched_gallery import A,B,aa,bb,rows,r
import numpy as np,csv
results=[]
for m in ['CLIP','NP','FP','QprojSR','QprojSham']:
 j=list(A['modes']).index(m)
 rng=np.random.default_rng(42);cnt=[]
 for I,J in zip(aa,bb):
  u=A['source_rank'][I,j];v=B['source_rank'][J,j];assert u.min()>=1 and v.min()>=1
  x=u>1000;y=v>1000
  cnt.append([len(I),x.sum(),y.sum(),(x&y).sum(),x.sum()*y.mean()])
 a=np.array(cnt);n,h,g,obs,null=a.sum(0)
 assert n==2231
 calc=sum(q[3]*q[6] for q in rows if q[:2]==[m,'source_deep']);assert abs(calc-obs)<1e-8
 draws=sum(rng.hypergeometric(int(i),int(k-i),int(j),10000) for k,i,j,_,_ in a)
 W=np.random.default_rng(42).multinomial(4,[.25]*4,10000)
 excess=lambda t:100*(t[...,3]-t[...,4])/t[...,0]
 l=excess(a.sum(0)-a)
 row=[m,int(n),int(h),int(g),int(obs),null,*np.quantile(draws,[.025,.975]),excess(a.sum(0)),*np.quantile(excess(W@a),[.025,.975]),int((excess(a)>0).sum()),l.min(),l.max()]
 results.append(row);print(m,np.round(row[1:],4))
with (r/'repeat_source.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('mode n ext1 ext2 shared expected perm_lo perm_hi excess_pp lo hi wins leave_min leave_max'.split());w.writerows(results)
