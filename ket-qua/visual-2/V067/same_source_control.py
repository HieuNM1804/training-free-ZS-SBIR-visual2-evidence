from matched_gallery import A,B,aa,bb,r,shared
import json,csv,numpy as np
groups=json.loads((r/'shared_groups.json').read_bytes())
records=[];summary=[]
for m in ['CLIP','NP','FP','QprojSR','QprojSham']:
 j=list(A['modes']).index(m)
 for stat in ['source_deep','tail_loss']:
  table=[]
  for spec,I,J in zip(shared,aa,bb):
   g=np.asarray(groups[spec[1]]);N=np.bincount(g)[g];ok=N>=2
   assert len(g)==len(I)==len(J) and len(set(g))==100
   def read(z,i):
    if stat=='source_deep':return (z['source_rank'][i,j]>1000).astype(float)
    return z['loss_deep'][i,j].astype(float)
   x,y=read(A,I),read(B,J)
   def moments(x,y):
    s=np.bincount(g,weights=y)[g]
    own=(x*y)[ok].sum();sib=(x[ok]*(s[ok]-y[ok])/(N[ok]-1)).sum();other=(x[ok]*(y.sum()-s[ok])/(len(g)-N[ok])).sum()
    return np.array([ok.sum(),x[ok].sum(),own,sib,other])
   z=moments(x,y);np.testing.assert_allclose(z[2:4],moments(y,x)[2:4],atol=1e-10)
   slow=sum(x[h]*y[(g==g[h])&(np.arange(len(g))!=h)].mean() for h in np.flatnonzero(ok));np.testing.assert_allclose(z[3],slow)
   table.append(z);records.append([m,stat,spec[1],*z])
  t=np.array(table);w=np.random.default_rng(42).multinomial(4,[.25]*4,10000)
  gap=lambda a:100*(a[...,2]-a[...,3])/a[...,0]
  l=gap(t.sum(0)-t);row=[m,stat,*t.sum(0),gap(t.sum(0)),*np.quantile(gap(w@t),[.025,.975]),sum(gap(t)>0),l.min(),l.max()];summary.append(row);print(m,stat,np.round(row[2:],5))
for f,h,rows in [('groups','class n weight same sibling other',records),('summary','n weight same sibling other excess100 lo hi positive leave_min leave_max',summary)]:
 with (r/('same_source_'+f+'.csv')).open('w',newline='') as a:
  b=csv.writer(a);b.writerow(('mode metric '+h).split());b.writerows(rows)
