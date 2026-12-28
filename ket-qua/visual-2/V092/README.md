# V092 · Kiểm tra độ dịch chuyển ở MLP10

**Loại giả thuyết hướng tiếp tuyến quan trọng hơn ở cùng mức can thiệp.** Pilot V087 gồm 300 và 252 sketch, 12 nguồn riêng mỗi lớp. Đã đối chiếu ID và nguồn, không trùng V091 trong từng split. Toàn bộ 17.100 và 12.552 photo. Hai tập đều dùng để phát triển. Hai T4, train.ipynb offline, seed 42, TU khóa.

|Cấu hình|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|29,805|35,803|
|FP|69,904|66,287|
|QprojSR|72,106|67,599|
|QprojSham|72,120|67,659|
|Chỉ quay toàn bộ như V090|53,501|52,158|
|B giữ hướng tiếp tuyến sau MLP10|70,886|67,105|
|Equal giữ góc sau MLP10|58,713|56,353|
|Polar chỉ đổi góc, ghép độ dài|70,896|67,107|
|Azimuth chỉ đổi hướng, ghép độ dài|71,927|66,885|
|Chỉ sửa photo|71,195|67,257|
|Sửa cả hai|69,914|66,644|

B trừ Equal đạt +12,172 [8,156 đến 16,227] và +10,752 [5,392 đến 16,448]. So sánh này cho phép mức dịch chuyển khác nhau. Ở mỗi patch, ghép độ dài dây cung về mức nhỏ hơn của hai thay đổi. Polar trừ Azimuth còn −1,032 [−1,921 đến −0,235] và +0,222 [−1,165 đến +1,674]. Thắng 8/25 và 11/21 lớp. Khi bỏ từng lớp còn −1,166 đến −0,765 và −0,166 đến +0,565. Bootstrap ghép 10.000 lần theo lớp. Phép ghép kiểm soát độ dịch chuyển tại MLP10. Hai thay đổi có thể lan truyền khác nhau tới đầu ra cuối.

B hơn CLIP 41,081 và 31,302 điểm. B so với QprojSR đạt −1,221 [−1,815 đến −0,671] và −0,494 [−1,383 đến +0,381]. So QprojSham đạt −1,235 và −0,554. Ext‑1 P@100 đạt 79,037, mAP@200 đạt 79,594. Ext‑2 P@200 đạt 64,058. Ngoài nguồn, B so với QprojSR đưa 2.680 và 2.030 ảnh đúng vào top 200 nhưng đẩy 3.485 và 2.231 lượt ra. Sửa 11.997.481 và 11.312.459 cặp, làm hỏng 21.574.772 và 12.279.367 cặp. Khớp 864/864 kiểm tra thứ tự. Chưa xác lập tính mới.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_match.py) · [Lặp lại](replicate.csv) · [Tính lại](replicate.py) · [Thứ tự](order.csv) · [Phân rã APall](rank_cost.csv) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv)
