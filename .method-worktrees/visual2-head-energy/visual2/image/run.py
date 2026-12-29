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
used=np.empty(0,dtype=int)
for trial in range(39):
    selected=np.concatenate([np.sort(rng.choice(np.setdiff1d([i for i,p in enumerate(queries) if p.parent.name==c],used),12,replace=False)) for c in names])
    assert not np.intersect1d(selected,used).size
    used=np.union1d(used,selected)
def source_key(t):
    return t.parent.name,re.sub(r'-[0-9]+$','',t.stem)
held={source_key(queries[q]) for q in selected}
sample=[]
for c in names:
    pool={}
    for i,path in enumerate(queries):
        if path.parent.name==c and source_key(path) not in held:pool.setdefault(source_key(path),[]).append(i)
    keys=sorted(pool)
    sample.extend(sorted(rng.choice(pool[keys[j]]) for j in rng.choice(len(keys),12,replace=False)))
selected=np.array(sample,dtype=int)
prior={source_key(queries[q]) for q in selected}
held.update(prior)
sample=[]
for c in names:
    pool={}
    for i,path in enumerate(queries):
        if path.parent.name==c and source_key(path) not in held:pool.setdefault(source_key(path),[]).append(i)
    keys=sorted(pool)
    sample.extend(sorted(rng.choice(pool[keys[j]]) for j in rng.choice(len(keys),12,replace=False)))
selected=np.array(sample,dtype=int)
prior={source_key(queries[q]) for q in selected}
held.update(prior)
sample=[]
for c in names:
    pool={}
    for i,path in enumerate(queries):
        if path.parent.name==c and source_key(path) not in held:pool.setdefault(source_key(path),[]).append(i)
    keys=sorted(pool)
    sample.extend(sorted(rng.choice(pool[keys[j]]) for j in rng.choice(len(keys),12,replace=False)))
selected=np.array(sample,dtype=int)
chosen={source_key(queries[q]) for q in selected}
assert len(chosen)==len(selected) and not chosen.intersection(held)
phmap={(p.parent.name,p.stem):i for i,p in enumerate(photos)}
assert len(phmap)==len(photos)
info=dict(names=names,nphoto=len(photos),nquery=len(queries),seed=42,selected=selected.tolist(),denied=blocked_net,torch=t.__version__,numpy=np.__version__,ids_sha=[e.digest('\n'.join(ids(ls)).encode()) for ls in (photos,queries)],config=e.digest((root/'lock92.json').read_bytes()))
e.save(out/'check.json',info)
print('coverage',info,flush=True)
proof=out/'proof';proof.mkdir()
if part==2:
    e.ext1_paths=lambda n,full:(photos,queries)
    e.COVERAGE={'sketch':12694,'photo':12552}
audit.run(root,lock,proof)
print('audit ok',flush=True)

