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

## So với thứ tự ngẫu nhiên trên cặp đã chọn

Cho hòa nửa điểm, xác suất một thứ tự ngẫu nhiên độc lập xếp đúng một cặp là 50%. CLIP kém mức này 12,60 [6,01 đến 19,93] và 13,52 [3,05 đến 22,92] điểm phần trăm trong nhóm mười hàng đều sai. Trên nhóm mười hàng đều đúng, CLIP hơn mức này 33,05 và 31,68 điểm phần trăm. Đây là đối chiếu có điều kiện, không phải điểm của mô hình ngẫu nhiên trên toàn tập. Không suy ra cách chọn cặp khi suy luận. Trên nhóm lỗi chung, biên CLIP trung bình là −0,0274 và −0,0331, QprojSR là −0,1103 và −0,1142. Trường margin trong cột percent là biên cosine gốc.

[Mã](chance.py) · [Số liệu](chance.csv)
