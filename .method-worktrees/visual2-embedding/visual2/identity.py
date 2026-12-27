from submit import *
import submit as S
import shutil
base=d/'control';base.mkdir()
x=home/'control';src=x/'image'
assert sha((d/'pilot1/code.tgz').read_bytes())==json.loads((d/'pilot1/launch.json').read_bytes())['sha']
with tarfile.open(d/'pilot1/code.tgz') as a:
 for k in a.getnames():
  if k.endswith('.py'):
   path=x/k;path.parent.mkdir(parents=True,exist_ok=True);path.open('xb').write(a.extractfile(k).read())
(base/'plan.md').open('x',encoding='utf8').write('Kiểm tra V014. Trên 512 ảnh và hai sketch kiểm thử mỗi split, đường tính bỏ phép chiếu phải khớp FP từng bit. Giữ sáu ca cách ly. So toàn bộ bảng điểm với V014 đã lưu. Không chấm thêm phương pháp.')
p=src/'experiments/one_sketch/paths.py';s=p.read_text();s=s.replace('        h=t.cat((v.class_embedding','        if Q is None:p=content\n        h=t.cat((v.class_embedding').replace('purged=c-(c@Q)@Q.T','purged=c if Q is None else c-(c@Q)@Q.T').replace('    corrected=projected(basis)','    assert t.equal(projected(None),base), "identity mismatch"\n    corrected=projected(basis)');assert 'identity mismatch' in s;p.write_text(s)
p=src/'run.py';s=p.read_text().split('from experiments.one_sketch.path_pairs')[0]+"""
ref=root.parents[1]/'pilot1'/out.name/'proof'
files=sorted(proof.glob('*.npy'))
assert len(files)==9 and {f.name for f in files}=={f.name for f in ref.glob('*.npy')}
hashlist={}
for f in files:
 a=np.load(f);b=np.load(ref/f.name);np.testing.assert_array_equal(a,b)
 hashlist[f.name]=e.digest(f.read_bytes())
e.save(out/'done.json',dict(scores=hashlist,proof=json.loads((proof/'result.json').read_bytes()),identity_exact=True,devices=os.environ['CUDA_VISIBLE_DEVICES']))
print('complete',flush=True)
""";p.write_text(s);S.home=x;S.d=base;S.submit('identity1')
