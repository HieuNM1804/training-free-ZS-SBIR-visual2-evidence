# V101 · Đổi hướng và độ lớn query từng head

**Loại B.** Mẫu 39 gồm 300 và 252 sketch trên 17.100 và 12.552 photo. Hai T4, train.ipynb offline, seed 42, TU khóa. CI95 ghép theo lớp 10.000 lần. Bảy hàng khớp bốn chỉ số từng truy vấn V067.

|Hướng và độ lớn|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|NP, tự nhiên cả hai|64,362|62,576|
|B, hướng cố định|67,690|63,638|
|Reverse, độ lớn cố định|65,408|63,199|
|FP, cố định cả hai|68,820|64,170|
|B chỉ sketch, giữ FP photo|67,986|63,480|
|B chỉ photo, giữ FP sketch|68,597|64,301|
|B − CLIP|+37,667|+27,866|
|B − QprojSR|−2,822 [−4,664 đến −1,129]|−2,765 [−5,299 đến −0,289]|
|B − QprojSham|−2,747 [−4,612 đến −1,022]|−2,878 [−5,522 đến −0,289]|

B − Reverse đạt +2,282 [−0,214 đến 4,788] và +0,439 [−1,974 đến 3,093]. FP − B đạt +1,130 [0,491 đến 1,762] và +0,532 [−0,631 đến 1,757]. Hai dự đoán chưa đạt. Riêng sketch, phục hồi độ lớn query cố định tăng 0,834 và 0,690. Cần lặp trên nguồn khác. Chưa xác nhận mới.

So QprojSR thắng 5/25 và 6/21 lớp. Bỏ từng lớp còn −3,222 đến −2,217 và −3,306 đến −2,135. P@100 và mAP@200 Ext‑1 là 75,847 và 76,339. P@200 Ext‑2 là 60,022. Top 200 ngoài nguồn vào/ra 7.815/9.246 và 5.558/7.368. Sửa/hỏng 36.137.728/60.729.538 và 28.930.654/37.933.025 cặp. Hai lượt đổi thứ tự ngoài top 200, mọi chỉ số khớp.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_factor.py) · [Tách hiệu](factors.csv) · [Thứ tự](order.csv) · [Hạng](crossings.csv) · [Chi phí](pilot1/cost.csv)
