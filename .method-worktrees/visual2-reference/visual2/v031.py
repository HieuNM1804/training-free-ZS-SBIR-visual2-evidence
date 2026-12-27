from audit_results import *
from zipfile import ZipFile
runs={'V001':('pilot1','context'),'V002':('pilot1','neuron'),'V003':('full1','reference'),'V004':('pilot2','influence')}
def summary(tag,run,branch):
 p=d/tag/run;full=tag=='V003';m='SR' if full else 'B';base='CLIP' if full else 'SR'
 rows=[];ex=[];tie=[];cost=[];diag=[]
 with ZipFile(p/'results.zip') as a:
  assert a.testzip() is None
  for f in a.namelist():assert a.read(f)==(p/f).read_bytes(),f
 for i in (1,2):
  u=p/f'split{i}';z=load(p,i);x=np.load(max((d/f'V003/full1/split{i}').glob('*.npz')));ix=z['index']; assert np.array_equal(x['path'][ix],z['path']);np.testing.assert_array_equal(x['metrics'][ix],z['metrics'][:,:7]); M=list(z['modes']);b=M.index(m);s=M.index(base);k=0 if i==1 else 2
  a=z['metrics'].astype('d')*100;names=read(u/'check.json')['names'];assert (len(x['path']),len(names))==[(14179,25),(12694,21)][i-1]
  for f in sorted((u/'proof').glob('*-?.json')):
   for name,t in read(f)['checks'].items():
    if not t['native']['exact']:tie.append(f'Ext‑{i} {f.name} {name} Δmax={t["max_abs"]} {t["native"]}')
  if not full:
   assert len(ix)==12*len(names)
   table(u/'triples.csv',['sketch','positive','negative','old_SR','new_B'],([path,*pair,*val] for path,pairs,vals in zip(z['path'],z['sample'],z['margins'][:,[s,b]]) for pair,val in zip(pairs.T,vals.T)))
   for j,(aa,bb) in enumerate(z['comps']):
    n,g,h=z['deep'][:,j].sum(0);v=z['top_delta'][:,j].sum(0);diag.append([i,M[aa],M[bb],int(n),g/n,h/n,*v,*z['mass'][:,j].mean(0)*100,*z['late'][:,[aa,bb]].mean(0)*100,*z['source'][:,[aa,bb],9].mean(0)*100,*z['source'][:,[aa,bb],6:8].mean(0).ravel()])
  pairs=z['trans'] if full else z['pairs'][:,1,0];tr=pairs.sum(0);q=a[:,b,k]-a[:,s,k];r=read(u/'index.json')['ready'];cost.append([i,r['seconds'],r['peak'],*np.quantile(z['dt']*1000,[.5,.95]),read(u/'done.json')['seconds']]);print(tag,i,'matched',len(ix),'ties',len(tie))
  for label,j in [('tăng nhiều nhất',q.argmax()),('giảm nhiều nhất',q.argmin())]:ex.append([i,label,z['path'][j],a[j,s,k],a[j,b,k],pairs[j,0,2],pairs[j,2,0]])
  counts=[int((q>0).sum()),int((q==0).sum()),int((q<0).sum())]
  summ=list(csv.DictReader((u/'summary.csv').read_text('utf-8-sig').splitlines()))
  eff=list(csv.DictReader((u/'paired.csv').read_text('utf-8-sig').splitlines()))
  rows.extend([f'## Ext‑{i} · {len(q)} sketch · {len(names)} lớp · {r["photos"]} photo','',f'{base} → {m} sửa {tr[0,2]:,} cặp, phá {tr[2,0]:,} cặp. Có {tr[1].sum()+tr[:,1].sum()-tr[1,1]:,} cặp hòa ít nhất một phía. Số truy vấn tăng, bằng, giảm lần lượt là {counts}.','','|Cấu hình|AP toàn bảng|P@100|AP@200|P@200|CI95 chỉ số chính|','|---|---:|---:|---:|---:|---:|'])
  for x in summ:rows.append('|'+x['mode']+'|'+'|'.join('%.4f'%float(x[k0]) for k0 in ['ap_all','p100','ap200','p200'])+'|[%.3f, %.3f]|'%(float(x['lo']),float(x['hi'])))
  rows+=['',f'|{m} trừ|Δ chính|CI95|Lớp thắng|Khoảng bỏ mỗi lớp|','|---|---:|---:|---:|---:|']
  for x in eff:
   if x['a']==m and x['b']!=m:rows.append('|{b}|{diff:+.3f}|[{lo:+.3f}, {hi:+.3f}]|{wins:.0f}|[{min_leave:+.3f}, {max_leave:+.3f}]|'.format(**{a:float(v) if a not in ['a','b'] else v for a,v in x.items()}))
  rows+=['',f'[Theo lớp]({run}/split{i}/classes.csv) · [Bỏ từng lớp]({run}/split{i}/leave.csv) · [Cách ly]({run}/split{i}/proof/result.json) · [Theo truy vấn]({run}/split{i}/{max(u.glob("*.npz")).name})','']
 table(p/'cost.csv',['split','index_s','peak_index_bytes','p50_ms','p95_ms','worker_eval_s'],cost)
 table(p/'examples.csv',['split','case','sketch',base,m,'fix','harm'],ex)
 if diag:table(p/'diagnostics.csv','split old new deep_count margin_old margin_new in200 out200 recovered damaged recovered_other damaged_other recovered_deep damaged_deep lost_tail_old lost_tail_new src10_old src10_new pos_old neg_old pos_new neg_new'.split(),diag)
 findings={'V031':'**Loại V031.** Chỉ đổi value đạt 68,109 mAP@all và 69,677 mAP@200. Trên cùng mẫu, cao hơn CLIP 39,769 và 33,229 điểm, cao hơn SR 0,834 và 1,609. So V016 là −0,129 [−1,181 đến 0,930] và +0,898 [−0,068 đến 1,947]. Thắng 11/25 và 11/21 lớp. So QprojSR đạt −0,142 và +1,063. Chưa đủ bền trên cả hai tập.\n\nSo V016, ảnh đúng khác nguồn vào/ra top 200 là 3.446/3.320 và 2.921/2.547. Riêng nguồn là 5/5 và 7/2. Khối lượng AP ngoài nguồn sửa/phá toàn bảng 4,538/5,531 và 5,732/5,292 điểm. Biên trung bình đúng ngoài nguồn trừ sai giảm 0,0080 và 0,0084. [Phân tích](rank_loss.csv) · [Mã](rank_loss.py) · [Các bản vẽ khác](other_drawings.csv) · [Chọn sau chấm](opportunity.csv).\n\nBothPaths lặp lại tín hiệu từ V030 MeanOnly ở Ext‑2 với +1,326 [0,291 đến 2,442] so V016, hơn B 0,428 [0,043 đến 0,796], nhưng Ext‑1 chỉ −0,149 [−1,168 đến 0,886] so V016. Tương tác trên AP là 0,031 [−0,016 đến 0,089] và 0,034 [−0,044 đến 0,113]. Chưa chứng minh hiệp đồng giữa key và value. Cần định lượng liệu lợi ích chủ yếu nằm ở hạng đầu. [Kiểm định](cross_metric.csv) · [Mã](cross_metric.py).', 'V001':'Cắt đáp ứng tại patch trung bình làm ảnh âm tăng điểm nhanh hơn ảnh đúng. Loại. V002 kiểm tra tác động hẹp hơn ở kênh riêng. Lỗi kiểm tra ban đầu do chặn giao tiếp nội bộ CUDA đã sửa trước pilot.', 'V002':'B thua đối chứng khớp góc ở Ext‑1. Việc một kênh vừa ghi vừa thay đổi attention không giải thích được lợi ích. Loại. Kiểm chứng lại các mốc trên toàn tập ở V003.','V003':'Giữ SR và Psham làm mốc thăm dò. Chênh lệch giữa hai cách đọc có CI chứa 0. Tái lập bảy hàng, không đề xuất cơ chế mới. V004 kiểm tra ảnh hưởng của từng patch.','V004':'Tăng biên ở nhóm lỗi sâu nhưng không giảm lỗi toàn tập pilot. Loại. Kiểm tra khả năng tín hiệu chung bị mất khi chiếu sang không gian cuối. Xem amendment.md và pilot1/failure.log về sửa số học cho đối chứng.'}
 header=[f'# {tag} · '+('Tái lập toàn tập' if full else 'Pilot trên toàn gallery'),'',findings[tag],'',f'[Kế hoạch](plan.md) · [Mã]({run}/code.tgz) · [Chi phí]({run}/cost.csv) · [Ví dụ]({run}/examples.csv) · [Biên nhận]({run}/receipt.sha256)','',f'Nhánh `research/visual2-{branch}`. Bảy mốc trùng với V003 trên từng ID đã đối chiếu. Chỉ số chính là mAP@all ở Ext‑1 và mAP@200 ở Ext‑2. CI bootstrap 10.000 lần theo lớp, seed 42. Cả hai tập đã dùng để phát triển. Chi phí tính cho toàn bộ các hàng cùng lượt, không suy thành độ trễ riêng của B. Ví dụ chọn hai cực trị sau khi chấm.','']
 if not full:header+=[f'[Biên, ảnh nguồn, top 200 và phần AP mất]({run}/diagnostics.csv). Các tệp triples.csv trong từng split dùng 16 cặp ngẫu nhiên ngoài nguồn mỗi sketch. Q và P so với FP. CQ và CP thay riêng từng phía so với CLS. Novelty chưa xác lập.','']
 (p.parent/'README.md').write_text('\n'.join(header+rows+['## Sai khác thứ hạng khi đổi gallery','']+(tie or ['Không ghi nhận trên mẫu kiểm tra 512 photo.'])),encoding='utf8')
summary('V031','pilot1','gate-readout')
