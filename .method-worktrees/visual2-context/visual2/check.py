from submit import run,pre
print(run(pre+'''D=D/'check2'
for i in (1,2):
 p=D/f'split{i}/proof'; print(i,len(list(p.glob('*exit.json'))),(D/f'log{i}').read_text()[-240:])
 if (p/'result.json').is_file(): print((p/'result.json').read_text())
 for f in p.glob('*.stderr'):
  if f.stat().st_size:print(f.read_text()[-250:])
''','read-proof'))
