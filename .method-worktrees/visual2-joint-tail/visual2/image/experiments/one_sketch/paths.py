"""V106 with exact P120 controls. Matched readouts from one frozen pass."""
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
    stem=history[1] if query else blocks[0](start)
    priors=[]
    ref=start[:1,:1]
    for i in range(10):
        ref=blocks[i](ref)
        priors.append(ref)
    def edit(mode):
        y=stem
        for j,token in enumerate(priors,1):
            block=blocks[j]
            z=block.ln_1(y)
            delta=shift(block,z,token,mode,perm)
            msg=attend(block,z,delta)
            h=y+msg
            if j==10 and not query:
                def ctx(a):return f(y+block.mlp(block.ln_2(y+a)))
                return toward(f(h+block.mlp(block.ln_2(h))),ctx(msg),ctx(t.cat([msg[:1],msg[1:][perm]],0)))
            y=h+block.mlp(block.ln_2(h))
        return isolate(f(y),linear(y[0]))[0]
    main=edit('spatial')
    if query:
        null=edit('null')
        angle=toward(proj,main,null)
        assert ((proj*(angle-main)).sum(-1).abs()<2.e-6).all()
        feats.extend([main,null,angle,edit('reverse'),edit('mean'),edit('full')])
    else:feats.append(main)
    neg=message(pool(-route(z),table))
    anchor=proj if query else feats[5]
    residual=anchor-(anchor*neg).sum(-1,True)*neg
    feats.append(t.where(residual.norm(dim=-1,keepdim=True)>1e-6,F.normalize(residual,dim=-1),anchor))
    return t.stack(feats,1)

def shift(block,z,token,mode,perm):
    wq,wk,_=block.attn.in_proj_weight.chunk(3)
    bq=block.attn.in_proj_bias[:768]
    q=F.linear(z[1:],wq,bq).reshape(49,-1,12,64)
    diff=F.linear(block.ln_1(token)-z[:1],wk).reshape(1,-1,12,64)
    d=(q*diff).sum(-1).permute(1,2,0)/8
    if mode=='full':return d
    mean=d.mean(-1,True)
    if mode=='mean':return mean.expand_as(d)
    a=d-mean
    if mode=='null':return a[:,:,perm]
    if mode=='reverse':return -a
    assert mode=='spatial'
    return a

def attend(block,z,d):
    mask=F.pad(d.reshape(-1,49,1),(0,49,1,0))
    return block.attn(z,z,z,attn_mask=mask,need_weights=False)[0]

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
        (8,5),(8,5),(2,8),(8,0),(0,8),(2,3),(9,5),(10,5),(11,5),(2,3),
        (2,5),(2,4),(12,5),(8,8),(13,5),(14,9))
def compare(photos,q):
    return t.stack([(photos[:,j]*q[i]).sum(-1) for i,j in PAIRED])
