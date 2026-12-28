# V094 · Dấu tương phản giữa hai patch

**Loại.** Pilot mẫu 39, 300 và 252 sketch, toàn bộ 17.100 và 12.552 photo. Hai T4, train.ipynb offline, seed 42, TU khóa.

|Cấu hình|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|30,023|35,771|
|FP|68,820|64,170|
|QprojSR|70,513|66,403|
|QprojSham|70,438|66,516|
|B chỉ sketch|70,532|66,402|
|Chỉ photo|70,512|66,379|
|Cả hai|70,531|66,376|

So CLIP, B tăng 40,508 và 30,630 điểm. So QprojSR, B thay đổi +0,019 [−0,031 đến +0,069] và −0,002 [−0,053 đến +0,054]. Bootstrap ghép 10.000 lần theo lớp. Thắng 13/25 và 10/21 lớp. Bỏ từng lớp còn +0,005 đến +0,035 và −0,016 đến +0,008. So QprojSham, B thay đổi +0,094 và −0,114 điểm. P@100 và mAP@200 Ext‑1 là 78,253 và 78,840. P@200 Ext‑2 là 63,637.

So QprojSR, top 200 ngoài nguồn vào/ra 164/154 và 119/119. Số cặp sửa/hỏng 927.798/871.441 và 668.768/807.187. Ảnh đúng ngoài nguồn ban đầu ở hạng 201–1.000 đóng góp +0,016 và −0,008 điểm APall. Khớp 756/756 kiểm tra thứ tự. Chưa xác lập tính mới.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_sign.py) · [Thứ tự](order.csv) · [Phân rã](rank_cost.csv) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv)
