from pathlib import Path as P
import subprocess as sp,os,sys,shutil
print('work',P.cwd(),'kaggle',P('/kaggle/working').is_dir(),'input',P('/kaggle/input').is_dir(),'python',sys.version[:7])
if P('/kaggle/working').is_dir():
 print('CPUs',len(os.sched_getaffinity(0)),'free GiB',round(shutil.disk_usage('/kaggle/working').free/2**30,2),'existing',P('/kaggle/working/visual2/V058').exists())
 print('checkpoint',len(list(P('/kaggle/input/datasets/nguynminhhiuu/clipvit32').rglob('ViT-B-32.pt'))))
 if shutil.which('nvidia-smi'):
  for key in ['gpu=index,name,memory.used,memory.total,utilization.gpu','compute-apps=pid,used_gpu_memory']:
   v=sp.run(['nvidia-smi','--query-'+key,'--format=csv,noheader,nounits'],capture_output=True,text=True);print(key,v.returncode,v.stdout.strip()[:290])
 else:print('no NVIDIA')
