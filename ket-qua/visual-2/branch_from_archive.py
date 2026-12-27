from pathlib import Path as P
import hashlib,tarfile,subprocess,json,sys,re
r=P(__file__).resolve().parent;root=r.parents[1];base='7ee6c8f5203f671a52f20676eb41a09d3bffa725'
def git(p,*a):return subprocess.check_output(['git','-C',str(p),*a],encoding='utf8').strip()
def create(src,tag,name):
 s=r/src;old=s.parent.name;branch=re.search(r'research/(visual2-[a-z-]+)',(s.parent/'README.md').read_text('utf-8-sig'))[1]
 v=root/'.method-worktrees'/branch;w=v.parent/('visual2-'+name);b='research/'+w.name;d=r/tag
 assert re.fullmatch('V[0-9]{3}',tag) and re.fullmatch('[a-z-]+',name) and not d.exists() and not w.exists()
 assert git(v,'branch','--show-current')=='research/'+branch and git(v,'rev-parse','HEAD')==base
 status=git(v,'status','--porcelain');print(branch,status);assert status in ('?? visual2/','')
 lock=json.loads((s/'launch.json').read_bytes())['sha'];assert hashlib.sha256((s/'code.tgz').read_bytes()).hexdigest()==lock
 with tarfile.open(s/'code.tgz') as arc:
  files={f:arc.extractfile(f).read() for f in arc.getnames() if f.startswith('image/') and f.endswith('.py')};assert files
  for f,x in files.items():assert x==(v/'visual2'/f).read_bytes().replace(b'\r\n',b'\n'),f
 git(root/'training-free-ZS-SBIR','worktree','add','--no-checkout','-b',b,str(w),base);git(w,'sparse-checkout','set','--cone','experiments/visual_angle_exchange');git(w,'checkout')
 assert git(w,'rev-parse','HEAD')==base and git(w,'branch','--show-current')==b and not git(w,'status','--porcelain');assert all((v/p.relative_to(w)).read_bytes()==p.read_bytes() for p in w.rglob('AGENTS.md'))
 for f,x in files.items():
  y=w/'visual2'/f;y.parent.mkdir(exist_ok=True,parents=True);y.write_bytes(x)
 for key in ['submit','bridge','status','monitor','fetch']:
  f='visual2/'+key+'.py';(w/f).write_text((v/f).read_text().replace(old,tag))
 d.mkdir();print(git(w,'status','--short','--branch'),lock);return w/'visual2'
if __name__=='__main__':create(*sys.argv[1:])
