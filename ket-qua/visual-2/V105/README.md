# V105 · Tách thay đổi chung và theo vị trí của key CLS

**Loại.** Mẫu V104 gồm 300 và 252 sketch với toàn bộ gallery. Hai T4, `train.ipynb` offline, seed 42, ViT-B/32 đóng băng. TU khóa. Khớp 11 hàng với V104 theo từng sketch, 792 kiểm tra thứ tự khớp. Bootstrap ghép 10.000 lần theo lớp.

|Cấu hình|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|29,805|35,803|
|FP|69,904|66,287|
|QprojSR|72,106|67,599|
|QprojSham|72,120|67,659|
|B = Q chỉ sketch|72,252|67,892|
|P chỉ photo|72,056|67,905|
|Opposite cả hai|72,199|68,127|
|Null tráo vị trí|72,265|67,754|
|Angle cùng góc|72,298|67,989|
|Equal chỉ phần chung|70,441|65,190|
|FullKey thay toàn bộ key|70,453|65,464|

B hơn CLIP +42,446 và +32,089. Ext‑1 mAP@200 81,336 và P@100 80,940. Ext‑2 P@200 64,974. So QprojSR +0,145 [−0,377 đến 0,726] và +0,293 [−0,479 đến 1,043]. Thắng 14/25 và 11/21 lớp. Bỏ từng lớp còn −0,039 đến 0,242 và 0,140 đến 0,509. So QprojSham +0,131 và +0,233, cả hai CI chứa 0. Kém Angle 0,047 và 0,096. Chưa có bằng chứng cho đóng góp mới.

Lấy trung bình hai hiệu ghép khi bật và tắt yếu tố còn lại, hiệu phần chung là −1,732 [−2,752 đến −0,825] và −2,419 [−4,132 đến −0,778]. Hiệu phần theo vị trí là +0,079 [−0,475 đến 0,628] và +0,284 [−0,621 đến 1,138]. Tương tác −0,133 và −0,019, CI đều chứa 0. Mức giảm khi thay toàn bộ key chủ yếu gắn với phần chung. Không suy ra cần đảo dấu phần này.

## Lỗi sửa và lỗi mới

Từ QprojSR sang B, ảnh đúng ngoài nguồn vào/ra top 200 là 2.251/1.984 và 1.686/1.432. Sửa/hỏng 13.470.809/12.303.085 và 11.948.358/8.161.467 cặp. AP toàn bảng ngoài nguồn do nhóm ban đầu sau hạng 1.000 tăng 0,188 [−0,023 đến 0,444] và 0,157 [0,003 đến 0,321]. Phần sau không trực tiếp tính vào AP@200. Trung vị 114,01 và 119,28 ms mỗi sketch cho 22 hàng. Dừng thay key CLS, cần khảo sát nguồn lỗi ngoài khâu chọn vị trí nhận CLS.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Biên nhận](pilot1/receipt.sha256) · [Hai phía](side_check.csv) · [Tách hai yếu tố](factorial.csv) · [Kiểm thử](test_gate.py) · [Thứ tự](order.csv) · [Hạng sâu](rank_cost.csv) · [Vào và ra](crossings.csv) · [Chi phí](pilot1/cost.csv)
