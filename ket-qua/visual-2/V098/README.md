# V098 · Tách bố cục khỏi hệ số chuẩn hóa photo

**Loại.** Mẫu phát triển 39, 300 và 252 sketch trên 17.100 và 12.552 photo. Hai T4, train.ipynb offline, seed 42. TU khóa. CI95 ghép theo lớp 10.000 lần.

|Phép đo|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|B cả hai phía|70,287|66,335|
|Chỉ sketch|70,513|66,403|
|Chỉ photo|70,513|66,403|
|B − CLIP|+40,264|+30,564|
|B − QprojSR|−0,225 [−0,517 đến +0,113]|−0,068 [−0,682 đến +0,501]|
|B − QprojSham|−0,151 [−0,407 đến +0,146]|−0,181 [−0,814 đến +0,432]|
|B − V097|+0,652 [+0,252 đến +1,073]|−0,985 [−1,970 đến −0,069]|

So QprojSR thắng 5/25 và 7/21 lớp. Bỏ từng lớp còn −0,344 đến −0,160 và −0,195 đến +0,158. Ext‑1 P@100 đạt 78,300 và mAP@200 đạt 78,838. Ext‑2 P@200 đạt 63,857. Top 200 ngoài nguồn vào/ra 6.375/6.384 và 3.633/3.530. Số cặp sửa/hỏng 13.446.100/15.666.261 và 8.411.102/9.089.608. Đóng góp APall của ảnh ngoài nguồn ban đầu sau hạng 1.000 là −0,010 và +0,004.

Equal và Opposite tái tạo chính xác 4 chỉ số của V097 B và P trên 552 sketch. Với Ext‑2, riêng bố cục thay đổi −0,068, chuẩn hóa photo +0,543 và tương tác +0,441 [0,120 đến 0,890]. Có 747/756 kiểm tra thứ tự khớp hoàn toàn. Chín lượt đảo thứ tự khác ở các vị trí đồng điểm, hai lượt B của Ext‑2 lệch tối đa 0,00352 điểm AP@200. Thu nhỏ cosine tăng rủi ro làm tròn. Chưa xác nhận mới. Ở hạng 1.000, V097 mất ròng 2.018 và 1.003 lượt đúng ngoài nguồn, V098 mất 388 và 25 lượt so với QprojSR. Đây là thứ tự toàn bảng. [Bảng](crossings.csv) · [Mã](crossings.py).

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_lift.py) · [Tương tác](factorial.csv) · [Thứ tự](order.csv) · [Phân rã](rank_cost.csv) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv)
