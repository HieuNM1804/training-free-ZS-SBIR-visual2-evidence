from submit import pre,run,d,time,sys
name=sys.argv[1];assert name.isalnum()
s=run(pre+f'D=D/{name!r}\n'+"""assert D.is_dir()
print('cpus',len(os.sched_getaffinity(0)))
print(sp.check_output(['nvidia-smi','--query-gpu=index,name,utilization.gpu,memory.used','--format=csv'],text=True))
for i in (1,2):
 p=D/f'split{i}';print(i,len(list(p.glob('proof/*exit.json'))),[x.name for x in p.glob('*.json')],(D/f'log{i}').read_text()[-300:])
""",'V040 status');print(s);(d/name/('snapshot-'+str(time.time_ns())+'.log')).write_text(s,encoding='utf8')
