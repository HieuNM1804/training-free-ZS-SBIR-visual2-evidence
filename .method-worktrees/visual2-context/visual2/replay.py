from pathlib import Path as P
import json, numpy as np,hashlib,csv
p=P('ket-qua/visual-2/V001/pilot1');r=P('ket-qua/anh-anh/P120'); read=lambda f:json.loads(f.read_bytes());sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest();v=read(r/'validation.json');lookup={}
assert v['bundle']==sha(r/'visual.tgz') and v['plan']==sha(r/'plan.md')
for shard in v['shards']:
 for h,f in zip(shard['segments'],sorted((r/'segments'/str(shard['shard'])).glob('*.npz')),strict=True):
  meta=read(f.with_suffix('.json'));assert h==sha(f)==meta['sha'] and meta['gallery_sha']==v['gallery']; z=np.load(f);vals=np.stack([z[k] for k in ['ap_all','p100','ap200']],-1);lookup.update(zip(z['sketches'],vals))
assert len(lookup)==v['N']==14179
x=np.load(p/'split1/00300.npz');ids=x['path'];assert sha(p/'code.tgz')==read(p/'launch.json')['sha'];assert read(p/'split1/index.json')['rgb']==v['gallery'];old=np.array([lookup[k] for k in ids])[:,[0,1,2,3,4,6,9]];delta=np.abs(x['metrics'][:,:7,:3]-old);print('ref',delta.max((0,2)));(p/'replay.json').write_text(json.dumps(dict(sha=v['bundle'],ids=len(ids),max_abs=delta.max(0).tolist(),full=len(lookup),gallery=v['gallery'],modes=x['modes'][:7].tolist())))
for fi in (p/'split1/00300.npz',p/'split2/00252.npz'):
 z=dict(np.load(fi));q=z['pairs'][:,1,0].sum(0);print(fi,q);print('mass',z['mass'][:,1].mean(0),'deep',z['deep'][:,1].sum(0),'hits',z['top_delta'][:,1].sum(0),'margins',z['margins'].mean((0,2)));print('source',z['source'][:,[5,7],:9].mean(0));print('SR better classes',[(u,round(float(d),3))for u,d in zip(read(fi.parent/'check.json')['names'],(z['metrics'][:,7,0]-z['metrics'][:,5,0]).reshape(-1,12).mean(1)) if d>0]);
