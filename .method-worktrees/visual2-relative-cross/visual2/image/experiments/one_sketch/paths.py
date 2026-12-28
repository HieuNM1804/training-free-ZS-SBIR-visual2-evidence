"""V088 with exact P120 controls. Matched readouts from one frozen pass."""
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
    first=blocks[0]
    pos=v.positional_embedding[1:]
    e=center(center(pos-pos.mean(0))*v.ln_pre.weight)*first.ln_1.weight
    def invstd(x,ln):return t.rsqrt(center(x).square().mean(-1,True)+ln.eps)
    scale=invstd(content+pos,v.ln_pre)*invstd(start[1:].transpose(0,1),first.ln_1)
    att=first.attn
    U,V=F.linear(e,att.in_proj_weight[:1536]).reshape(49,2,12,64).permute(1,2,0,3).unbind()
    z0=first.ln_1(start)
    q0,k0,v0=F.linear(z0,att.in_proj_weight,att.in_proj_bias).reshape(50,n,3,12,64).permute(2,1,3,0,4).unbind()
    logits=(q0[:,:,1:]/8)@k0.transpose(-1,-2)
    cls=logits.softmax(-1)[...,:1]
    parts=cross(q0[:,:,1:],k0[:,:,1:],U,V,scale,perm if query else None)
    root=start[:1]+first.attention(z0)[:1]
    def edit(delta):
        patch=(logits[...,1:]+delta).softmax(-1)*(1-cls)
        h=(t.cat((cls,patch),-1)@v0).transpose(1,2).reshape(n,49,768)
        state=t.cat([root,start[1:]+att.out_proj(h).transpose(0,1)],0)
        y=state+first.mlp(first.ln_2(state))
        for j in range(1,10):y=blocks[j](y)
        if query:
            y=layer(y)
            return isolate(f(y),linear(y[0]))[0]
        a1=layer.attention(layer.ln_1(y))
        def ctx(h):return f(y+layer.mlp(layer.ln_2(y+h)))
        return toward(f(y+a1+layer.mlp(layer.ln_2(y+a1))),ctx(a1),ctx(t.cat([a1[:1],a1[1:][perm]],0)))
    changed=edit(parts[0])
    if query:
        null=edit(parts[1])
        angle=toward(proj,changed,null)
        assert ((proj*(angle-changed)).sum(-1).abs()<2.e-6).all()
        feats.extend([changed,null,angle,edit(-parts[0]),edit(parts[2]),changed])
    else:feats.extend([changed]*6)
    return t.stack(feats,1)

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
        (8,5),(8,5),(2,8),(8,0),(0,8),(2,3),(9,5),(10,5),(11,5),(2,3),(2,5),(2,4),(12,5),(8,8))
def compare(photos,q):
    return t.stack([(photos[:,j]*q[i]).sum(-1) for i,j in PAIRED])


def cross(q,k,U,V,scale,perm=None):
    # Offset d of a pair i,j is j minus i. Reverse the offset for valid endpoints.
    dev=q.device
    i=t.arange(49,device=dev)
    xy=t.stack([i//7,i%7],1)
    r=t.arange(169,device=dev)
    steps=t.stack([r//13,r%13],1)-6
    dst=xy[None]+steps[:,None]
    ok=((dst>=0)&(dst<7)).all(-1).to(q.dtype)
    start=ok/ok.sum(1,True)
    end=start.flip(0)
    d=xy[None]-xy[:,None]+6
    index=(d[...,0]*13+d[...,1]).expand(q.shape[0],q.shape[1],-1,-1)
    scale=scale[:,None]
    su=scale*U
    sv=scale*V
    cw=q-su
    dw=k-sv
    old=(su@dw.transpose(-1,-2)+cw@sv.transpose(-1,-2))/8
    def replacement(u,v):
        # Shape [batch, heads, offsets, keys] and [batch, heads, queries, offsets].
        qterm=((start@u)@dw.transpose(-1,-2)).gather(2,index)
        kterm=(cw@(end@v).transpose(-1,-2)).gather(3,index)
        return (scale*qterm+scale.transpose(-1,-2)*kterm)/8-old
    out=replacement(U,V)
    if perm is None:return (out,)
    return out,replacement(U[:,perm],V[:,perm]),-old
