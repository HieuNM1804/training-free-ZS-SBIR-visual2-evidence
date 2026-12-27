from pathlib import Path as P
import csv,hashlib,json,numpy as np
r=P(__file__).resolve().parents[1];rows=[]
def data(base,i):
 p=max((r/base/f'split{i}').glob('*.npz'));assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha'];return dict(np.load(p,allow_pickle=False))
for i in [1,2]:
 z=data('V022/full1',i);scores=z['metrics'][:,:,2*i-2].astype('d')*100;assert scores.shape==[(14179,15),(12694,15)][i-1];o=scores.max(1);rows.append(['V022',i,len(o),o.mean(),'','','','',''])
 for tag in ('V028','V029'):
  a=data(tag+('/pilot2' if tag=='V029' else '/pilot1'),i);ix=a['index'];np.testing.assert_array_equal(z['path'][ix],a['path']);assert a['modes'][7]=='B';np.testing.assert_array_equal(z['metrics'][ix,7],a['metrics'][:,12]);candidate=a['metrics'][:,7,2*i-2].astype('d')*100;old=o[ix];delta=np.maximum(candidate-old,0.);y=a['label'];c=len(set(y));w=np.random.default_rng(42).multinomial(c,[1/c]*c,10000);ci=np.quantile((w@np.bincount(y,weights=delta))/(w@np.bincount(y)),[.025,.975]);rows.append([tag,i,len(y),old.mean(),(old+delta).mean(),sum(delta>0),delta.mean(),*ci])
with (r/'V029/opportunity.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('tag split n best15_by_AP best16_by_AP improved gain lo hi'.split());w.writerows(rows)
