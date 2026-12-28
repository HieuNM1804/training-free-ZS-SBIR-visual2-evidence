"""V082 with exact P120 controls. Matched readouts from one frozen pass."""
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
    start=seq;history=[start]
    for i in range(10):
        seq=blocks[i](seq)
        if query:history.append(seq)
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
    group=groups(content)
    active=(group.diagonal(dim1=-2,dim2=-1)<1).any(-1,True)
    def apply(kind):
        if not active.any():return base
        y=step(blocks[0],start,group,kind)
        for i in range(1,11):y=blocks[i](y)
        return t.where(active,f(y),base)
    changed=apply('cross')
    if query:
        null=apply('cycle')
        angle=t.where(active,toward(base,changed,null),base)
        feats.extend([changed,null,angle,apply('self'),apply('full'),changed])
    else:feats.extend([changed]*6)
    return t.stack(feats,1)

def groups(content):
    a=(t.cdist(content,content,p=float('inf'))==0).to(content.dtype)
    return a/a.sum(-1,True)

def cycle(g):
    i=t.arange(g.shape[-1],device=g.device)
    dist=(i[None,:]-i[:,None]-1)%len(i)
    return t.where(g>0,dist,len(i)).argmin(-1)

def step(block,y,g,kind):
    a=block.attn;u=block.ln_1(y);n=u.shape[1]
    q,k,v=F.linear(u,a.in_proj_weight,a.in_proj_bias).view(50,n,3,768).unbind(2)
    v0=v[1:].transpose(0,1);avg=g@v0
    heads=lambda z:z.reshape(50,n,12,64).permute(1,2,0,3)
    if kind=='full':
        o=F.scaled_dot_product_attention(heads(q),heads(k),heads(t.cat([v[:1],avg.transpose(0,1)])))
    else:
        D=avg-v0
        if kind=='cycle':D=D.gather(1,cycle(g).unsqueeze(-1).expand_as(D))
        D=heads(t.cat([t.zeros_like(v[:1]),D.transpose(0,1)]))
        A=(heads(q)@heads(k).transpose(-1,-2)/8).softmax(-1)
        o=F.scaled_dot_product_attention(heads(q),heads(k),heads(v))
        o=o+A.masked_fill(t.eye(50,device=g.device,dtype=t.bool)^(kind=='self'),0)@D
    z=y+a.out_proj(o.permute(2,0,1,3).reshape(50,n,768))
    return z+block.mlp(block.ln_2(z))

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

PAIRED=((0,0),(1,1),(2,1),(1,3),(1,4),(1,5),(1,6),
        (8,1),(8,1),(1,8),(8,0),(0,8),(2,3),(9,1),(10,1),(11,1),(2,3),(2,5),(2,4),(12,1),(8,8))
def compare(photos,q):
    return t.stack([(photos[:,j]*q[i]).sum(-1) for i,j in PAIRED])
