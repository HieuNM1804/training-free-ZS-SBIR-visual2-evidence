"""One-way photo ingestion, then one RGB in and one score table out."""
from pathlib import Path
import ctypes as ct
import errno, json, os, struct, sys, time
import torch as t
import tabulate
import numpy as np
import cv2

from torch.nn.functional import normalize
from .visual import VisionTransformer
from tf_sbir.data import CLIP_MEAN, CLIP_STD
from hashlib import sha256
CHECKPOINT_SHA='40d365715913c9da98579312b702a82c18be219cc2a73407c4526f58eba950af'
PIXELS = 224 * 224 * 3
from .paths import encode,compare,static_axis
MODES=['CLIP','FP','Qproj','P01','Psham','SR','IR','B','Q','P','CQ','CP','V016','Null','Angle','Reverse','Identity','QprojSR','QprojSham','FAR','QprojNewP','V104','V105','V107','V108','V110','NN0_FAR', 'NF0_FAR', 'FN0_FAR', 'AR_FAR', 'NF1_FAR', 'FN1_FAR', 'AR', 'NF0', 'FN0', 'NF1', 'FN1', 'NP', 'NP_FAR', 'FP_FAR', 'NNlin', 'FFlin', 'NNlin_FAR', 'FFlin_FAR','FAR_NN0', 'FAR_NN1', 'FAR_NF0', 'FAR_NF1', 'FAR_FN0', 'FAR_FN1', 'FAR_FF0', 'FAR_NG0', 'NG0_FAR', 'FAR_NG1', 'NG1_FAR', 'FAR_NR0', 'NR0_FAR', 'FAR_NR1', 'NR1_FAR', 'FAR_FG0', 'FG0_FAR', 'FAR_FG1', 'FG1_FAR', 'FAR_FR0', 'FR0_FAR', 'FAR_FR1', 'FR1_FAR']
def restrict():
    # Only the worker itself. All model, CUDA and Python resources are warm.
    lib = ct.CDLL('libseccomp.so.2')
    lib.seccomp_init.restype = ct.c_void_p
    ctx = ct.c_void_p(lib.seccomp_init(0x7fff0000))
    if not ctx: raise RuntimeError('seccomp_init')
    names = 'open openat openat2 creat socket connect execve execveat ptrace process_vm_readv pidfd_getfd io_uring_setup'.split()
    for name in names:
        number = lib.seccomp_syscall_resolve_name(name.encode())
        if number < 0 or lib.seccomp_rule_add(ctx, 0x50000 | errno.EACCES, number, 0):
            raise RuntimeError(name)
    if lib.seccomp_attr_set(ctx, 4, 1): raise RuntimeError('thread sync')
    if lib.seccomp_load(ctx): raise RuntimeError('seccomp_load')
    lib.seccomp_release(ctx)
    for path in ['/kaggle/input', '/proc/self/environ', '/kaggle/working', __file__]:
        try: os.open(path, os.O_RDONLY)
        except PermissionError: continue
        raise RuntimeError('read access after freeze')
    return names


def receive(n):
    raw = sys.stdin.buffer.read(n)
    if len(raw) != n: raise EOFError('short frame')
    return t.frombuffer(bytearray(raw), dtype=t.uint8).view(-1,224,224,3)


class Index:
    def __init__(self,model,count):
        self.visual=model
        self.axis=static_axis(model)
        self.mean,self.std=[t.tensor(x,device='cuda')[:,None,None] for x in (CLIP_MEAN,CLIP_STD)]
        # Keep photo batch sizes fixed, including a short last batch.
        self.perm=t.randperm(49,generator=t.Generator().manual_seed(42)).cuda()
        chunks=[]
        for i in range(0,count,64):
            n=min(64,count-i)
            raw=receive(PIXELS*n)
            if n<64:raw=t.cat([raw,raw[:1].expand(64-n,-1,-1,-1)])
            chunks.append(self.photos(self.rgb(raw))[:n])
        self.features=t.cat(chunks).contiguous()

    def rgb(self,x):
        return x.cuda().permute(0,3,1,2).contiguous().float()/255

    def encode(self,rgb):
        return encode(self.visual,(rgb-self.mean)/self.std,self.perm,self.axis)

    def scores(self,x):
        if x.shape!=(1,224,224,3) or x.dtype!=t.uint8:
            raise ValueError('exactly one RGB sketch')
        f=encode(self.visual,(self.rgb(x)-self.mean)/self.std,self.perm,self.axis,query=True)[0]
        return self.compare(f).contiguous().cpu()

    def photos(self,x):
        return self.encode(x)

    def compare(self,f):
        return compare(self.features,f)

@t.inference_mode()
def retrieve_one(sketch_rgb,index,frozen_config):
    if frozen_config != tuple(MODES) or sketch_rgb.shape!=(224,224,3) or sketch_rgb.dtype!=t.uint8:
        raise ValueError('one HWC sketch and locked config required')
    return index.scores(sketch_rgb.unsqueeze(0))

@t.inference_mode()
def main():
    start=time.monotonic()
    cv2.setNumThreads(1); t.manual_seed(42); t.set_num_threads(1)
    t.backends.cuda.matmul.allow_tf32=False
    t.backends.cudnn.allow_tf32=False
    ck,=Path('/kaggle/input/datasets/nguynminhhiuu/clipvit32').rglob('ViT-B-32.pt')
    if sha256(ck.read_bytes()).hexdigest()!=CHECKPOINT_SHA: raise ValueError('checkpoint')
    weights={k[7:]:v for k,v in t.jit.load(str(ck),map_location='cpu').state_dict().items() if k.startswith('visual.')}
    model=VisionTransformer(224,32,768,12,12,512)
    model.load_state_dict(weights,strict=True)
    del weights
    model=model.float().eval().requires_grad_(False).cuda()
    assert not any(p.requires_grad for p in model.parameters())
    n,=struct.unpack('<I',sys.stdin.buffer.read(4))
    index=Index(model,n)
    dummy=t.ones((1,224,224,3),dtype=t.uint8)
    index.scores(dummy).numpy().tobytes()
    meta=dict(modes=MODES,encoder="visual_only",photos=n,checkpoint=CHECKPOINT_SHA,device=t.cuda.get_device_name(),peak=t.cuda.max_memory_allocated(),seconds=time.monotonic()-start)
    meta['denied']=restrict()
    print(json.dumps(meta),flush=True)
    while header:=sys.stdin.buffer.read(4):
        size,=struct.unpack('<I',header)
        if size!=PIXELS:
            sys.stdin.buffer.read(size)
            print('REJECT',flush=True)
            continue
        sys.stdout.buffer.write(retrieve_one(receive(size)[0],index,tuple(MODES)).numpy().tobytes())
        sys.stdout.buffer.flush()

if __name__=='__main__': main()
