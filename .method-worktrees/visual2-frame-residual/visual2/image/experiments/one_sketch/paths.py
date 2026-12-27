"""V056 with exact P120 controls. Matched readouts from one frozen pass."""
import torch as t
import torch.nn.functional as F
def center(x):return x-x.mean(-1,keepdim=True)

@t.inference_mode()
def encode(v,rgb,perm,query=False):
    seq=v.conv1(rgb).flatten(2).transpose(1,2)
    content=seq
    seq=t.cat((v.class_embedding.expand(len(seq),1,-1),seq),1)
    seq=v.ln_pre(seq+v.positional_embedding).permute(1,0,2)
    blocks=v.transformer.resblocks
    assert len(blocks)==12 and seq.shape[0]==50
    start=seq
    for i in range(10):
        seq=blocks[i](seq)
        if i==7: e8=seq
        if i==8: e9=seq
    b=blocks[10]
    a=b.attention(b.ln_1(seq))
    prev=seq+a
    update=b.mlp(b.ln_2(prev))
    u=prev+update
    b=blocks[11]
    norm=b.ln_1(u)
    first=u+b.attention(norm)
    native=first+b.mlp(b.ln_2(first))
    def read(x):
        return F.normalize(v.ln_post(x)@v.proj,dim=-1)
    def final(x):
        return read(x+b.mlp(b.ln_2(x)))
    x=u[1:].transpose(0,1)
    z=norm[1:].transpose(0,1)
    att=b.attn
    wq,wk,wv=att.in_proj_weight.chunk(3)
    bq,_,bv=att.in_proj_bias.chunk(3)
    W=att.out_proj.weight
    n=len(z)
    init=v.ln_pre(v.class_embedding+v.positional_embedding[0])
    q0=F.linear(b.ln_1(init),wq,bq).reshape(12,64)
    bank=t.einsum('hc,hcw->hw',q0,wk.view(12,64,768))/8
    def route(x):
        return F.linear(x,bank).transpose(1,2)
    def values(x):
        return F.linear(x,wv).reshape(n,49,12,64).transpose(1,2)
    def pool(logit,table):
        return (logit.softmax(-1).unsqueeze(-2)@table).squeeze(-2).flatten(-2)
    def message(x):
        return F.normalize((center(F.linear(x,W))*v.ln_post.weight)@v.proj,dim=-1)
    def ar(x):
        return final(u[0]+F.linear(x+bv,W,att.out_proj.bias))
    q=F.linear(norm[0],wq,bq).reshape(n,12,64)
    key=F.linear(z,wk).reshape(n,49,12,64).transpose(1,2)
    natural=(q.unsqueeze(-2)@key.transpose(-1,-2)).squeeze(-2)/8
    base=route(z)
    table=values(z)
    original=pool(natural,table)
    fp=pool(base,table)
    def linear(y):
        return (center(y)*v.ln_post.weight)@v.proj
    dn=F.linear(original+bv,W,att.out_proj.bias)
    df=F.linear(fp+bv,W,att.out_proj.bias)
    raw=linear(u[0])
    # Keep the integer batch size used by values().
    unit=lambda x:F.normalize(x,dim=-1)
    base=message(fp)
    proj,sham=isolate(base,raw)
    layer=blocks[10]
    def f(y):
        zz=b.ln_1(y)[1:].transpose(0,1)
        return message(pool(route(zz),values(zz)))
    plain=layer.mlp(layer.ln_2(seq))
    off=f(seq+plain)
    context=f(seq+update)
    shuffled=t.cat([prev[:1],seq[1:]+a[1:][perm]],0)
    placebo=f(seq+layer.mlp(layer.ln_2(shuffled)))
    second=t.cat([prev[:1],seq[1:]+a[1:][perm.argsort()]],0)
    inv=f(seq+layer.mlp(layer.ln_2(second)))
    def swap(target,guide):
        y=toward(base,target,guide)
        assert ((base*(y-target)).sum(-1).abs()<2e-6).all()
        return y
    assert ((base*(proj-sham)).sum(-1).abs()<2.e-6).all()
    feats=[read(native[0]),base,proj,context,placebo,swap(context,placebo),swap(context,inv),sham]
    T=v.tight
    def lift(f):return F.linear(f,T)
    raw=lift(base)
    assert (raw@T-base).abs().max()<2e-6
    pulse=raw.relu().square()
    direct=unit(pulse)
    recon=unit(pulse@T)
    tail=unit(direct-lift(direct@T))
    null=unit((raw*v.signs).relu().square())*v.signs
    angle=toward(unit(raw.double()),unit(direct.double()),unit(null.double())).to(base.dtype)
    assert ((raw*(angle-direct)).sum(-1).abs()<2e-6).all()
    extra=lift(proj if query else context).relu().square()
    large=t.stack([direct,unit(raw),unit(lift(feats[0])),null,angle,tail,unit(extra)],1)
    assert (large.norm(dim=-1)-1).abs().max()<2e-6
    return t.stack(feats+[recon,unit(extra@T)],1),large

def rotate(x):
    return t.stack((-x[:,1::2],x[:,::2]),-1).flatten(1)

def isolate(f,r):
    unit=lambda x:F.normalize(x,dim=-1)
    dot=lambda x,y:(x*y).sum(-1,keepdim=True)
    x=unit(r)
    perp=f-dot(f,x)*x
    p=t.where(perp.norm(dim=-1,keepdim=True)>1e-6,unit(perp),f)
    j=rotate(x)
    y=j-dot(f,j)*f
    alt=t.where(y.norm(dim=-1,keepdim=True)>1e-6,unit(y),rotate(f))
    c=dot(p,f)
    return p,unit(c*f+(p-c*f).norm(dim=-1,keepdim=True)*alt)


def toward(base,target,mean):
    dot=lambda x,y:(x*y).sum(-1,True)
    c=dot(base,target)
    y=mean-dot(base,mean)*base
    tdir=t.where(y.norm(dim=-1,keepdim=True)>1.e-6,F.normalize(y,dim=-1),rotate(base))
    return F.normalize(c*base+(target-c*base).norm(dim=-1,keepdim=True)*tdir,dim=-1)

# Indices >= 10 denote a 3072-dimensional vector. Each score uses one dot product.
PAIRED=((0,0),(1,1),(2,1),(1,3),(1,4),(1,5),(1,6),
        (10,10),(10,11),(11,10),(10,12),(12,10),(2,3),(13,13),(14,14),(8,8),(15,15),(2,5),(2,4),(16,16),(9,9))

def compare(photos,q):
    def features(a):return a[0].unbind(1)+a[1].unbind(1)
    a,b=features(photos),features(q)
    return t.stack([(a[j]*b[i][0]).sum(-1) for i,j in PAIRED])

@t.inference_mode()
def frame(model):
    b=model.transformer.resblocks
    cen=lambda z:z-z.mean(-1,keepdim=True)
    a=b[11].attn
    D=cen(b[10].mlp.c_proj.weight.T)*b[11].ln_1.weight
    D=cen(D@a.in_proj_weight[1536:].T@a.out_proj.weight.T)*model.ln_post.weight
    D=F.normalize(D@model.proj,dim=-1).double().cpu()
    lam,V=t.linalg.eigh(D.T@D)
    assert lam.min()>0
    T=D@(V*lam.rsqrt())@V.T
    assert (T.T@T-t.eye(512)).abs().max()<1e-8
    model.tight=T.float().to(model.proj.device)
    model.signs=t.randint(2,(3072,),generator=t.Generator().manual_seed(42)).to(model.proj.device)*2-1
