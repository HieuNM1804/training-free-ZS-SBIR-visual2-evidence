from pathlib import Path
import json,hashlib,re
root=Path('/kaggle/input/datasets/b20dccn616nguynhutun/sketchy/Sketchy')
records=[['photo', 'scissors', 739, 9296, 7791, '9e1feb7b20bbb8ae4e0158d6af9c8b8836691aa4ff771d47c475070d1838af00'], ['photo', 'tree', 595, 13534, 10566, 'b4ea2b58086cd06544cc386838c24bbbd5ba1341bd0fd79a7be4ed29a101f01f'], ['photo', 'wheelchair', 378, 15529, 11161, 'c90f600bf3071ed43850d8cce518dbb466387dd0a4b6ba909d027b5f37f03a1e'], ['photo', 'windmill', 493, 15907, 11539, 'a212b9719d5a1a1c5f932ac1b3342e895cd5e66df626af517256856ced4bf93e'], ['sketch', 'scissors', 558, 7554, 7564, 'c794db870be61e7264d543d8ee33a5aa24cd8c331591c71f38f20ea619352773'], ['sketch', 'tree', 533, 10953, 10467, '538df0d19910ddf7df69c67b7748d01d986bcd1928ab3103b5f8e1545e8d5ec4'], ['sketch', 'wheelchair', 542, 12486, 11000, 'caed4d5ac57b2811ac209bb688f18980d1ed2f18fcf66f1eb2e36ff8d0b0094e'], ['sketch', 'windmill', 598, 13028, 11542, 'b36c3ae90537ea08dc50a87f438eef5fb6e9604f12f24655c207ec80c5d68659']]
index={}
for kind,c,n,_,_,h in records:
 ps=sorted(p for p in (root/kind/c).glob('*') if p.is_file() and not p.name.startswith('.'))
 assert len(ps)==n and hashlib.sha256('\n'.join(p.relative_to(root).as_posix() for p in ps).encode()).hexdigest()==h
 if kind=='photo':
  index[c]={p.stem:i for i,p in enumerate(ps)}
  assert len(index[c])==n
 else:
  groups=[index[c][re.sub(r'-[0-9]+$','',p.stem)] for p in ps]
  print('IDS',c,json.dumps(groups,separators=(',',':')))
