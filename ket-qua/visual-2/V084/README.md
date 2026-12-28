# V084 · Hoán vị attention giữa các patch

**Loại.** Mẫu 39 gồm 300 và 252 sketch với toàn bộ 17.100 và 12.552 photo. Hai T4, seed 42, bootstrap ghép theo lớp 10.000 lần. TU khóa.

|Phép đo|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|B chỉ sửa sketch trên FP|67,970|62,934|
|Chỉ sửa photo|68,454|64,326|
|Cả hai|67,383|63,145|
|B − CLIP|+37,947|+27,162|
|B − FP|−0,850 [−1,329 đến −0,377]|−1,236 [−2,096 đến −0,447]|
|B − QprojSR|−2,542 [−4,192 đến −0,968]|−3,469 [−5,788 đến −1,130]|
|B − QprojSham|−2,468|−3,582|

So QprojSR thắng 6/25 và 5/21 lớp. Bỏ từng lớp còn −2,845 đến −2,047 và −4,076 đến −2,947. Top 200 ngoài nguồn vào/ra 7.855/9.106 và 5.507/7.476. Cặp sửa/hỏng 35.619.528/58.714.491 và 27.705.729/40.783.383. P@100 và mAP@200 Ext‑1 là 76,030 và 76,522. P@200 Ext‑2 là 59,714.

Đối chứng Reverse tăng 0,337 [0,050 đến 0,632] và 0,692 [0,223 đến 1,204] điểm so FP nhưng thấp hơn QprojSR 1,355 và 1,541. Phân tích hậu kiểm, chưa có bằng chứng cho đóng góp mới.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_cov.py) · [Bảng](reverse.csv) · [Tính lại](reverse.py) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv) · [Biên nhận](pilot1/receipt.sha256)
