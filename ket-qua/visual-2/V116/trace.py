from pathlib import Path as P
import hashlib,json,sys,io,tarfile,os
base=P('/kaggle/working/visual2/V116/pilot1')
part=int(sys.argv[1]);assert part in (1,2)
sha=lambda b:hashlib.sha256(b).hexdigest()
raw=(base/'code.tgz').read_bytes();assert sha(raw)=='6f95c32e1f812394a12c5fa114649d0505a3e9096bb64883edbc2c1b902358f4'
with tarfile.open(fileobj=io.BytesIO(raw)) as ar:
 for m in ar:
  if m.isfile():assert ar.extractfile(m).read()==(base/m.name).read_bytes()
script=base/'image/run.py';setup={'__file__':str(script)}
exec(script.read_text().split('from launch import')[0],setup)
assert setup['blocked_net']==['AF_INET','AF_INET6']
import torch as t,numpy as np
from experiments.one_sketch import evaluate as e, paths as u
from experiments.one_sketch.worker import VisionTransformer,CHECKPOINT_SHA,CLIP_MEAN,CLIP_STD
meta=json.loads((base/f'split{part}/check.json').read_bytes());sel=meta['selected']
files=sorted(map(P,e.data.collect_paths(e.INPUT,meta['names'],'sketch')[0]))
assert sha('\n'.join(p.relative_to(e.INPUT).as_posix() for p in files).encode())==meta['ids_sha'][1]
t.manual_seed(42);t.set_num_threads(1);t.backends.cuda.matmul.allow_tf32=False;t.backends.cudnn.allow_tf32=False
ck,=P('/kaggle/input/datasets/nguynminhhiuu/clipvit32').rglob('ViT-B-32.pt');assert sha(ck.read_bytes())==CHECKPOINT_SHA
v=VisionTransformer(224,32,768,12,12,512);v.load_state_dict({k[7:]:x for k,x in t.jit.load(str(ck),map_location='cpu').state_dict().items() if k.startswith('visual.')},strict=True);v=v.float().eval().requires_grad_(False).cuda()
mean,std=[t.tensor(x,device='cuda')[:,None,None] for x in (CLIP_MEAN,CLIP_STD)]
@t.inference_mode()
def one(rgb):
 assert rgb.shape==(224,224,3) and rgb.dtype==np.uint8
 x=(t.from_numpy(rgb.copy()).cuda().permute(2,0,1).contiguous()[None].float()/255-mean)/std
 s=v.conv1(x).flatten(2).transpose(1,2);s=v.ln_pre(t.cat((v.class_embedding.expand(1,1,-1),s),1)+v.positional_embedding).permute(1,0,2)
 blocks=v.transformer.resblocks;b=blocks[0];g=s+b.attention(b.ln_1(s));h=b.mlp.c_fc(b.ln_2(g));a=b.mlp.gelu(h)
 original=g+b.mlp.c_proj(a);assert t.equal(original,b(s))
 d=u.interaction(h[1:],b.mlp.c_fc(b.ln_2.bias));y=g+b.mlp.c_proj(t.cat([a[:1],a[1:]-d]))
 ctr=lambda a:a[1:]-a[1:].mean(0,True)
 norm=lambda a:a.double().norm()
 cos=lambda x,y:(x.double()*y.double()).sum()/(norm(x)*norm(y)).clamp_min(1.e-18)
 xx,yy=ctr(original),ctr(y)
 ph=u.exchange(original,y,'direction');rr=u.exchange(original,y,'radius')
 assert t.equal(ph[0],original[0]) and t.equal(rr[0],original[0])
 # same original unaltered patch reconstruction, in the real encoder
 idy=u.exchange(original,original,'direction')
 row=[norm(yy)/norm(xx),cos(xx,yy),norm(yy-xx)/norm(xx),norm(ctr(ph))/norm(xx),cos(ctr(rr),xx),norm(idy-original)/norm(original),norm(d)/norm(a[1:]-a[1:].mean(0,True))]
 xs=[original,y,ph,rr,idy]
 for j in range(11):
  if j:xs=[blocks[j](z) for z in xs]
  for z in xs[1:]:
   row.extend([cos(z[0],xs[0][0]),cos(ctr(z),ctr(xs[0])),norm(ctr(z))/norm(ctr(xs[0]))])
 return t.stack(row).cpu().numpy()
result=np.stack([one(e.pixels(files[i])) for i in sel]);assert np.isfinite(result).all()
np.savez_compressed('trace%d.npz'%part,metrics=result,index=np.array(sel))
print('OK',part,len(result),sha(P('trace%d.npz'%part).read_bytes()))
