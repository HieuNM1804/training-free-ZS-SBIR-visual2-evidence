from pathlib import Path as P
import csv,json,numpy as np,hashlib
r=P(__file__).resolve().parents[1]
rs=[j for j in csv.DictReader((r/'checked.csv').read_text('utf-8-sig').splitlines()) if j['run'] not in ('V003','V012') and j['run']<='V013']
assert len(rs)==11
out=['# Lớp khó có lặp lại trên mẫu mới?','','Hậu kiểm. Năm pilot đầu xác định 5 lớp có AP trung bình của SR thấp nhất. Sáu pilot sau chỉ giữ nguồn chưa có ở năm lượt đầu. Mỗi lớp có trọng số như nhau khi so nhóm. Đếm số lần lớp thuộc 5 lớp cuối trên mẫu gốc từng lượt. Chỉ dùng nhãn sau khi chấm. Các bản vẽ và cơ chế thử ở mỗi lượt khác nhau. Không đưa kết quả chọn nhóm vào mô hình.','']
for i in [1,2]:
 a=[];y=[];src=[];ids=[];per=[]
 for j in rs:
  d=r/j['run']/j['label']/f'split{i}';f=max(d.glob('*.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_bytes())['sha']
  z=np.load(f);names=json.loads((d/'check.json').read_bytes())['names'];assert z['modes'][5]=='SR'
  q=z['metrics'][:,5,(i-1)*2].astype(float)*100;l=z['label'];assert np.all(np.bincount(l)==12)
  per.append(np.bincount(l,q)/12);a.extend(q);y.extend(l);src.extend(z['src']);ids.extend(z['path'])
 assert len(ids)==len(set(ids));n=len(names)*12*5;src=np.array(src);a=np.array(a);y=np.array(y);k=(np.arange(len(a))>=n)&~np.isin(src,src[:n]);assert np.all(np.bincount(y[k])>0)
 train=np.mean(per[:5],0);test=np.bincount(y[k],a[k])/np.bincount(y[k]);g=train.argsort()[:5];h=train.argsort()[5:];freq=np.bincount(np.argsort(per)[:,:5].flatten(),minlength=len(names));b=test.argsort()[:5]
 out.extend([f'## Ext‑{i}','','Giữ %d sketch mới. Năm lớp đã chọn đạt %.2f, còn lại %.2f. Có %d/5 lớp lặp lại trong nhóm cuối.'%(k.sum(),test[g].mean(),test[h].mean(),len(set(g)&set(b))),'','|Lớp|5 pilot đầu|Nguồn mới|N mới|Số lượt ở nhóm cuối|','|---|---:|---:|---:|---:|'])
 for c in train.argsort():out.append(f'|{names[c]}|{train[c]:.2f}|{test[c]:.2f}|{sum(k&(y==c))}|{freq[c]}/11|')
 full=r/f'V003/full1/split{i}'
 assert names==json.loads((full/'check.json').read_bytes())['names']
 data=np.load(max(full.glob('*.npz')));assert data['modes'][5]=='SR'
 score=data['metrics'][:,5,(i-1)*2].astype(float)*100
 hit=np.isin(data['label'],g);ceiling=np.where(hit,100,score).mean()
 total_gap=80-score.mean();need=max(0.,80-ceiling);remaining=need/(1-hit.mean())
 potential=np.bincount(data['label'],100-score)/len(score)
 best=score.mean()+np.sort(potential)[-5:].sum()
 assert best+1e-9>=ceiling and np.isclose(score.mean()+potential[g].sum(),ceiling)
 out.extend(['',f'Giả định thay AP của {hit.sum()} truy vấn thuộc 5 lớp đã chọn bằng 100 và giữ nguyên các truy vấn khác trên toàn bộ V003. SR từ {score.mean():.4f} sẽ đạt {ceiling:.4f}. Còn thiếu {need:.4f} điểm, tương ứng {remaining:.4f} điểm trung bình trên các truy vấn còn lại. Nếu chọn lại 5 lớp theo tổng tổn thất lớn nhất sau chấm thì trần là {best:.4f}. Đây là phép tính phản thực, không phải kết quả chạy mô hình.',''])
(r/'V013/recurrence.md').write_text(chr(10).join(out),encoding='utf8');print(*[x for x in out if x.startswith('Giữ')],sep=chr(10))
