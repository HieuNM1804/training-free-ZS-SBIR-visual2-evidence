# V085 · Hiệp phương sai giữa các head trên QprojSR

**Loại.** Mẫu 39, 300 và 252 sketch, toàn bộ gallery 17.100 và 12.552 photo. Hai T4, seed 42, bootstrap ghép 10.000 lần theo lớp, TU khóa.

|Phép đo|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|B, chỉ sửa sketch|70,573|67,014|
|Chỉ sửa photo|70,643|66,125|
|Sửa cả hai|70,677|66,756|
|B − CLIP|+40,549|+31,242|
|B − FP|+1,753|+2,843|
|B − QprojSR|+0,060 [−0,223 đến +0,329]|+0,610 [+0,189 đến +1,068]|
|B − QprojSham|+0,135 [−0,136 đến +0,406]|+0,498 [−0,027 đến +1,039]|

So QprojSR thắng 16/25 và 16/21 lớp. Bỏ từng lớp còn +0,016 đến +0,131 và +0,469 đến +0,688. Ngoài nguồn, số lượt đúng vào/ra top 200 là 1.276/1.235 và 1.181/871. Số cặp sửa/hỏng là 6.659.833/7.780.222 và 5.896.065/5.404.554. Ext‑1 P@100 78,363 và mAP@200 78,925. Ext‑2 P@200 64,246.

B chỉ hơn hiệp phương sai toàn phần 0,007 và 0,025. Không có bằng chứng về lợi thế riêng đủ lớn. V084 khi tráo gallery đổi hai vị trí ngoài top 200 ở B và Q trùng nhau. Điểm và bốn chỉ số khớp. V085 khớp cả thứ hạng.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_cross_head.py) · [Thứ tự](order.csv) · [Tính lại](check_order.py) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv) · [Biên nhận](pilot1/receipt.sha256)
