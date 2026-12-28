from pathlib import Path
import hashlib,numpy as np,json,csv
r=Path(__file__).resolve().parent;out=[]
for i,N in [(1,14179),(2,12694)]:
 f=r/f'full2/split{i}/{N}.npz'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
 with np.load(f,allow_pickle=False) as z:
  y=z['label'];m=z['modes'].tolist();x=z['metrics'][:,:,2*i-2].astype(float)*100
 names=json.loads((f.parent/'check.json').read_bytes())['names'];n=np.bincount(y)
 a={s:np.bincount(y,weights=x[:,m.index(s)])/n for s in ('FP','NP','QprojSR','QprojSham','FAR','AR')}
 fp=a['FP'];gap=fp-np.maximum(a['QprojSR'],a['QprojSham']);change=fp-a['NP'];inter=a['FAR']-a['AR']-change
 for k,c in enumerate(names):out.append([i,c,n[k],fp[k],change[k],gap[k],inter[k]])
 for tag,v in [('beats_both',gap>0),('beats_both_5',gap>=5),('over_NP_5',change>=5),('loss_despite_NP_gain',(change>=5)&(gap<=0))]:print(i,tag,[(names[k],round(change[k],2),round(gap[k],2)) for k in np.where(v)[0]])
with (r/'fp_classes.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split class n fp fp_minus_np fp_minus_stronger interaction'.split());w.writerows(out)
