# V093 · Thay query CLS ở block 2–10

**Loại.** Pilot mẫu 39, 300 và 252 sketch với 17.100 và 12.552 photo. Hai T4, train.ipynb offline, seed 42. TU khóa. Bootstrap ghép 10.000 lần theo lớp.

|Cấu hình|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|30,023|35,771|
|FP|68,820|64,170|
|QprojSR|70,513|66,403|
|QprojSham|70,438|66,516|
|B chỉ sketch|70,666|66,233|
|Chỉ photo|70,471|66,368|
|Cả hai|70,626|66,208|
|Chỉ patch trong Qproj|70,661|66,370|
|Chỉ CLS trong Qproj|70,513|66,222|

B hơn CLIP 40,643 và 30,461 điểm. So QprojSR +0,153 [−0,333 đến +0,585] và −0,171 [−0,659 đến +0,304]. Thắng 15/25 và 9/21 lớp. Bỏ từng lớp còn +0,073 đến +0,299 và −0,302 đến −0,037. So QprojSham +0,228 và −0,283. Ext‑1 P@100 78,130 và mAP@200 78,728. Ext‑2 P@200 63,431.

Với FP, hiệu sửa query qua đường patch chỉ +0,085 [−0,262 đến +0,419] và +0,108 [−0,372 đến +0,577]. Khi lấy token cố định đúng độ sâu so với dùng lại CLS khởi tạo, mức tăng là +2,050 và +1,834. Chưa xác lập tính mới hay ưu thế trước đối chứng mạnh.

So QprojSR, top 200 ngoài nguồn vào/ra 1.780/1.778 và 1.178/1.278. Sửa/hỏng 13.294.608/10.176.738 và 7.346.393/6.441.394 cặp. Có 861/864 kiểm tra thứ tự khớp hoàn toàn. Ba lượt đổi hai vị trí, gồm hai lượt PatchOnly trong top 200. Bốn chỉ số giữ nguyên.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_prior.py) · [Hiệu ghép](relay.csv) · [Thứ tự](order.csv) · [Phân rã](rank_cost.csv) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv)
