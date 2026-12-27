from submit import *
name=sys.argv[1];dst=d/name
src=pre+f'D=D/{name!r}\n'
seal=src+'''import zipfile
z=D/'results.zip'
if not z.exists():
 files=[]
 for i in (1,2):
  p=D/f'split{i}'
  if not (p/'done.json').exists():
   log=(D/f'log{i}').read_text()
   print('error' if 'Traceback (most recent call last)' in log else 'pending',i);break
  files.extend([D/f'log{i}',*p.glob('*.json'),*p.glob('proof/*.json'),p/'worker.stderr',max(p.glob('*.npz'))])
 else:
  with zipfile.ZipFile(z.with_suffix('.part'),'x',compression=zipfile.ZIP_DEFLATED) as out:
   for f in files:out.write(f,f.relative_to(D))
  z.with_suffix('.part').rename(z)
if z.exists():print(len(z.read_bytes()),sha(z.read_bytes()))'''
for it in range(65):
 r=run(seal,'seal').strip()
 if r.startswith('error'):raise RuntimeError(r)
 if not r.startswith('pending'):break
 if it%5==0:print(r,flush=True)
 time.sleep(12)
else:raise RuntimeError('incomplete')
size,h=r.split();size=int(size);print(size,h,flush=True);tmp=dst/'results.part';z=dst/'results.zip'
if not z.exists():
 offset=tmp.stat().st_size if tmp.exists() else 0
 for i in range(offset,size,45500):
  for retry in range(3):
   try:
    b=base64.b64decode(run(src+f"b=(D/'results.zip').read_bytes()[{i}:{i+45500}]\nprint(base64.b64encode(b).decode())",'fetch').strip(),validate=True);assert len(b)==min(45500,size-i);break
   except Exception:
    if retry==2:raise
    time.sleep(2)
  with tmp.open('ab') as f:f.write(b)
 assert sha(tmp.read_bytes())==h;tmp.rename(z)
assert sha(z.read_bytes())==h
import zipfile
with zipfile.ZipFile(z) as arc:
 for k in arc.namelist():
  p=dst/k;assert p.resolve().is_relative_to(dst.resolve());p.parent.mkdir(exist_ok=True,parents=True)
  if not p.exists():p.open('xb').write(arc.read(k))
  assert sha(p.read_bytes())==sha(arc.read(k))
(dst/'receipt.sha256').write_text(h+'  results.zip\n');print('verified',flush=True)