from experiments.one_sketch.path_pairs import source_scores
from collections import defaultdict
from importlib.metadata import version
def joint_counts(raw,pos,neg,src,rank):
    ids=[17,1,2,5,18,21,22,23,24,25]
    g=np.ascontiguousarray(raw[ids][:,neg]);n=len(pos)
    out=np.zeros((2,3,2,3,5),np.float64)
    for i in range(0,n,48):
        p=pos[i:i+48];q=raw[ids][:,p,None]
        lo=q[0]<g[0];hi=q[0]>g[0]
        for j in range(1,10):
            lo&=q[j]<g[j];hi&=q[j]>g[j]
        rs=rank[17,p];which=(rs>200).astype(int)+(rs>1000)+3*(p==src)
        for j,mask in enumerate([lo,hi]):
            for h,idx in enumerate([7,14,15]):
                ranks=rank[idx,p];above=rank[idx,neg]<ranks[:,None]
                flip=mask&(~above if j==0 else above)
                c=mask.sum(1);a=flip.sum(1);weight=a/(n*(rs if j==0 else ranks))
                vals=[c,a,weight,((raw[idx,p,None]==raw[idx,neg])&mask).sum(1),c/(n*rs)]
                for k,v in enumerate(vals):out[:,h,j,:,k]+=np.bincount(which,weights=v,minlength=6).reshape(2,3)
    return out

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
    comps=[(0,7),(5,7),(5,12),(5,13),(5,4),(1,7),(5,8),(5,9),(5,14),(7,13),(2,7),(3,7),(4,7),(12,7),(15,7),(16,7),(17,7),(18,7),(19,7),(20,7),(12,13),(12,15),(12,16),(20,1),(20,15),(17,8),(17,9),(32,19),(29,19),(26,8),(37,1),(38,39),(40,41),(42,43)]
    width=int(t.bincount(gallery).max())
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
        margins=raw[:,sample[0]]-raw[:,sample[1]]
        # Exact sign transitions in cosine space for each positive, separate from KD ranks.
        crosses=[];mass=[];tails=[];changes=[];examples=[]
        for a,b in comps:
            v=measure(raw[[a,b]],rel); assert v.sum()==R*len(neg)
            nonsrc=pos!=src;deep=(rr[a]>1000)&nonsrc
            crosses.append(np.stack([v.sum(0),v[nonsrc].sum(0),v[deep].sum(0)]))
            weight=v[:,0,2]/(R*rr[a]);damage=v[:,2,0]/(R*rr[b]);mass.append([weight.sum(),damage.sum(),weight[nonsrc].sum(),damage[nonsrc].sum(),weight[deep].sum(),damage[deep].sum()])
            changes.append([(taken[b]&~taken[a]).sum(),(taken[a]&~taken[b]).sum()])
            # Negative above a deep positive. Prefix sums give all paired margins.
            ix=neg[np.argsort(-raw[a,neg])]; k=np.searchsorted(-raw[a,ix],-raw[a,pos[deep]])
            tails.append([k.sum(),*[np.sum(raw[l,pos[deep]].astype('d')*k-np.r_[0.,raw[l,ix].cumsum(dtype='d')][k]) for l in (a,b)]])
        # For each relevant photo, the same ID is followed across both rankings.
        def migration(a,b):
            cut=lambda t:(t>200).astype(int)+(t>1000).astype(int)
            group=9*(pos==src)+3*cut(rr[a])+cut(rr[b])
            tab=lambda x:np.bincount(group,weights=x,minlength=18)
            counts=lambda y:np.searchsorted(-raw[y,ids],-raw[y,pos])
            def against(y,idx,k):
                return np.r_[0.,raw[y,idx].cumsum(dtype='d')][k]
            ids=neg[np.argsort(-raw[a,neg])];k=counts(a)
            dp=raw[b,pos].astype('d')-raw[a,pos].astype('d')
            dn=against(b,ids,k)-against(a,ids,k)
            trans=measure(raw[[a,b]],rel)
            np.testing.assert_array_equal(trans[:,0,:].sum(1),k)
            good=trans[:,0,2];bad=trans[:,2,0]
            before=rr[a]-rr[a].argsort().argsort()-1
            after=rr[b]-rr[b].argsort().argsort()-1
            fixed=good/(R*rr[a]);harmed=bad/(R*rr[b])
            # Symmetric change in numerator and change in rank weight, KD ranks.
            rate=(before-after)*(1/rr[a]+1/rr[b])/(2*R)
            denom=(before+after)*(1/rr[a]-1/rr[b])/(2*R)
            gain=loss[a]-loss[b]
            np.testing.assert_allclose(rate+denom,gain,atol=1.e-12)
            out=np.stack([tab(x) for x in (np.ones(R),loss[a],loss[b],gain,rate,denom,good,bad,fixed,harmed,k,k*dp,dn,raw[a,pos],raw[b,pos],rr[a],rr[b])],axis=1)
            assert out[:,0].sum()==R and out[9:,0].sum()==1
            np.testing.assert_allclose(out[:,3].sum(),metrics[b,0]-metrics[a,0],atol=1.e-6)
            return out.reshape(2,3,3,-1)
        shift=np.stack([migration(12,b) for b in (16,7,15,17,18,13,14)])
        ranks=np.pad(rr[[17,7,2,5,1,18,8,20]],((0,0),(0,width-R))).astype(np.uint16)
        row=dict(joint=joint_counts(kd.numpy(),pos,neg,src,rank),base_sha=e.digest(raw[:21].tobytes()),positive_ranks=ranks,score_change=np.max(np.abs(raw[7]-raw[1])),top_ids=top[[12,7,17,13,14,1,19,15]].astype(np.uint16),shift=shift,vs_strong=migration(17,7),index=qi,label=label,path=ids([query])[0],src=src,score_sha=e.digest(raw.tobytes()),dt=dt,metrics=metrics,source=source,loss=loss.sum(1),late=(loss*(rr>1000)).sum(1),hits=counts,pairs=crosses,mass=mass,top_delta=changes,deep=tails,sample=sample,margins=margins)
        return row
    def commit(j, row):
        for key,val in row.items(): rec[key].append(val)
        if (j+1)%60==0 or j+1==len(selected):
            q=out/f'{j+1:05d}.npz';np.savez_compressed(q,**rec,shifts=shifts,comps=comps,modes=modes,photo_labels=gallery.numpy(),factor=factor,peak=peak)
            e.save(q.with_suffix('.json'),dict(sha=e.digest(q.read_bytes()),n=j+1,seconds=time.monotonic()-start));print('sealed',j+1,flush=True)
    peak=np.zeros(n,dtype=np.float32);factor=peak.copy()
    shifts=np.zeros((5,3,n),np.float64)
    todo=deque()
    def collect():
        j, task=todo.popleft()
        commit(j, task.result())
    with ThreadPoolExecutor(max_workers=2) as cpu:
        for j,qi in enumerate(selected):
            query=queries[qi]
            scores,dt=e.request(w,query,(m,n))
            # Evaluator only. Scores already returned by independent retrieval.
            x=scores[12].numpy();bn=scores[7].numpy();take=np.abs(x)>peak
            factor[take]=bn[take]/x[take];peak[take]=np.abs(x[take])
            rel=gallery.numpy()==names.index(query.parent.name)
            src=phmap[query.parent.name,re.sub(r'-[0-9]+$','',query.stem)]
            for slot,idx in enumerate((17,7,13,14,15)):
                delta=scores[2].numpy().astype(float)-scores[idx].numpy()
                shifts[slot,0,rel]+=delta[rel]
                shifts[slot,1+names.index(query.parent.name)%2,~rel]+=delta[~rel]
            pos=np.flatnonzero(rel);neg=np.flatnonzero(~rel)
            sample=np.array([rng.choice(pos[pos!=src],size=16),rng.choice(neg,size=16)])
            if len(todo)==2:collect()
            todo.append((j,cpu.submit(finish,qi,query,scores,dt,sample)))
        while todo:collect()
    w.stdin.close(); assert w.wait(timeout=40)==0
e.save(out/'done.json',dict(n=len(selected),seconds=time.monotonic()-start,mean=t.tensor(np.array(rec['metrics'])).mean(0).tolist(),config=info['config']))
print('complete',flush=True)
