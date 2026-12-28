# V080 · Phân bố trọng số chung theo thứ hạng ở sketch

**Loại.** Giữ cách xếp patch riêng của mỗi head và gán trung bình 12 trọng số theo hạng trong một sketch. Mẫu 300 và 252 sketch, toàn gallery, hai T4, seed 42, bootstrap ghép 10.000 lần theo lớp. TU khóa.

|Phép đo|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|B chỉ đổi sketch|68,424|64,184|
|Chỉ đổi photo|68,749|64,247|
|Đổi cả hai|68,331|64,333|
|B − CLIP|+38,400|+28,412|
|B − FP|−0,396 [−0,931 đến +0,103]|+0,014 [−0,675 đến +0,708]|
|B − QprojSR|−2,089 [−3,861 đến −0,407]|−2,219 [−4,421 đến +0,065]|
|B − QprojSham|−2,014|−2,332|

So QprojSR thắng 7/25 và 6/21 lớp. Khi bỏ từng lớp, chênh lớn nhất vẫn là −1,539 và −1,780. CI95 so Null, Angle, Reverse và Equal đều chứa 0. So FP số ảnh đúng ngoài nguồn trong top 200 giảm ròng 84 và 106 lượt. So QprojSR số lượt vào/ra là 7.892/8.870 và 5.488/6.903. Cặp sửa/hỏng là 35.741.735/54.637.654 và 26.723.809/35.781.648. P@100 và mAP@200 Ext‑1 đạt 76,427 và 77,011. P@200 Ext‑2 đạt 60,817.

[Kế hoạch](plan.md) · [Kiểm thử](test_profiles.py) · [Mã](pilot1/code.tgz) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv) · [Biên nhận](pilot1/receipt.sha256)
