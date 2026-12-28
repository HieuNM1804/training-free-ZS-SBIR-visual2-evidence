# V103 · Bỏ một hướng suy ra từ MLP11

**Loại giả thuyết.** Trên mẫu V102 gồm 300 và 252 sketch, chạy đủ gallery, đối chứng cùng góc còn hơn B ở Ext‑2. Không mở rộng ra toàn tập. CLIP ViT-B/32 đóng băng, Kaggle offline qua `train.ipynb`, hai T4, seed 42. TU khóa. Đối chiếu lại 11 hàng với V102 trên bốn chỉ số từng truy vấn. Bootstrap ghép 10.000 lần theo lớp và bỏ từng lớp.

|Cấu hình|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|29,805|35,803|
|FP|69,904|66,287|
|QprojSR|72,106|67,599|
|QprojSham|72,120|67,659|
|B, cả hai|72,298|67,626|
|Q, chỉ sketch|72,341|67,702|
|P, chỉ photo|72,298|67,626|
|Null, đảo kênh|72,301|67,773|
|Angle, cùng góc|72,294|67,763|
|Reverse|71,313|67,477|
|Equal|72,053|67,477|

B hơn CLIP +42,493 và +31,823. So QprojSR là +0,192 [0,086 đến 0,295] và +0,027 [−0,187 đến 0,257]. Thắng 19/25 và 12/21 lớp. Bỏ từng lớp còn 0,171 đến 0,221 và −0,047 đến 0,091. So QprojSham là +0,178 [−0,010 đến 0,346] và −0,033 [−0,376 đến 0,276]. So Angle là +0,004 [−0,098 đến 0,108] và −0,137 [−0,278 đến −0,018]. Q so QprojSham là +0,221 và +0,043. Không có căn cứ cho đóng góp mới.

## Vì sao B và P trùng điểm?

Với T = I − ddᵀ, d đơn vị, photo p′ = Tp/‖Tp‖ trực giao với d. Với sketch q đơn vị, điểm của P là qᵀp′ = (Tq)ᵀp′ = ‖Tq‖ nhân điểm B khi các phép chuẩn hóa có mẫu số khác 0 và không dùng nhánh dự phòng. Hệ số này không đổi theo photo. Trong số học chính xác, thứ hạng của hai phép trùng nhau. Không coi đây là hai lần xác nhận độc lập. P@100, mAP@200, P@200 trùng ở từng sketch. Sai khác AP toàn bảng lớn nhất 0,001824 và 0,000328 điểm. Trong 756 phép kiểm thứ tự có một trường hợp Angle đổi hai vị trí ngoài top 200, bốn chỉ số giữ nguyên.

## Lỗi sửa và lỗi mới

Từ QprojSR sang B, ngoài ảnh nguồn, top 200 có 1.075 vào và 1.040 ra trên Ext‑1, 562 vào và 539 ra trên Ext‑2. Mỗi sketch chỉ thêm ròng 0,117 và 0,091 ảnh. Các cặp sửa/hỏng là 7.135.853/4.107.258 và 3.968.446/2.680.272. Xét riêng ảnh đúng ngoài nguồn nằm sau hạng 1.000 ban đầu, phần thay đổi mAP@all là +0,085 [0,037 đến 0,144] và +0,054 [−0,001 đến 0,114]. Đây là phân tích bổ sung cho Ext‑2. Mức tăng ở cả hai phép thử đều dưới ngưỡng đã đặt.

Trung vị 32,33 và 34,16 ms mỗi sketch cho 21 hàng. Bước tiếp theo cần phân biệt thay đổi có điều kiện theo ảnh với đổi thang chuẩn hóa photo. Không tiếp tục thử các hướng cố định cùng dạng.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Biên nhận](pilot1/receipt.sha256) · [So sánh](results.csv) · [Kiểm thử](test_write.py) · [Kiểm tra hai phía](side_check.py) · [Số liệu](side_check.csv) · [Thứ tự](order.csv) · [Hạng sâu](rank_cost.csv) · [Vào và ra](crossings.csv) · [Chi phí](pilot1/cost.csv)
