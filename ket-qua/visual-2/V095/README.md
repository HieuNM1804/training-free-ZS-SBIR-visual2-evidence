# V095 · Mỗi head chọn một patch riêng

**Loại.** Pilot mẫu 39 với 300 và 252 sketch trên toàn gallery 17.100 và 12.552 photo. Hai T4, train.ipynb offline, seed 42. TU khóa.

|Phép đo|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|B, sửa sketch|68,728|64,040|
|Chỉ photo|68,647|66,774|
|Sửa cả hai|66,778|64,715|
|B − CLIP|+38,704|+28,269|
|B − QprojSR|−1,785 [−3,216 đến −0,429]|−2,363 [−3,606 đến −1,219]|
|B − QprojSham|−1,710|−2,476|
|B − Equal|−0,504|−0,442|

Bootstrap ghép theo lớp 10.000 lần. So QprojSR thắng 9/25 và 5/21 lớp. Bỏ từng lớp còn −2,004 đến −1,484 và −2,534 đến −2,042. Ngoài nguồn, top 200 vào/ra 4.268/5.212 và 2.343/3.551. Sửa/hỏng 24.657.920/27.508.024 và 13.284.340/15.778.931 cặp. P@100 và mAP@200 Ext‑1 đạt 76,727 và 77,170. P@200 Ext‑2 đạt 61,232.

Nhóm ảnh đúng ngoài nguồn sau 1.000 ban đầu đóng góp +0,198 và +0,002 APall, hai CI chứa 0. Nhóm 201–1.000 mất 1,281 và 1,431 APall. 755/756 kiểm tra thứ tự khớp hoàn toàn, một lượt Angle khác hai vị trí sau top 200, mọi chỉ số giữ nguyên. Chưa xác nhận mới.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_choice.py) · [Thứ tự](order.csv) · [Phân rã](rank_cost.csv) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv)
