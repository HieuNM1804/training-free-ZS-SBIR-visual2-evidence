from pathlib import Path as P
import sys,os,time,json,hashlib,re
root=P(__file__).resolve().parent
sys.path[:0]=[str(root/'audit'),str(root)]
from guard import deny_ipc
import ctypes as c, socket, errno
# Allow CUDA local driver IPC at startup. Refuse creation of IP sockets in parent and children.
def offline():
    sec=c.CDLL('libseccomp.so.2');sec.seccomp_init.restype=c.c_void_p
    ctx=c.c_void_p(sec.seccomp_init(0x7fff0000));assert ctx
    class Cmp(c.Structure):
        _fields_=[('arg',c.c_uint),('op',c.c_uint),('a',c.c_uint64),('b',c.c_uint64)]
    for domain in (socket.AF_INET,socket.AF_INET6):
        assert sec.seccomp_rule_add_array(ctx,0x50000|errno.EACCES,sec.seccomp_syscall_resolve_name(b'socket'),1,c.byref(Cmp(0,4,domain,0)))==0
    assert sec.seccomp_load(ctx)==0
    sec.seccomp_release(ctx)
    for domain in (socket.AF_INET,socket.AF_INET6):
        try:socket.socket(domain)
        except PermissionError:continue
        raise RuntimeError('offline restriction not applied')
    return ['AF_INET','AF_INET6']
blocked_net=offline()
from launch import manifest,stage,launch,SHA
from experiments.one_sketch import evaluate as e
from experiments.one_sketch.strict86 import measure
import probe as audit
np,t=e.np,e.torch
t.set_num_threads(1)
part=int(sys.argv[1]); assert part in (1,2)
out=root.parent/f'split{part}'
out.mkdir()
lock=json.loads((root/'lock92.json').read_bytes());assert manifest(root)==lock
names=sorted(e.data.UNSEEN_CLASSES[f'sketchy_{part}'])
photos,queries=[sorted(map(P,e.data.collect_paths(e.INPUT,names,k)[0])) for k in ('photo','sketch')]
assert (len(names),len(photos),len(queries))==[(25,17100,14179),(21,12552,12694)][part-1]
if part==1: assert (photos,queries)==e.ext1_paths(names,True)
ids=lambda ps:[p.relative_to(e.INPUT).as_posix() for p in ps]
rng=np.random.default_rng(42)
selected=np.arange(len(queries))
phmap={(p.parent.name,p.stem):i for i,p in enumerate(photos)}
assert len(phmap)==len(photos)
info=dict(names=names,nphoto=len(photos),nquery=len(queries),seed=42,selected=selected.tolist(),denied=blocked_net,torch=t.__version__,numpy=np.__version__,ids_sha=[e.digest('\n'.join(ids(ls)).encode()) for ls in (photos,queries)],config=e.digest((root/'lock92.json').read_bytes()))
e.save(out/'check.json',info)
print('coverage',info['ids_sha'],flush=True)
proof=out/'proof';proof.mkdir()
if part==2:
    e.ext1_paths=lambda n,full:(photos,queries)
    e.COVERAGE={'sketch':12694,'photo':12552}
audit.run(root,lock,proof)
print('audit ok',flush=True)

