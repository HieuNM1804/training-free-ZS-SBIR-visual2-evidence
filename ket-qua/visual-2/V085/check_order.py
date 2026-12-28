from pathlib import Path
import csv,json
r=Path(__file__).resolve().parents[1]; rows=[]
for j in [84,85]:
 for i in (1,2):
  d=r/f'V{j:03}/pilot1/split{i}/proof';a=[]
  for p in sorted(d.glob('*-?.json')):
   for m,v in json.loads(p.read_bytes())['checks'].items():
    assert v['passed'] and not v['raw']['outside'] and not v['kd']['outside']
    for t in ('aligned','native'):
     u=v[t];fixed=int(p.name[0])<3;assert not fixed or u['exact']
     pos=[u['topk'][str(k)]['positions'] for k in [100,200]]
     a.append([j,i,p.stem,m,t,int(fixed),int(u['exact']),v['max_abs'],*pos,max(b['positions'] for b in u['topk'].values()),*u['metrics_delta']])
  print(j,i,'compared',len(a),'not exact',sum(not x[6] for x in a),'max abs', [max(abs(x[k]) for x in a) for k in range(7,15)])
  print([x[2:] for x in a if not x[6]][:4]);rows.extend(a)
with (r/'V085/order.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('run split case mode order fixed exact max_cosine_error changed_100 changed_200 max_changed delta_all delta_p100 delta_ap200 delta_p200'.split());w.writerows(rows)
