# V107 · Giới hạn chú ý theo hai block cuối

**Loại.** Chạy 300 và 252 sketch V106 trên đủ gallery. Hai T4 qua `train.ipynb` offline, CLIP ViT-B/32 đóng băng, seed 42, TU khóa. CI95 ghép theo lớp 10.000 lần. Khớp 11 hàng từng sketch với V106. Trong 756 kiểm tra thứ tự, CP và Null của Ext‑2 mỗi hàng khác hai vị trí ngoài top 200 ở một phép thử, bốn chỉ số giữ nguyên.

|Hàng|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|29,805|35,803|
|FP|69,904|66,287|
|QprojSR|72,106|67,599|
|QprojSham|72,120|67,659|
|B = P sửa photo|71,586|68,030|
|Q sửa sketch|70,991|66,692|
|Opposite cả hai|70,425|67,120|
|Angle cùng góc|71,673|67,858|
|Reverse|72,112|67,483|

B hơn CLIP 41,781 và 32,227. So QprojSR −0,520 [−1,118 đến 0,007] và +0,431 [−0,328 đến 1,249], thắng 10/25 và 14/21 lớp. Khi bỏ từng lớp còn −0,595 đến −0,363 và +0,199 đến +0,645. So QprojSham −0,534 [−1,084 đến −0,040] và +0,371 [−0,326 đến 1,100]. Ext‑1 P@100 80,340 và mAP@200 80,979. Ext‑2 P@200 64,847.

So QprojSR, ảnh đúng ngoài nguồn vào/ra top 200 là 4.618/4.769 và 3.013/2.815, ảnh nguồn 11/6 và 3/8. Sửa/hỏng 13.181.079/14.796.030 và 10.451.580/9.307.179 cặp ngoài nguồn. Phần thay đổi AP toàn bảng từ nhóm ngoài nguồn ban đầu sau hạng 1.000 là +0,036 và +0,132, CI đều chứa 0. Trung vị 38,27 và 39,50 ms mỗi sketch cho 21 hàng.

## Ảnh khó trên các sketch giữ riêng

So với QprojSR, ở nhóm khó theo ba cách đọc V106, B tăng tỷ lệ vào top 1.000 thêm 1,198 [−0,188 đến 2,697] và 2,107 [0,769 đến 3,651] điểm phần trăm. Nhóm còn lại giảm 0,705 và 0,168. Khi xác định ảnh khó bằng CLIP gốc trên 11 sketch khác, thay đổi là −0,809 [−1,619 đến −0,022] và −0,247 [−1,162 đến 0,628]. Không qua tiêu chí đã đặt.

Giữ Qproj, chỉ thay SR phía photo bằng FP tăng 5,913 và 4,812 điểm phần trăm ở nhóm khó theo ba cách đọc. Chỉ đổi sketch tăng 1,742 và 0,667. Ở nhóm khó theo CLIP gốc, cả hai cách đổi có CI95 chứa 0. Chưa có bằng chứng về tính mới. Tránh chọn cách đọc theo ảnh khó từ hậu kiểm.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Biên nhận](pilot1/receipt.sha256) · [Hai phía](side_check.csv) · [Nhóm giữ riêng](held_groups.csv) · [Kiểm thử](test_mass.py) · [Thứ tự](order.csv) · [Hạng sâu](rank_cost.csv) · [Vào ra](crossings.csv) · [Chi phí](pilot1/cost.csv)
