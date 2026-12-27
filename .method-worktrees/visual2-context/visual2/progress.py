from submit import *
name=sys.argv[1];src=pre+f'D=D/{name!r}\n'
print(run(src+'''for i in (1,2):
 p=D/f'split{i}'; print(i,sorted(x.name for x in p.glob('*')),len(list(p.glob('proof/*exit.json'))),(D/f'log{i}').read_text()[-450:])
 for f in p.glob('**/*.stderr'):
  if f.stat().st_size: print(f.name,f.read_text()[-400:])
''','status'))
try:
 a=run(src+'''print(base64.b64encode((D/'code.tgz').read_bytes()*5).decode())''','capacity');print('chars',len(a))
except Exception as exc:print('size issue',str(exc)[-90:])
