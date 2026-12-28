# V111 · Cặp bị mười cách đọc patch xếp sai

**Hậu kiểm**, 300 và 252 sketch với toàn bộ gallery. Hai T4 trên `train.ipynb` offline, seed 42, CLIP đóng băng, TU khóa. Ghép từng sketch và kiểm tra chỉ số, biên mẫu của V104, V105, V107, V108 và V110. Khớp SHA của 21 hàng V110 và 900 phép kiểm thứ tự. Kiểm thử đếm từng cặp gồm cả trường hợp hòa. Chỉ dùng nhãn sau khi chấm.

|Mọi cặp ngoài nguồn|Ext‑1|Ext‑2|
|---|---:|---:|
|Cả mười cách đều sai|133.845.724|77.384.285|
|CLIP gốc sửa đúng|50.056.863|28.230.393|
|CLIP hòa trong nhóm lỗi chung|29|15|
|CLIP làm hỏng cặp cả mười đều đúng|519.068.812|290.475.831|
|Số hỏng trên mỗi cặp sửa|10,37|10,29|

Tỷ lệ sửa 37,40% [30,07 đến 43,99] và 36,48% [27,08 đến 46,95]. Bỏ từng lớp còn 34,80–38,45% và 33,42–40,32%. CI95 ghép 10.000 lần theo lớp. Các cặp sửa chiếm 34,16% và 35,22% phần mất AP toàn bảng do lỗi chung. Phần này dùng hạng QprojSR. Số cặp đang hòa ở ít nhất một trong mười hàng là 349 và 291, đếm riêng. Đối với ảnh đúng ngoài 1.000 hạng đầu QprojSR, CLIP sửa 37,51% và 36,75% lỗi chung nhưng phá 3,68 và 4,51 cặp mỗi cặp sửa.

CLIP gốc và QprojSR đạt lần lượt 29,805 / 35,803 và 72,106 / 67,599 trên cùng mẫu. Phần mất do các cặp đảo được tính riêng theo hạng từng hàng, không diễn giải như mức tăng có thể đạt. Trong common.csv, broken_per_fixed tính trên 100 cặp sửa. APcost là phần mất ở cặp bị phá theo hạng CLIP trừ phần mất ở cặp sửa theo hạng QprojSR. Phép tách chỉ dùng mAP@all. Thử tiếp phần ghi riêng của CLS cuối với đối chứng cùng góc. Chưa có bằng chứng mới cho một phương pháp. Trung vị 64,28 và 66,90 ms mỗi sketch cho 25 hàng.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Biên nhận](pilot1/receipt.sha256) · [Đếm cặp](common.py) · [Số liệu](common.csv) · [Kiểm thử](test_joint.py) · [Thứ tự](order.csv) · [Chi phí](pilot1/cost.csv)
