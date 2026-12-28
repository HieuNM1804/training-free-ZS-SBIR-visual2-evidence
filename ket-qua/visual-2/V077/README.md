# V077 · Giảm attention giữa các cặp patch được ưu tiên qua hai block

**Loại.** Pilot 300 và 252 sketch, toàn bộ gallery 17.100 và 12.552 ảnh. Seed 42, hai T4, một GPU mỗi split, TU khóa. Bootstrap ghép theo lớp 10.000 lần. Chưa có bằng chứng về tính mới hoặc lợi thế so với đối chứng mạnh.

|So sánh|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|B|70,201|65,958|
|B − CLIP|+40,178|+30,186|
|B − FP|+1,381|+1,787|
|B − V016, cùng đầu đọc|−0,161|−0,040|
|B − Null|−0,131|−0,122|
|B − Angle|+0,029|−0,181|
|B − QprojSR [CI95]|−0,311 [−0,990 đến +0,317]|−0,446 [−1,587 đến +0,506]|
|B − QprojSham [CI95]|−0,237 [−0,928 đến +0,410]|−0,558 [−1,783 đến +0,500]|

B đạt P@100 78,440 và mAP@200 79,130 trên Ext‑1, P@200 63,296 trên Ext‑2. Chỉ đổi sketch so với FP đạt 69,665 và 65,237, chỉ đổi photo đạt 69,716 và 65,195. Đối chiếu trực tiếp phép sửa sketch phải dùng V016 vì QprojSR dùng luồng photo khác. So QprojSR, thắng 13/25 và 11/21 lớp, bỏ từng lớp còn −0,465 đến −0,095 và −0,656 đến −0,061. Top 200 có 4.244/4.148 và 2.710/2.880 lượt ảnh đúng ngoài nguồn vào/ra. Cặp sửa/hỏng ngoài nguồn là 14.943.077/19.388.713 và 9.707.060/11.711.583.

Trên 56/48 sketch khó đã xác định trước ở V075, chênh xác suất lặp lớp sai so Null là −1,961 [−4,278 đến +0,519] và −0,696 [−3,360 đến +1,734] điểm phần trăm. Cả hai thiếu mức giảm 2 điểm dự kiến. Trên nhóm khó trong 28 cách đọc V067, hai nhóm có/không tìm được nguồn trong top 200 thay đổi AP lần lượt −0,413/−0,070 và +0,285/−0,049. Đổi lớp sai chưa đem lại ảnh đúng. Dừng hướng này.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm tra](test_pair.py) · [Chi phí](pilot1/cost.csv) · [Ví dụ](pilot1/examples.csv) · [Xác suất lặp](recurrence.csv) · [Biên nhận](pilot1/receipt.sha256)
