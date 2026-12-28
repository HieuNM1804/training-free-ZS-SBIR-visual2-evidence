# V096 · Phương sai riêng của từng patch trước MLP10

**Loại.** Mẫu phát triển 39 gồm 300 và 252 sketch, toàn gallery 17.100 và 12.552 photo. Hai T4, train.ipynb offline, seed 42. TU khóa. CI95 từ bootstrap ghép theo lớp 10.000 lần.

|Phép đo|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|B chỉ sketch|69,542|65,808|
|Chỉ photo|70,147|66,728|
|Cả hai|69,008|66,294|
|B − CLIP|+39,518|+30,037|
|B − QprojSR|−0,971 [−2,426 đến +0,203]|−0,595 [−1,999 đến +0,683]|
|B − QprojSham|−0,896|−0,707|
|B − trung bình phương sai|−0,296 [−0,723 đến +0,080]|−0,154 [−0,809 đến +0,349]|

So QprojSR, B thắng 10/25 và 11/21 lớp. Bỏ từng lớp còn −1,169 đến −0,474 và −0,812 đến −0,234. Top 200 ngoài nguồn vào/ra 4.530/5.118 và 3.327/3.668 lượt. Số cặp sửa/hỏng 35.615.733/26.706.689 và 21.984.203/16.007.072. Ext‑1 P@100 đạt 77,240 và mAP@200 đạt 77,826. Ext‑2 P@200 đạt 62,948.

So QprojSR, nhóm ảnh đúng ngoài nguồn ban đầu ở hạng 201–1.000 mất 0,944 và 0,800 APall. Nhóm sau 1.000 thu 0,338 và 0,438 APall nhưng cả hai CI chứa 0. Tính theo các ảnh nằm sau 1.000 ở từng bảng riêng, phần mất APall giảm so Equal là −0,197 và +0,171. Khớp 755/756 kiểm tra thứ tự, một lượt CP đổi hai vị trí ngoài top 200. Bốn chỉ số khớp. Chưa xác nhận mới.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_variance.py) · [Phương sai](conditional.csv) · [Thứ tự](order.csv) · [Phân rã](rank_cost.csv) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv)
