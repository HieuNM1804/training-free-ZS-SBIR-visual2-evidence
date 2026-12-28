# V078 · Tách thứ tự patch khỏi phân bố trọng số

**Loại giả thuyết thứ tự từ query cố định đủ giải thích lợi thế FP.** Với từng head, dùng thứ tự của một query để gán trọn dãy trọng số của query kia. Chạy trên mẫu 300/252 sketch và toàn gallery. Giữ nguyên thứ tự mẫu V067 để tính hiệu ghép. CI95 theo lớp, 10.000 lần, seed 42. TU khóa.

|Thứ tự và phân bố|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|FP, cố định cả hai|68,820|64,170|
|NP, tự nhiên cả hai|64,362|62,576|
|B, thứ tự cố định, phân bố tự nhiên|66,651|63,332|
|Reverse, thứ tự tự nhiên, phân bố cố định|66,556|63,634|
|Opposite, thứ tự từ phần hằng, phân bố FP|68,281|64,188|
|Null, tráo patch của FP|40,324|49,435|
|Equal, trung bình đều|34,041|40,367|

B trừ Reverse là +0,095 [−1,269 đến +1,537] và −0,302 [−2,204 đến +1,508]. FP trừ Opposite chỉ +0,539 [0,217 đến 0,867] và −0,018 [−0,556 đến 0,484]. Opposite vẫn cần phân bố từ FP. Tráo vị trí làm giảm mạnh nhưng chưa cô lập tính đặc thù của query khởi tạo.

B trừ CLIP là +36,627 và +27,560. B trừ QprojSR là −3,862 [−6,266 đến −1,602] và −3,072 [−6,307 đến +0,072], thắng 6/25 và 8/21 lớp. Khi bỏ từng lớp còn −4,410 đến −3,221 và −3,721 đến −2,205. Ảnh đúng ngoài nguồn trong top 200 giảm ròng 1.674 và 2.154 lượt. P@100 và mAP@200 Ext‑1 đạt 75,587 và 76,249. P@200 Ext‑2 đạt 59,335.

[Kế hoạch](plan.md) · [Hiệu ghép](order_audit.csv) · [Tính lại](order_audit.py) · [Kiểm thử](test_order.py) · [Mã](pilot1/code.tgz) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv) · [Biên nhận](pilot1/receipt.sha256)
