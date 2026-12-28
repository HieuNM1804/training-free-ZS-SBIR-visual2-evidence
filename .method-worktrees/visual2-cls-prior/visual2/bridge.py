from pathlib import Path as P
import hashlib,json,sys,time
root=P(__file__).resolve().parents[3]
d=root/'ket-qua/visual-2/V093'
mod=root/'.review/jupyter24.py'
assert hashlib.sha256(mod.read_bytes()).hexdigest()=='61e0143efd52f041cbac95a9f0b4b6ac989c88502d46870988b196efac0ab78c'
sys.path.insert(0,str(mod.parent))
from jupyter24 import API
uri='file:///d%3A/training%20free/train.ipynb'
mark='# Visual-2 train | Kaggle offline | '
def run(code,tag):
 assert uri=='file:///d%3A/training%20free/train.ipynb'
 a=API()
 def call(name,**kw):
  r=a.tool(name,notebook_uri=uri,**kw)
  if 'structuredContent' not in r:raise RuntimeError(str(r)[:500])
  return r['structuredContent']
 try:
  assert any(x['notebook_uri']==uri for x in a.tool('list_open_notebooks')['structuredContent']['notebooks'])
  k=call('get_kernel_info'); assert k['notebook_uri']==uri and k['kernel']['state']=='idle', k
  t=call('list_notebook_cells'); assert t['notebook_uri']==uri
  s=mark+tag+'\nexec('+repr(code)+', {})';compile(s,'remote','exec')
  own=[x for x in t['cells'] if x['source_preview'].startswith(mark)];assert len(own)<=1
  if not own:call('insert_cell',expected_notebook_version=t['notebook_version'],position={'mode':'at_end'},cell={'kind':'code','language':'python','source':s})
  else:
   x=own[0];call('replace_cell_source',cell_id=x['cell_id'],expected_notebook_version=t['notebook_version'],expected_cell_source_fingerprint=x['source_fingerprint'],source=s)
  t=call('list_notebook_cells');x=next(c for c in t['cells'] if c['source_preview'].startswith(mark));cid=x['cell_id'];assert x['source_fingerprint']==hashlib.sha256(s.encode()).hexdigest()[:12]
  e=call('execute_cells',cell_ids=[cid],expected_notebook_version=t['notebook_version'],expected_cell_source_fingerprint_by_id={cid:x['source_fingerprint']},timeout_ms=40000)
  for i in range(15):
   o=call('read_cell_outputs',cell_id=cid)['outputs']
   if o:break
   time.sleep(.3)
  assert e['results'][0]['execution']['status']=='succeeded' and not any(x.get('truncated') for x in o),str(o)[-850:]
  return ''.join(x.get('text','') for x in o)
 finally:a.close()
if __name__=='__main__':
 f=P(sys.argv[1]);out=run(f.read_text('utf-8-sig'),f.stem);print(out);(d/(f.stem+'-'+str(time.time_ns())+'.log')).write_text(out,encoding='utf8')
