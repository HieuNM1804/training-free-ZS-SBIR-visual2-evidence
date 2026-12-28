from pathlib import Path as P
import sys,torch as t
base=P(__file__).resolve().parents[3]/'.method-worktrees/visual2-query10-relay/visual2/image/experiments/one_sketch'
sys.path.insert(0,str(base));from visual import VisionTransformer;import paths
# Random test weights check algebra only. No dataset or benchmark scores.
t.set_num_threads(3); t.manual_seed(42)
v=VisionTransformer(224,32,768,12,12,512).eval().requires_grad_(False)
perm=t.randperm(49);rgb=t.randn(2,3,224,224)
with t.inference_mode():
 a=paths.encode(v,rgb,perm);assert a.shape==(2,14,512)
 for j in (9,10):t.testing.assert_close((a[:,j]*a[:,1]).sum(1),(a[:,8]*a[:,1]).sum(1),atol=2e-6,rtol=0)
 t.testing.assert_close(a[:,11],a[:,1],rtol=0,atol=1e-6)
 # Recompute block 10 with a single substituted query and native blocks 11+FP.
 def replace(module,args):
  q,k,val=args[:3];s=v.ln_pre(v.class_embedding+v.positional_embedding[0]);q=q.clone();q[0]=v.transformer.resblocks[9].ln_1(s);return (q,k,val)
 hook=v.transformer.resblocks[9].attn.register_forward_pre_hook(replace)
 ref=paths.encode(v,rgb,perm)[:,1];hook.remove()
 t.testing.assert_close(a[:,8],ref,atol=1e-5,rtol=0); print('equivalent',float((a[:,8]-ref).abs().max()))
 x=paths.encode(v,rgb[:1],perm,True)[0];t.testing.assert_close(a[0],x,rtol=0,atol=2.e-5)
 assert paths.compare(a,x).shape==(21,2);print('21 cosine modes OK')
