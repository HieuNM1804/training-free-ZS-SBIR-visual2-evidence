# V083 · Đảo dấu phần value truyền sang token khác và khớp góc

**Loại.** Mẫu 300/252 sketch với toàn gallery, seed 42, hai T4, TU khóa. Bootstrap ghép theo lớp 10.000 lần. Null và Reverse khớp từng điểm AP và từng ID đã lưu của hai phép sửa riêng ở V082.

|Phép đo|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|B chỉ sửa sketch trên FP|66,795|62,757|
|Chỉ sửa photo|68,784|64,265|
|Sửa cả hai|66,751|62,889|
|B − CLIP|+36,772|+26,985|
|B − FP|−2,024 [−3,535 đến −0,615]|−1,414 [−3,474 đến +0,721]|
|B − QprojSR|−3,717 [−5,947 đến −1,675]|−3,647 [−6,946 đến −0,460]|
|B − QprojSham|−3,642|−3,759|

So QprojSR thắng 7/25 và 7/21 lớp. Bỏ từng lớp còn −4,063 đến −3,185 và −4,473 đến −2,636. Ảnh đúng ngoài nguồn vào/ra top 200 là 8.203/10.550 và 6.156/8.265 lượt. Cặp sửa/hỏng 38.207.514/78.355.282 và 32.060.535/48.214.871. P@100 và mAP@200 Ext‑1 đạt 74,120 và 74,685. P@200 Ext‑2 đạt 59,440.

Khớp góc theo hướng tự đọc giúp đường truyền sang token khác tăng 1,771 và 1,777 điểm. Null trừ Angle là −0,086 [−0,886 đến +0,597] và +0,221 [−0,533 đến +1,215]. Cả hai CI vượt biên tương đương ±0,5. Null khôi phục nhiều hơn Angle 14,23 và 14,22 điểm phần trăm trong nhóm ảnh đúng FP bị mất ở Equal V082. Đây là tỷ lệ có điều kiện, không phải mức tăng mAP. Không có căn cứ đề xuất đóng góp mới từ sửa value này.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_sign.py) · [Bảng](angle_audit.csv) · [Tính lại](angle_audit.py) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv) · [Biên nhận](pilot1/receipt.sha256)
