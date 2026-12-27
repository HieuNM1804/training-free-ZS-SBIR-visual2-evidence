from pathlib import Path as P
import json,hashlib,numpy as np,csv
r=P('ket-qua/anh-anh/P120');d=P('ket-qua/visual-2');p=d/'V003/full1';read=lambda f:json.loads(f.read_bytes());sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest();v=read(r/'validation.json');lookup={}
assert v['bundle']==sha(r/'visual.tgz') and v['plan']==sha(r/'plan.md')
for shard in v['shards']:
 for h,f in zip(shard['segments'],sorted((r/'segments'/str(shard['shard'])).glob('*.npz')),strict=True):
  meta=read(f.with_suffix('.json'));assert h==sha(f)==meta['sha'] and meta['gallery_sha']==v['gallery']; z=np.load(f);vals=np.stack([z[k] for k in ['ap_all','p100','ap200']],-1);lookup.update(zip(z['sketches'],vals))
assert len(lookup)==v['N']==14179
for i in (1,2):
 u=p/f'split{i}';z=dict(np.load(max(u.glob('*.npz'))));ids=z['path'];assert len(set(ids))==len(ids)==[14179,12694][i-1];a=z['metrics'];e={}
 if i==1:
  assert read(u/'index.json')['rgb']==v['gallery'];old=np.array([lookup[k] for k in ids])[:,[0,1,2,3,4,6,9]];e['P120']={'N':len(ids),'max_abs':np.abs(a[:,:,:3]-old).max(0).tolist()}
 for tag in ['V001','V002']:
  k=d/tag/'pilot1'/f'split{i}';x=dict(np.load(max(k.glob('*.npz'))));assert np.array_equal(ids[x['index']],x['path']);e[tag]={'N':len(x['index']),'max_abs':np.abs(a[x['index']]-x['metrics'][:,:7]).max(0).tolist()}
 (u/'replay.json').write_text(json.dumps(e,indent=2));print('replay',i,[(k,np.max(v['max_abs'])) for k,v in e.items()]);print((u/'summary.csv').read_text('utf-8-sig'));print('\n'.join(s for s in (u/'paired.csv').read_text().splitlines() if s.startswith(('SR,CLIP','Psham,CLIP','SR,Psham','IR,Psham','P01,Psham'))));print(read(u/'proof/result.json'))
print((d/'history.csv').read_text('utf-8-sig')[:240]);print([p.name for p in d.iterdir()]);
