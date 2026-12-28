from pathlib import Path as P
import csv,hashlib,json,numpy as np
r=P(__file__).resolve().parent
out=[]
for i,key in [(1,0),(2,2)]:
 for n in range(58,67):
  tag=f'V{n:03}';d=r/tag/'pilot1';p=d/f'split{i}'
  def pick(name,col,val):
   with (p/f'{name}.csv').open(encoding='utf-8-sig') as file:return next(v for v in csv.DictReader(file) if v[col]==val)
  f=max(p.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  z=np.load(f);scores=z['metrics'].astype(float)*100;ids=z['index'];y=z['label'];count=len(set(y))
  if n==58:ix=ids;ref=scores[:,17];samples=z['sample']
  np.testing.assert_array_equal(ix,ids); np.testing.assert_array_equal(ref,scores[:,17]);np.testing.assert_array_equal(samples,z['sample'])
  b=scores[:,7];delta=b[:,key]-ref[:,key];row=pick('paired','a','QprojSR');m=pick('moves','old','QprojSR');v=z['vs_strong'][:,0].sum(0)[:,:,0].astype(int)
  assert int(m['other_in'])==v[1:,0].sum() and int(m['other_out'])==v[0,1:].sum()
  x=np.bincount(y,weights=delta)/12;w=np.random.default_rng(42).multinomial(count,[1/count]*count,10000)/count
  np.testing.assert_allclose([float(row[k]) for k in ['diff','lo','hi']],[x.mean(),*np.quantile(w@x,[.025,.975])],atol=1e-8)
  out.append([tag,i,len(ix),*b.mean(0),ref[:,key].mean(),(b[:,key]-scores[:,0,key]).mean(),*list(row.values())[2:],*list(m.values())[2:],v[2,0],v[0,2]])
with (r/'summary_058_066.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('run split n APall P100 AP200 P200 QprojSR delta_CLIP delta_Q lo hi wins leave_min leave_max source_in source_out other_in other_out corrected damaged from_deep to_deep'.split());w.writerows(out)
for t in out: print(t[0],t[1],round(t[3+2*(t[1]-1)],4),*[round(float(a),3) for a in t[9:13]],*t[-2:])
