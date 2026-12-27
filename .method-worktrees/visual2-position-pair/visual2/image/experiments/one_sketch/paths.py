"""V052 with exact P120 controls. Matched readouts from one frozen pass."""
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
    if query:
        first_block=blocks[0]
        pos=v.positional_embedding[1:]
        pre=(content+pos).transpose(0,1)
        e=pospart(pre,start[1:],pos,v.ln_pre,first_block.ln_1)
        z0=first_block.ln_1(start)
        att0=first_block.attn
        qkv=F.linear(z0,att0.in_proj_weight,att0.in_proj_bias)
        qh,kh,vh=qkv.reshape(50,3,12,64).permute(1,2,0,3).unbind(0)
        logits=(qh/8)@kh.transpose(-1,-2)
        prior=position_logits(e,att0.in_proj_weight)
        marginal=prior.mean(1,keepdim=True)
        pair=prior-marginal
        h0=start+first_block.attention(z0)
        def edit(remove):
            a0=patch_weights(logits,remove)
            out=(a0@vh).transpose(0,1).reshape(49,1,768)
            x0=start[1:]+att0.out_proj(out)
            state=t.cat([h0[:1],x0],0)
            y=state+first_block.mlp(first_block.ln_2(state))
            for j in range(1,11):y=blocks[j](y)
            return isolate(f(y),linear(y[0]))[0]
        actual=edit(pair)
        null=edit(pair[:,perm,:][:,:,perm])
        angle=toward(unit(proj.double()),unit(actual.double()),unit(null.double())).to(proj.dtype)
        assert ((proj*(angle-actual)).sum(-1).abs()<2e-6).all()
        feats.extend([actual,null,angle,edit(-pair),edit(marginal)])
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
        (8,3),(8,1),(1,3),(8,0),(0,3),(2,3),(9,3),(10,3),(11,3),(12,3),(2,5),(2,4),(9,1),(11,1))

def compare(photos,q):
    return t.stack([(photos[:,j]*q[i]).sum(-1) for i,j in PAIRED])


def pospart(pre,after,pos,ln_pre,ln_attn):
    # Pass one additive component through both normalizations with observed scales.
    def part(x,component,ln):
        return center(component)*t.rsqrt(center(x).square().mean(-1,True)+ln.eps)*ln.weight
    delta=(pos-pos.mean(0,keepdim=True)).unsqueeze(1)
    return part(after,part(pre,delta,ln_pre),ln_attn)

def position_logits(e,w):
    q,k=F.linear(e,w[:1536]).reshape(49,2,12,64).permute(1,2,0,3).unbind(0)
    return (q/8)@k.transpose(-1,-2)

def patch_weights(logits,remove):
    r=logits[:,1:]
    orig=r.softmax(-1)
    cls=orig[:,:,:1]
    cond=(r[:,:,1:].double()-remove.double()).softmax(-1)
    return t.cat([cls,(cond*(1-cls.double())).to(r.dtype)],-1)
