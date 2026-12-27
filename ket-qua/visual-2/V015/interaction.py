from pathlib import Path as P
import numpy as np,csv,json,hashlib
r=P(__file__).resolve().parents[1];out=[]
for rec in csv.DictReader((r/'checked.csv').read_text('utf-8-sig').splitlines()):
 v=rec['run'];s=rec['label']
 if not s.startswith('pilot') or v>'V015':continue
 for i in (1,2):
  d=r/v/s/f'split{i}';p=max(d.glob('*.npz'));assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha'];z=np.load(p);names=list(z['modes']);ma=z['metrics'][:,:,2*i-2].astype(float)*100;y=z['label'];c=np.bincount(y);assert min(c)==max(c)==12
  a,b,q,g,t=[ma[:,names.index(key)] for key in ['FP','B','Q','P','SR']];u=np.stack([q-a,g-a,b-a,b-q-g+a,q-t,g-t,b-t],1)
  m=np.stack([u[y==k].mean(0) for k in range(len(c))]);w=np.random.default_rng(42).multinomial(len(c),[1/len(c)]*len(c),10000)/len(c)
  for label,x,ci in zip(['Q-FP','P-FP','B-FP','interaction','Q-SR','P-SR','B-SR'],m.T,np.quantile(w@m,[.025,.975],axis=0).T):
   out.append([v,i,label,x.mean(),*ci,int((x>0).sum())])
  print(v,i,'Q P both interaction Q/SR P/SR both/SR',*np.round(m.mean(0),3))
assert len(out)==13*2*7
with (r/'V015/interaction.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('run split measure delta lo hi wins'.split());w.writerows(out)