from experiments.one_sketch.path_pairs import source_scores
from collections import defaultdict
from importlib.metadata import version
rec=defaultdict(list)
start=time.monotonic()
blocked=[e.INPUT/'sketch',e.INPUT,out/'check.json',root/'tf_sbir/data.py',root/'run.py']
modes=stage(root,out/'code',lock)
assert modes[5:8]==['SR','IR','B']
n=len(photos);m=len(modes)
with (out/'worker.stderr').open('xb') as err, launch(out/'code',out/'tmp',err,blocked) as (w,guard):
    ready,gh=e.index(w,photos)
    assert ready['modes']==modes and ready['checkpoint']==SHA
    e.save(out/'index.json',dict(ready=ready,rgb=gh,guard=guard,torchmetrics=version('torchmetrics'),fields=e.FIELDS))
    print('index ready',gh,ready['seconds'],flush=True)
    gallery=t.tensor([names.index(p.parent.name) for p in photos])
    from concurrent.futures import ThreadPoolExecutor
    from collections import deque
    edges=np.array([(17,15),(1,17),(16,15),(1,16),(1,0),(1,13),(1,14),(15,0)])
    left,right=edges.T
    def finish(qi,query,scores,dt,sample):
        raw=scores.numpy();label=names.index(query.parent.name);rel=gallery.numpy()==label
        src=phmap[query.parent.name,re.sub(r'-[0-9]+$','',query.stem)]
        metrics=e.evaluate(scores,label,gallery)
        kd=((scores+1)*.5).clamp(t.finfo(t.float32).eps,1.)
        order=kd.topk(n,sorted=True).indices.numpy();top=kd.topk(200,sorted=True).indices.numpy()
        source=source_scores(raw,kd.numpy(),order,rel,src)
        hits=rel[top];taken=np.zeros((m,n),bool);taken[np.arange(m)[:,None],top]=True;taken &=rel
        counts=hits.sum(1);ap200=((np.cumsum(hits,axis=1)*hits)/np.arange(1,201)).sum(1)/np.maximum(counts,1)
        np.testing.assert_allclose(ap200,metrics[:,2],atol=1.e-6,rtol=0)
        rank=np.empty_like(order);rank[np.arange(m)[:,None],order]=np.arange(1,n+1)
        pos=np.flatnonzero(rel);neg=np.flatnonzero(~rel);R=pos.size
        rr=rank[:,pos];loss=(rr-rr.argsort().argsort()-1)/rr/R
        np.testing.assert_allclose(loss.sum(1),1-metrics[:,0],atol=1.e-6,rtol=0)
        # Same 16 non-source positives and negatives per sketch for every mode.
        delta=raw[:,sample[0]]-raw[:,sample[1]]
        code=np.sign(delta).astype(np.int8)+1
        trans=(code[left]*3+code[right])
        changes=np.stack([(trans==i).sum(1) for i in range(9)],1)
        atsrc=taken[:,src].copy();taken[:,src]=False
        ch=taken[left]&~taken[right];lost=taken[right]&~taken[left]
        move=np.stack([ch.sum(1),lost.sum(1),(ch&(rank[right]>1000)).sum(1),(lost&(rank[left]>1000)).sum(1),atsrc[left]&~atsrc[right],atsrc[right]&~atsrc[left]],1)
        return dict(index=qi,label=label,score_sha=e.digest(raw.tobytes()),dt=dt,metrics=metrics,margin=delta.mean(1),changes=changes.astype(np.uint8),move=move.astype(np.int16),source_rank=source[:,0].astype(np.int32),loss_src=loss[:,np.searchsorted(pos,src)],loss_deep=(loss*(rr>1000)).sum(1))
    def commit(j, row):
        for key,val in row.items(): rec[key].append(val)
        if (j+1)%1000==0 or j+1==len(selected):
            q=out/f'{j+1:05d}.npz';np.savez_compressed(q,**rec,modes=modes,edges=edges)
            e.save(q.with_suffix('.json'),dict(sha=e.digest(q.read_bytes()),n=j+1,seconds=time.monotonic()-start));print('sealed',j+1,flush=True)
    todo=deque()
    def collect():
        j, task=todo.popleft()
        commit(j, task.result())
    with ThreadPoolExecutor(max_workers=2) as cpu:
        for j,qi in enumerate(selected):
            query=queries[qi]
            scores,dt=e.request(w,query,(m,n))
            rel=gallery.numpy()==names.index(query.parent.name)
            src=phmap[query.parent.name,re.sub(r'-[0-9]+$','',query.stem)]
            pos=np.flatnonzero(rel);neg=np.flatnonzero(~rel)
            sample=np.array([rng.choice(pos[pos!=src],size=16),rng.choice(neg,size=16)])
            if len(todo)==2:collect()
            todo.append((j,cpu.submit(finish,qi,query,scores,dt,sample)))
        while todo:collect()
    w.stdin.close(); assert w.wait(timeout=40)==0
e.save(out/'done.json',dict(n=len(selected),seconds=time.monotonic()-start,mean=t.tensor(np.array(rec['metrics'])).mean(0).tolist(),config=info['config']))
print('complete',flush=True)
