from pathlib import Path as P
import hashlib,json,numpy as np
r=P('ket-qua/visual-2/V003/full1');digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert digest(r/'results.zip')==(r/'receipt.sha256').read_text().split()[0]
rows=['# Giới hạn khi chọn giữa bảy hàng V003','', 'Hậu kiểm với nhãn sau khi chấm. Chọn riêng từng sketch bằng đáp án cho giá trị lớn nhất có thể khi chỉ chọn một trong bảy bảng xếp hạng đã chốt. Không dùng để suy luận, không phải giới hạn của CLIP hay của phương pháp mới. Khoảng bootstrap theo lớp, giữ nguyên mọi truy vấn của từng lớp, 10.000 lần seed 42.','','|Split|N|Trung bình cực đại|CI95|Dưới 80 ở cả bảy|Dưới 50 ở cả bảy|Phần mất từ nhóm dưới 50|','|---|---:|---:|---:|---:|---:|---:|']
for i in (1,2):
 u=r/f'split{i}';f=max(u.glob('*.npz'));assert digest(f)==json.loads(f.with_suffix('.json').read_bytes())['sha'];z=np.load(f);x=z['metrics'].astype(float)[:,:,[0,2][i-1]]*100;y=z['label'];N=len(x);assert x.shape==([14179,12694][i-1],7) and len(set(z['path']))==N
 a=x.max(1);n=np.bincount(y);C=len(n);b=np.random.default_rng(42).multinomial(C,[1/C]*C,size=10000);lo,hi=np.quantile((b@np.bincount(y,weights=a))/(b@n),[.025,.975]);share=(100-a[a<50]).sum()/(100-a).sum();rows.append(f'|Ext‑{i}|{N}|{a.mean():.5f}|[{lo:.3f}, {hi:.3f}]|{(a<80).sum()}|{(a<50).sum()}|{share:.2%}|');print(i,z['modes'],z['trans'].sum(0))
print('\n'.join(rows));p=r.parent/'bound.md';txt='\n'.join(rows)+'\n';assert not p.exists() or p.read_text('utf8')==txt;p.write_text(txt,encoding='utf8')
