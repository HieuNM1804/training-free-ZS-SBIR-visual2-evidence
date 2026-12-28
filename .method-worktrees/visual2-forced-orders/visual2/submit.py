from bridge import run,d,P,sys,time,json,hashlib
import tarfile,io,base64
home=P(__file__).resolve().parent
sha=lambda x:hashlib.sha256(x).hexdigest()
pre="""import pathlib,subprocess as sp,sys,os,hashlib,tarfile,io,base64,json
D=pathlib.Path('/kaggle/working/visual2/V113')
sha=lambda x:hashlib.sha256(x).hexdigest()
"""
def submit(tag):
 src=home/'image'; buf=io.BytesIO();lock={}
 with tarfile.open(fileobj=buf,mode='w:gz') as tar:
  for p in sorted(src.rglob('*.py')):
   name=p.relative_to(src).as_posix();b=p.read_bytes().replace(b'\r\n',b'\n');compile(b,name,'exec')
   if name.startswith(('audit/','tf_sbir/','experiments/')):lock[name]=sha(b)
   f=tarfile.TarInfo('image/'+name);f.size=len(b);tar.addfile(f,io.BytesIO(b))
  for name,b in [('image/lock92.json',json.dumps(lock,sort_keys=True).encode()),('plan.md',(d/'plan.md').read_bytes())]:
   f=tarfile.TarInfo(name);f.size=len(b);tar.addfile(f,io.BytesIO(b))
 b=buf.getvalue();h=sha(b);dst=d/tag;dst.mkdir();(dst/'code.tgz').write_bytes(b)
 code=pre+f"""D=D/{tag!r}
D.mkdir(parents=True)
b=base64.b64decode({base64.b64encode(b)!r})
assert sha(b)=={h!r}
(D/'code.tgz').write_bytes(b)
with tarfile.open(fileobj=io.BytesIO(b)) as a:a.extractall(D,filter='data')
assert not sp.check_output(['nvidia-smi','--query-compute-apps=pid','--format=csv,noheader,nounits'],text=True).strip()
jobs=[]
for i in (1,2):
 env={{k:v for k,v in os.environ.items() if k in ('PATH','LD_LIBRARY_PATH','LANG')}}
 env.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',CUDA_VISIBLE_DEVICES=str(i-1),MKL_NUM_THREADS='1',HOME=str(D))
 with (D/('log'+str(i))).open('xb') as out:
  p=sp.Popen([sys.executable,'-IBu',str(D/'image/run.py'),str(i)],stdin=sp.DEVNULL,stdout=out,stderr=sp.STDOUT,cwd=D,env=env,start_new_session=True)
  jobs.append(p.pid)
print(json.dumps(dict(path=str(D),sha=sha(b),jobs=jobs)))"""
 r=run(code,tag);print(r);(dst/'launch.json').write_text(r);assert json.loads(r)['sha']==h
if __name__=='__main__':submit(sys.argv[1])
