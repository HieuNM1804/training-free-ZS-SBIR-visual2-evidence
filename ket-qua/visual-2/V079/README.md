# V079 · Chỉ dùng phần hằng để tạo query cuối

**Loại.** B dùng Wq β + bq ở block cuối. Cả mười một block trước đều giữ CLS. Mẫu 300 và 252 sketch với toàn gallery, seed 42, bootstrap ghép 10.000 lần theo lớp. TU khóa.

|Phép đo|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|B|62,616|61,913|
|Chỉ sửa sketch so với FP|64,938|60,948|
|Chỉ sửa photo so với FP|66,553|64,796|
|B − CLIP|+32,592|+26,142|
|B − FP|−6,204 [−8,516 đến −4,039]|−2,257 [−5,589 đến +0,949]|
|B − QprojSR|−7,897 [−11,244 đến −4,957]|−4,490 [−8,894 đến −0,582]|
|B − QprojSham|−7,822|−4,602|

So QprojSR thắng 5/25 và 10/21 lớp. Khi bỏ từng lớp, chênh lớn nhất vẫn là −6,834 và −3,211. Mất ròng 3.848 và 3.098 lượt ảnh đúng ngoài nguồn top 200. P@100 và mAP@200 Ext‑1 đạt 72,297 và 72,981. P@200 Ext‑2 đạt 57,425.

Hậu kiểm ghép với V078. Giữ thứ tự từ phần hằng rồi khôi phục phân bố trọng số FP tăng 5,665 [3,593 đến 7,855] và 2,274 [−0,853 đến 5,552] điểm so với B. Bằng chứng rõ hơn trên Ext‑1. Phép thử này khôi phục một phần của FP nên chưa tạo lợi thế so với FP.

[Kế hoạch](plan.md) · [Bảng](affine_audit.csv) · [Tính lại](affine_audit.py) · [Kiểm thử](test_affine.py) · [Mã](pilot1/code.tgz) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv) · [Biên nhận](pilot1/receipt.sha256)
