# V086 · Phân phối lại attention dành cho CLS ở block 11

**Loại.** Mẫu 39, 300 và 252 sketch với toàn gallery. Seed 42, hai T4, TU khóa. Bootstrap ghép theo lớp 10.000 lần.

|Phép đo|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|B cả hai miền|65,949|64,742|
|Chỉ sketch|68,670|63,527|
|Chỉ photo|65,979|64,909|
|B − CLIP|+35,926|+28,971|
|B − FP|−2,871|+0,572|
|B − QprojSR|−4,564 [−6,382 đến −2,541]|−1,661 [−3,735 đến +0,272]|
|B − QprojSham|−4,489|−1,773|

So QprojSR thắng 5/25 và 7/21 lớp, bỏ từng lớp còn −5,219 đến −4,132 và −2,055 đến −0,980. Ngoài nguồn vào/ra top 200 là 10.232/11.277 và 7.511/8.402 lượt. Cặp sửa/hỏng 45.601.021/122.003.783 và 40.645.738/67.701.676. Ext‑1 P@100 76,693 và mAP@200 77,318. Ext‑2 P@200 61,843.

So FP, phần mất mAP@all sau hạng 1.000 tăng 3,167 và 2,132 điểm. Riêng sửa photo đã làm Ext‑1 giảm 2,841 mAP@all. CQ đổi hai vị trí ngoài top 200 khi tráo gallery Ext‑1, bốn chỉ số giữ nguyên. Chưa có lợi thế để nhận đóng góp mới.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_transition.py) · [Bảng](metrics_check.csv) · [Tính lại](metrics_check.py) · [Thứ tự](order.csv) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv) · [Biên nhận](pilot1/receipt.sha256)
