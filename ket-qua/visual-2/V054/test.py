from pathlib import Path as P
import hashlib,json,csv,time,numpy as np
start=time.perf_counter();d=P(__file__).resolve().parent
out=[];classes=[];errors=[];records=[]
def load(name):
 p=d.parent/name/f'split{i}';f=max(p.glob('*.npz'));check=json.loads((p/'check.json').read_bytes());h=hashlib.sha256(f.read_bytes()).hexdigest()
 assert h==json.loads(f.with_suffix('.json').read_bytes())['sha'];print(name,h)
 assert json.loads((p/'proof/result.json').read_bytes())['passed']
 return check,np.load(f,allow_pickle=False)
def write(name,labels,data):
 with (d/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(labels.split());w.writerows(data)
def summary(kind,table,keep):
 lab=y[keep];counts=np.bincount(lab,minlength=C);assert counts.sum()>1 and np.max(counts)<counts.sum()
 total=np.stack([np.bincount(lab,x,minlength=C) for x in table],1)
 mean=total.sum(0)/counts.sum();boot=(weights@total)/(weights@counts)[:,None]
 leave=(total.sum(0)-total)/(counts.sum()-counts[:,None])
 for k in range(C):classes.append([i,mode,kind,k,counts[k],*total[k]])
 for j,field in enumerate(['P','N','N_halfP'][:len(mean)]):
  out.append([i,mode,kind,field,len(lab),mean[j],*np.quantile(boot[:,j],[.025,.975]),(total[:,j]>0).sum(),leave[:,j].min(),leave[:,j].max()])
for i in (1,2):
 a,t=load('V048/replay1');b,z=load('V022/full1');N=a['nphoto'];C=len(a['names'])
 assert a['ids_sha']==b['ids_sha'] and a['names']==b['names']
 assert t['modes'][12]=='V016' and z['modes'][7]=='B' and list(z['margin_indices'])==[0,4,5,7]
 ids,rank=t['deepids'].astype(int).transpose(1,0,2);c=t['label'];src=t['src'];assert (np.bincount(c)==12).all()
 top=(rank<=200);np.testing.assert_array_equal(top.sum(1),t['hits'][:,12]);lab=np.full(N,-1);hits=lab.copy()
 for k in range(C):
  rows=c==k;idx=ids[rows][0];assert (ids[rows]==idx).all();ok=idx!=65535;ix=idx[ok]
  assert (lab[ix]<0).all();lab[ix]=k;hits[ix]=top[rows][:,ok].sum(0)
 assert (lab>=0).all();use=~np.isin(z['src'],src);y=z['label'][use];u,v=z['sample'][use].transpose(1,0,2);m=z['margins'][use].astype(float)
 assert (lab[u]==y[:,None]).all() and (lab[v]!=y[:,None]).all() and np.isfinite(m).all()
 np.testing.assert_array_equal(z['src'][t['index']],src);t.close();z.close()
 weights=np.random.default_rng(42).multinomial(C,[1/C]*C,10000);rng=np.random.default_rng(42)
 g=np.select([hits>=6,hits==0],[1,-1],0);g[src]=0
 print('split',i,'held',len(y),'H,L',sum(g==1),sum(g==-1))
 for shuf in range(2):
  if shuf:
   for k in range(C):
    mask=(lab==k)&(g!=0);g[mask]=rng.permutation(g[mask])
  h,l,H,L=g[u]==1,g[u]==-1,g[v]==1,g[v]==-1
  keep=h.any(1)&l.any(1)&H.any(1)&L.any(1)
  mat=H[:,:,None]&L[:,None,:]&(lab[v][:,:,None]==lab[v][:,None,:]);valid=keep&mat.any((1,2))
  for j,mode in enumerate(['CLIP','Psham','SR','V016']):
   x=m[:,j];avg=lambda mask:(x*mask).sum(1)/mask.sum(1).clip(1)
   A=avg(h)-avg(l);B=avg(L)-avg(H)
   same=((x[:,None,:]-x[:,:,None])*mat).sum((1,2))/mat.sum((1,2)).clip(1)
   for kind,k,bm in [('main',keep,B),('same',valid,same)]:
    summary('shuffle_'+kind if shuf else kind,[A[k],bm[k],bm[k]-A[k]/2],k)
   if not shuf and mode=='V016':
    base=m[:,0]
    for name,mask in [('all',(h|l)&(H|L)),('posH',h&(H|L)),('posL',l&(H|L)),('negH',(h|l)&H),('negL',(h|l)&L)]:
     a0=base[mask&keep[:,None]];a1=x[mask&keep[:,None]]
     errors.append([i,name,len(a0),sum((a0<0)&(a1>0)),sum((a0>0)&(a1<0)),sum((a0==0)|(a1==0))])
write('summary','split mode group stat n delta lo hi wins loo_min loo_max',out)
write('classes','split mode group label n sum_P sum_N sum_contrast',classes)
write('flips','split group n fixed broken tie',errors)
print('seconds',time.perf_counter()-start)
