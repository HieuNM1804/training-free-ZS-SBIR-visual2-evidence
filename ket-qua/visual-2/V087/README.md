# V087 · Kiểm tra trên nguồn khác mẫu 39

**Loại cả hai hướng.** 300 và 252 sketch, 12 ảnh nguồn riêng mỗi lớp. Không trùng sketch hoặc nguồn với mẫu 39 trong từng split. Gallery giữ nguyên, seed 42, hai T4, TU khóa. Cả hai mẫu đều dùng phát triển.

|Phép đo|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|29,805|35,803|
|FP|69,904|66,287|
|QprojSR|72,106|67,599|
|QprojSham|72,120|67,659|
|B là V085|72,389|68,294|
|B − QprojSR|+0,283 [+0,037 đến +0,553]|+0,695 [+0,192 đến +1,233]|
|B − QprojSham|+0,269 [−0,007 đến +0,574]|+0,635 [+0,017 đến +1,268]|
|V086|66,636|66,835|

B hơn CLIP 42,584 và 32,491 điểm. So QprojSR thắng 16/25 và 14/21 lớp. Bỏ từng lớp còn +0,212 đến +0,338 và +0,559 đến +0,784. Ảnh đúng ngoài nguồn vào/ra top 200 là 1.463/1.208 và 1.254/897 lượt. Sửa/hỏng 6.771.852/7.315.682 và 6.100.211/5.059.895 cặp. P@100 và mAP@200 Ext‑1 đạt 80,880 và 81,433. P@200 Ext‑2 đạt 65,177.

Tương quan giữa tăng AP chính V085 so QprojSR và tăng phần mất APall sau hạng 1.000 của V086 so FP là 0,060 và −0,004. Cả hai CI95 chứa 0. Phần mất sâu tăng 2,805 và 1,472 điểm, CI95 Ext‑2 chứa 0. Dừng hướng này.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_replay.py) · [Bảng](replicate.csv) · [Tính lại](replicate.py) · [Thứ tự](order.csv) · [Chi phí](pilot1/cost.csv)


Khoảng tin cậy 95% dùng bootstrap ghép theo lớp 10.000 lần. B chỉ hơn Equal 0,020 và 0,018 điểm. Chưa thể quy lợi ích cho việc cô lập các cặp head. V086 giảm 3,269 mAP@all so FP ở Ext‑1, riêng sửa photo giảm 3,178. Cần giữ thông tin CLS phía photo khi kiểm tra cơ chế mới.

[Ví dụ](pilot1/examples.csv) · [Biên nhận](pilot1/receipt.sha256) · [Mẫu cũ V085](../V085/README.md) · [Mẫu cũ V086](../V086/README.md)

## Hậu kiểm theo hạng ban đầu của ảnh đúng

Cố định nhóm theo hạng QprojSR ban đầu và theo dõi từng ID sang bảng V085. Trên mẫu V087, ảnh đúng ngoài nguồn trong các nhóm 1–200, 201–1.000 và sau 1.000 đóng góp lần lượt +0,076, +0,177 và +0,028 điểm vào thay đổi mAP@all Ext‑1. Ảnh nguồn đóng góp trực tiếp +0,0006. Ở Ext‑2 các giá trị tương ứng là +0,177, +0,332, +0,030 và +0,0018 trên mAP@all. Phép phân rã này chỉ áp dụng cho AP toàn bảng. Chỉ số chính của Ext‑2 vẫn là mAP@200.

Ở Ext‑1, tổng số cặp sửa ít hơn số cặp hỏng. Với mỗi ảnh đúng, phần mất APall bằng số ảnh sai đứng trước chia cho tích giữa số ảnh đúng và hạng của ảnh. Vì vậy hai cặp đảo thứ tự có thể ảnh hưởng khác nhau đến AP. Ở nhóm 201–1.000, CI95 của phần tăng là [0,031 đến 0,340] và [0,053 đến 0,622]. Nhóm sau hạng 1.000 có CI95 chứa 0 trên cả hai split.

[Bảng chi tiết](rank_cost.csv) · [Tính lại](rank_cost.py)
