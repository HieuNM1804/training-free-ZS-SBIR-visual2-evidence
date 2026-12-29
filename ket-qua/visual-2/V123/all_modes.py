import numpy as np,csv,hashlib,json
from pathlib import Path as P
d=P(__file__).resolve().parent
with (d/'all_modes.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('split mode ap_all p100 ap200 p200'.split())
 for i,n in [(1,300),(2,252)]:
  p=d/f'pilot1/split{i}/{n:05}.npz';assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads(p.with_suffix('.json').read_bytes())['sha']
  with np.load(p,allow_pickle=False) as z:
   for a,b in zip(z['modes'],z['metrics'].astype(float).mean(0)):w.writerow([i,a,*b*100])
