"""Post hoc paired class bootstrap. Ext-1 only. No notebook or image access."""
import csv, subprocess, numpy as np
from pathlib import Path
root=Path(__file__).resolve().parent
rev='ab3dc7ddd394a71ec54b1e827ae4a19908be98a3'
rows=[]
for run in ('P109','P148'):
    data=subprocess.check_output(['git','-C',str(root.parents[1]/'training-free-ZS-SBIR'),'show',f'{rev}:docs/results/visual-study/{run}/classes.csv'])
    items=list(csv.DictReader(data.decode('utf-8-sig').splitlines()))
    records={(r['mode'],r['label']):r for r in items}
    labels=sorted({r['label'] for r in items})
    sizes=np.array([int(records['CLIP',l]['n']) for l in labels])
    assert len(labels)==25 and sizes.sum()==14179 and len(items)==len(records)
    assert all(int(records[m,l]['n'])==n for m in {r['mode'] for r in items} for l,n in zip(labels,sizes))
    w=np.random.default_rng(42).multinomial(25,[1/25]*25,10000)*sizes
    w=w/w.sum(1,keepdims=True)
    for k in ('mAP','mAP200'):
        def gap(a,b):
            return np.array([float(records[a,l][k])-float(records[b,l][k]) for l in labels])
        def save(name,x):
            rows.append([run,k,name,np.average(x,weights=sizes),*np.quantile(w@x,[.025,.975]),int(sum(x>0)),min(x),max(x)])
        if run=='P109':
            full=gap('FAR','AR')-gap('FP','NP')
            res=gap('XF','XN')-gap('BF','BN')
            mlp=(gap('FF','FN')-gap('XF','XN')+gap('FAR','AR')-gap('HF','HN'))/2
            save('query x readout',full)
            save('query x residual',res)
            save('query x mlp',mlp)
            save('residual minus mlp interaction',res-mlp)
        else:
            save('AR sketch minus photo',gap('ARq','ARp'))
            save('Drop minus Boost',gap('Drop','Boost'))
            q=gap('DropQ','BoostQ')
            p=gap('DropP','BoostP')
            save('sketch Drop minus Boost',q)
            save('photo Drop minus Boost',p)
            save('sketch minus photo for Drop minus Boost',q-p)
with (root/'review_cls.csv').open('w',encoding='utf-8-sig',newline='') as f:
    writer=csv.writer(f)
    writer.writerow(['study','metric','contrast','points','lo','hi','positive_classes','min','max'])
    writer.writerows(rows)
for row in rows: print(*row[:3],*[round(v,4) for v in row[3:7]])
