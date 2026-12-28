"""V092 with exact P120 controls. Matched readouts from one frozen pass."""
import torch as t
import torch.nn.functional as F
def center(x):return x-x.mean(-1,keepdim=True)

@t.inference_mode()
def encode(v,rgb,perm,query=False,trace=False):
    seq=v.conv1(rgb).flatten(2).transpose(1,2)
    content=seq
    seq=t.cat((v.class_embedding.expand(len(seq),1,-1),seq),1)
    seq=v.ln_pre(seq+v.positional_embedding).permute(1,0,2)
    blocks=v.transformer.resblocks
    assert len(blocks)==12 and seq.shape[0]==50
    start=seq;history=[start]
    for i in range(10):
        if query or i==9:
            z1=blocks[i]
            pre=seq+z1.attention(z1.ln_1(seq))
            if i==9:before10=seq;after10=pre
            seq=pre+z1.mlp(z1.ln_2(pre))
            if query:history.extend([pre,seq])
        else:seq=blocks[i](seq)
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
    states=spin(after10,seq,perm,query)
    def edit(patches):
        y=t.cat([seq[:1],patches.transpose(0,1)],0)
        if query:
            y=layer(y)
            return isolate(f(y),linear(y[0]))[0]
        a1=layer.attention(layer.ln_1(y))
        def ctx(h):return f(y+layer.mlp(layer.ln_2(y+h)))
        return toward(f(y+a1+layer.mlp(layer.ln_2(y+a1))),ctx(a1),ctx(t.cat([a1[:1],a1[1:][perm]],0)))
    changed=edit(states[0])
    if query:
        null=edit(states[1])
        angle=toward(proj,changed,null)
        assert ((proj*(angle-changed)).sum(-1).abs()<2.e-6).all()
        feats.extend([changed,null,angle,edit(states[2]),edit(states[3]),changed,edit(states[4]),edit(states[5]),edit(states[6])])
    else:feats.extend([changed]*6)
    out=t.stack(feats,1)
    if not trace:return out
    assert query
    a=angles(t.stack(history+[prev,u],dim=0)[:,1:].permute(2,0,1,3))
    # One-way diagnostic, never enters a score.
    return out,matched(a)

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
        (8,5),(8,5),(2,8),(8,0),(0,8),(2,3),(9,5),(10,5),(11,5),(2,3),(2,5),(2,4),(12,5),(8,8),(14,5),(15,5),(16,5))
def compare(photos,q):
    return t.stack([(photos[:,j]*q[i]).sum(-1) for i,j in PAIRED])



def graph(perm):
    i=t.arange(49,device=perm.device)
    d=(i[:,None]//7-i//7).abs()+(i[:,None]%7-i%7).abs()
    g=(d==1)
    return t.stack([g,g[perm][:,perm],d!=0]).float()

def angles(x):
    v=F.normalize(center(x),dim=-1)
    return (v@v.transpose(-1,-2)).clamp(-1,1).acos()

def spin(before,after,perm,query):
    x=F.normalize(center(before[1:].transpose(0,1)),dim=-1)
    y=after[1:].transpose(0,1)
    norm=center(y).norm(dim=-1,keepdim=True)
    avg=lambda u:F.normalize(u.mean(1,True),dim=-1)
    a=avg(x); b=avg(F.normalize(center(y),dim=-1))
    dot=lambda a,b:(a*b).sum(-1,True)
    c=dot(a,b).clamp(-1,1); u=b-c*a
    sn=u.norm(dim=-1,keepdim=True); h=F.normalize(u,dim=-1)
    def rot(s):
        p=dot(x,a); q=dot(x,h)
        z=x+((c-1)*p-s*q)*a+((c-1)*q+s*p)*h
        return t.where(sn>1e-5,z,x)
    restore=lambda z:y.mean(-1,True)+norm*z
    changed=rot(sn)
    def polar(z):
        p=dot(z,b); h=z-p*b
        return t.atan2(h.norm(dim=-1,keepdim=True),p),F.normalize(h,dim=-1)
    alpha,old=polar(changed)
    beta,new=polar(F.normalize(center(y),dim=-1))
    def make(theta,direction):
        z=theta.cos()*b+theta.sin()*direction
        return restore(t.where(direction.norm(dim=-1,keepdim=True)>.99,z,F.normalize(center(y),dim=-1)))
    main=make(alpha,new)
    if not query:return (main,)
    # Short arcs with the same chord from the true post-MLP patch.
    diff=alpha-beta
    radius=beta.sin()
    direction=old-dot(new,old)*new
    denom=direction.norm(dim=-1,keepdim=True)
    ok=(denom>1.e-4)&(radius>1.e-4)&(old.norm(dim=-1,keepdim=True)>.99)&(new.norm(dim=-1,keepdim=True)>.99)
    d=t.minimum(2*(diff*.5).sin().abs(),radius*(new-old).norm(dim=-1,keepdim=True))
    d=t.where(ok,d,t.zeros_like(d))
    theta=2*(d*.5).clamp(0,1).asin()*diff.sign()
    phi=2*(d*.5/radius.clamp_min(1.e-5)).clamp(0,1).asin()
    polar=t.where(ok,make(beta+theta,new),y)
    az=t.where(ok,make(beta,phi.cos()*new+phi.sin()*F.normalize(direction,dim=-1)),y)
    anchor=F.normalize(center(y),dim=-1)
    for q in (polar,az):
        assert ((F.normalize(center(q),dim=-1)-anchor).norm(dim=-1,keepdim=True)-d).abs().max()<2.e-5
    return main,make(beta+diff[:,perm],new),make(2*beta-alpha,new),make(beta,old),restore(changed),polar,az

def matched(a):
    g,_,full=graph(t.arange(49,device=a.device))
    i,j=g.nonzero(as_tuple=True)
    pre=a[:,:-1]; post=a[:,1:]; x=pre[:,:,i,j]; y=post[:,:,i,j]
    dev=(pre[:,:,i,:]-x.unsqueeze(-1)).abs().masked_fill((full-g)[i]==0,10.)
    k=dev.argmin(-1,True)
    near=lambda v:v[:,:,i,:].gather(-1,k).squeeze(-1)
    u=near(pre); v=near(post); dist=(x-u).abs(); close=dist<=.01
    vals=[x,y,x-y,u,v,dist,close.float(),(x-y)*close,(u-v)*close]
    return t.stack([z.mean(-1) for z in vals],-1).reshape(len(a),22,3,3)
