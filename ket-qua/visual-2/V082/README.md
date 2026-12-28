# V082 · Tách đường tự đọc và đường truyền sang token khác

**Loại B.** Trên 300 và 252 sketch của mẫu 39, toàn gallery, seed 42, hai T4, TU khóa. Bootstrap ghép theo lớp 10.000 lần. Các tên chỉ phần bị thay trong block 1. Giữ photo FP trừ khi ghi khác.

|Cấu hình|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|FP|68,820|64,170|
|B, truyền sang token khác|66,833|62,342|
|Reverse, tự đọc|68,518|64,339|
|Equal, cả hai đường|66,501|61,865|
|B chỉ phía photo|68,751|64,438|
|B ở cả hai phía|66,738|62,353|
|B − CLIP|+36,810|+26,570|
|B − QprojSR|−3,679 [−6,226 đến −1,294]|−4,061 [−6,929 đến −1,465]|
|B − QprojSham|−3,605|−4,174|

So QprojSR thắng 5/25 và 7/21 lớp. Bỏ từng lớp còn −4,280 đến −2,985 và −4,558 đến −3,388. Vào/ra top 200 ngoài nguồn 8.441/10.839 và 5.972/8.278. Cặp sửa/hỏng 41.547.262/76.462.030 và 32.594.866/42.927.806. P@100 và mAP@200 Ext‑1 đạt 74,077 và 74,804. P@200 Ext‑2 đạt 59,042.

Trong số lượt FP mất ở V081, 85,51% và 85,35% cũng mất khi chỉ sửa block 1. So với Equal, B chỉ khôi phục 14,28% và 16,30% số lượt đúng FP bị mất, dưới ngưỡng 50%. Reverse khôi phục 87,17% và 89,27%. Đếm theo ID ngoài nguồn. Chênh mAP B trừ Reverse có CI95 chứa 0 cả hai. Không suy ra tăng mAP từ tỷ lệ khôi phục.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_cross.py) · [Bảng](path_audit.csv) · [Tính lại](path_audit.py) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv) · [Biên nhận](pilot1/receipt.sha256)
