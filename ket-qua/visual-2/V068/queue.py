H='80abbf567d671be627b74cb72a016cef608f47d89b19ebc24f001d3ec68b6b10'
import os,pathlib,sys,time,json,subprocess as sp,hashlib
D=pathlib.Path(__file__).resolve().parent
old=D.parent.parent/'V067/full2'
assert hashlib.sha256((D/'code.tgz').read_bytes()).hexdigest()==H
for f,digest in json.loads((D/'image/lock92.json').read_bytes()).items():assert hashlib.sha256((D/'image'/f).read_bytes()).hexdigest()==digest
left={1,2}
for step in range(480):
 for i in sorted(left):
  done=old/f'split{i}/done.json'
  if not done.is_file() or not done.stat().st_size:continue
  if json.loads(done.read_bytes())['n']!=[14179,12694][i-1]:continue
  if sp.check_output(['nvidia-smi','-i',str(i-1),'--query-compute-apps=pid','--format=csv,noheader,nounits'],text=True).strip():continue
  env={k:v for k,v in os.environ.items() if k in ('PATH','LD_LIBRARY_PATH','LANG')}
  env.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',CUDA_VISIBLE_DEVICES=str(i-1),MKL_NUM_THREADS='1',HOME=str(D))
  with (D/f'log{i}').open('xb') as out:
   task=sp.Popen([sys.executable,'-IBu',str(D/'image/run.py'),str(i)],cwd=D,env=env,stdin=sp.DEVNULL,stdout=out,stderr=sp.STDOUT,start_new_session=True)
   print(i,task.pid,flush=True)
  left.remove(i)
 if not left:break
 time.sleep(10)
assert not left
