from submit import run,d,P,sys,time,pre,json
name=sys.argv[1]
r=run(pre+f"D=D/{name!r}\n"+'''for i in (1,2):
 f=D/f'split{i}'
 print(i,sorted(x.name for x in f.glob('*')),len(list((f/'proof').glob('*exit.json'))))
 print((D/f'log{i}').read_text()[-820:])
 for p in f.rglob('*.stderr'):
  if p.stat().st_size>10:print(p.name,p.read_text()[-380:])
''','state');print(r);(d/name/(str(time.time_ns())+'.log')).write_text(r,encoding='utf8')
