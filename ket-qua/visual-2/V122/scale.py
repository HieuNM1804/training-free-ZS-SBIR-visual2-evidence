from pathlib import Path as P
import csv,json,hashlib,numpy as np
d=P(__file__).resolve().parent;rows=[];checks=[];classes=[]
def load(p):
 assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
 with np.load(p,allow_pickle=False) as a:return {k:a[k] for k in ('index','label','metrics','modes')}
for i,n,N in [(1,300,14179),(2,252,12694)]:
 a=load(d/f'pilot1/split{i}/{n:05}.npz')
 y=a['label'];c=np.bincount(y);K=len(c);assert (c==12).all()
 W=np.random.default_rng(42).multinomial(K,[1/K]*K,10000);den=W@c
 for metric,h in [('all',0),('200',2)]:
  x=a['metrics'].astype(float)[:,:,h]*100
  for tag in ('sketch','photo'):
   def get(s):
    m={'FF1':'FAR','FF0':'Q','NN1':'AR_FAR'}.get(s,s+'_FAR') if tag=='sketch' else ('FAR' if s=='FF1' else 'FAR_'+s)
    return x[:,list(a['modes']).index(m)]
   def stat(name,z):
    t=np.bincount(y,weights=z);l=(t.sum()-t)/(n-c);s=[i,metric,tag,name,z.mean(),*np.quantile(W@t/den,[.025,.975]),sum(t>0),l.min(),l.max()];rows.append(s)
    classes.extend([i,metric,tag,name,k,t[k]/c[k],l[k]] for k in range(K))
    if h==2*(i-1) and name in ['residual','direction_interaction','length_interaction','mlp','bias_LN','total']:print(*s[:4],np.round(s[4:],3))
   parts=[]
   for k in '01':
    F,G,R,U=[(get('N'+b+k)+get('F'+b+k))/2 for b in 'FGRN']
    g=(R-U+F-G)/2;rel=(G-U+F-R)/2
    np.testing.assert_allclose(g+rel,F-U,atol=1e-10)
    stat('common'+k,g);stat('relative'+k,rel);parts.append((g,rel))
   m,t=np.subtract(*parts[::-1]);stat('common',m);stat('relative',t);stat('common_minus_relative',m-t);stat('length_interaction',m+t)
   if h==2*i-2:print(i,tag,[np.round(x[4:],3) for x in rows[-4:]])
for file,header,data in [('scale','split metric side effect mean lo95 hi95 wins min_leave max_leave',rows),('scale_class','split metric side effect class_id average leave_out',classes)]:
 with (d/(file+'.csv')).open('w',newline='') as f:
  w=csv.writer(f);w.writerow(header.split());w.writerows(data)
