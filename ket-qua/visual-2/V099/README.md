# V099 · Khoảng cách tới patch cùng hướng

**Loại.** Mẫu 39 gồm 300 và 252 sketch, toàn gallery 17.100 và 12.552 photo. Hai T4, train.ipynb offline, seed 42, TU khóa. CI95 ghép theo lớp 10.000 lần.

|Phép đo|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|B chỉ sketch|70,667|66,880|
|Chỉ photo|70,725|66,419|
|Cả hai|70,869|66,940|
|B − CLIP|+40,644|+31,108|
|B − QprojSR|+0,155 [−0,096 đến 0,429]|+0,477 [0,055 đến 0,905]|
|B − QprojSham|+0,229 [−0,010 đến 0,500]|+0,364 [−0,123 đến 0,860]|

So QprojSR thắng 15/25 và 14/21 lớp. Bỏ từng lớp còn +0,084 đến +0,214 và +0,373 đến +0,595. P@100 và mAP@200 Ext‑1 đạt 78,580 và 79,187. P@200 Ext‑2 đạt 64,147. Ngoài nguồn vào/ra top 200 là 1.129/989 và 962/703, top 1.000 là 1.006/962 và 1.051/866. Sửa/hỏng 6.841.459/7.285.921 và 5.299.729/5.073.835 cặp. Khớp 756/756 kiểm tra thứ tự. Chưa xác lập tính mới.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_distance.py) · [Thứ tự](order.csv) · [Phân rã](rank_cost.csv) · [Chuyển hạng](crossings.csv) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv)
