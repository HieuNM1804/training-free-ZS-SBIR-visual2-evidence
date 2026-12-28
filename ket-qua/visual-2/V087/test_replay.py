from pathlib import Path as P
import torch as t,sys,tarfile,hashlib,json,types
r=P(__file__).resolve().parents[1];w=r.parents[1]/'.method-worktrees/visual2-source-replication/visual2/image/experiments/one_sketch';sys.path.insert(0,str(w));import paths;from visual import VisionTransformer
t.set_num_threads(2);t.manual_seed(42);v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(3,3,224,224)
def scores(m):
 p=m.encode(v,rgb,perm);q=m.encode(v,rgb[:1],perm,True)[0];return m.compare(p,q)
x=scores(paths);assert x.shape==(26,3) and t.isfinite(x).all()
for j in (85,86):
 p=r/f'V{j:03}/pilot1/code.tgz';assert hashlib.sha256(p.read_bytes()).hexdigest()==json.loads((p.parent/'launch.json').read_bytes())['sha']
 m=types.ModuleType('ref')
 with tarfile.open(p) as a:exec(a.extractfile('image/experiments/one_sketch/paths.py').read(),m.__dict__)
 y=scores(m)
 if j==85:t.testing.assert_close(x[:21],y,atol=0,rtol=0)
 else:t.testing.assert_close(x[21:],y[[7,9,8,13,14]],atol=0,rtol=0)
 print(j,'exact replay')
