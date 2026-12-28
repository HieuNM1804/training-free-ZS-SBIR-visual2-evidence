# V100 · Trừ thiên lệch vị trí sau 11 block

**Loại.** Mẫu 39, 300 và 252 sketch trên 17.100 và 12.552 photo. Hai T4, train.ipynb offline, seed 42, TU khóa. Bootstrap ghép theo lớp 10.000 lần.

|Phép đo|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|B chỉ sketch|69,818|64,481|
|Chỉ photo|69,504|66,228|
|Cả hai|68,810|64,384|
|B − CLIP|+39,794|+28,710|
|B − QprojSR|−0,695 [−1,967 đến +0,399]|−1,922 [−2,739 đến −1,118]|
|B − QprojSham|−0,620 [−1,926 đến +0,482]|−2,034 [−2,860 đến −1,219]|

So QprojSR thắng 12/25 và 5/21 lớp. Bỏ từng lớp còn −0,913 đến −0,259 và −2,036 đến −1,756. Ext‑1 P@100 đạt 77,550 và mAP@200 đạt 78,227. Ext‑2 P@200 đạt 61,940. Top 200 ngoài nguồn vào/ra 4.001/4.429 và 2.789/3.637. Số cặp sửa/hỏng 23.897.187/37.168.319 và 15.594.368/19.604.507. Khớp 756/756 kiểm tra thứ tự. Chưa có bằng chứng tính mới.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_prior.py) · [Thứ tự](order.csv) · [Phân rã](rank_cost.csv) · [Chuyển hạng](crossings.csv) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv)
