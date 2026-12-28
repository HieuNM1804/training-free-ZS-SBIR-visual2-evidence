# V097 · Vị trí tương đối khi đọc patch

**Loại.** Pilot 300 và 252 sketch, đủ 17.100 và 12.552 photo, train.ipynb offline, 2 T4, seed 42. TU khóa. CI95 bootstrap ghép theo lớp 10.000 lần.

|Phép đo|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|B hai phía|69,635|67,320|
|Q chỉ sketch|70,513|66,403|
|P chỉ photo|69,778|66,947|
|B − CLIP|+39,612|+31,549|
|B − QprojSR|−0,877 [−1,396 đến −0,387]|+0,917 [0,063 đến 1,717]|
|B − QprojSham|−0,802 [−1,287 đến −0,356]|+0,804 [−0,120 đến 1,685]|
|B − P|−0,143 [−0,447 đến 0,237]|+0,373 [−0,304 đến 1,199]|

So QprojSR, B thắng 8/25 và 17/21 lớp. Bỏ từng lớp còn −0,960 đến −0,750 và +0,752 đến +1,169. P@100 và mAP@200 Ext‑1 là 78,700 và 79,326. P@200 Ext‑2 là 64,306. Riêng chuẩn hóa photo tăng 0,543 mAP@200 Ext‑2. Chưa tách được lợi ích ghép bố cục. Đề xuất kiểm soát chuẩn ở V098. Chưa xác nhận mới.

Top 200 ngoài nguồn vào/ra 7.459/7.320 và 4.702/4.374. Số cặp sửa/hỏng 14.917.643/22.878.524 và 9.780.331/14.466.628. Nhóm sau hạng 1.000 ban đầu mất 0,206 và 0,157 APall. Khớp 756/756 kiểm tra thứ tự.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_layout.py) · [Tách hiệu](decompose.csv) · [Thứ tự](order.csv) · [Phân rã](rank_cost.csv) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv)
