# V110 · Giữ tọa độ FP theo hướng từ trọng số

**Loại.** Mẫu V109 gồm 300 và 252 sketch, đủ gallery, hai T4 trên `train.ipynb` offline, seed 42, TU khóa. CLIP ViT-B/32 đóng băng. Khớp 11 hàng đối chứng từng truy vấn và 756 kiểm tra thứ tự. Bootstrap ghép theo lớp 10.000 lần.

|Phương pháp|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|29,805|35,803|
|FP|69,904|66,287|
|QprojSR|72,106|67,599|
|QprojSham|72,120|67,659|
|B chỉ photo|72,075|67,597|
|Chỉ sketch|72,082|67,572|
|Hai phía|72,059|67,577|
|Cùng góc|72,108|67,618|

B hơn CLIP 42,270 và 31,794. So QprojSR −0,031 [−0,090 đến 0,015] và −0,002 [−0,075 đến 0,070]. Thắng 10/25 và 8/21 lớp. Bỏ từng lớp còn −0,040 đến −0,008 và −0,020 đến 0,019. So QprojSham −0,045 và −0,062. Ext‑1 mAP@200 80,987 và P@100 80,487. Ext‑2 P@200 64,435.

So với SR trừ FP, độ lệch chuẩn trong lớp của dịch cosine sai lớp từ 0,008005 lên 0,008044 và 0,008828 lên 0,008895. Không lớp nào giảm 25%. Phần tăng biên đúng trừ sai còn 98,67% và 98,95%. Chưa có bằng chứng về tính mới.

## Lỗi sửa và lỗi mới

So với QprojSR, ngoài ảnh nguồn, 388/394 và 218/234 lượt ảnh đúng vào/ra top 200 theo evaluator. Cắt bảng đầy đủ ở Ext‑2 cho 217/233, tổng ròng giữ nguyên. Ảnh nguồn vào/ra 1/0 và 2/1. Sửa/hỏng 1.373.607/1.703.909 và 924.271/970.968 cặp ngoài nguồn. Trung vị 33,83 và 35,63 ms mỗi sketch cho 21 hàng. Dừng hướng cố định này.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Biên nhận](pilot1/receipt.sha256) · [Đối chứng](side_check.csv) · [Độ dịch](axis_effect.csv) · [Hạng sâu](rank_cost.csv) · [Vào ra](crossings.csv) · [Thứ tự](order.csv) · [Chi phí](pilot1/cost.csv)

## Độ dịch cosine và lượt lọt nhầm top 200

Tách lớp truy vấn thành hai phần chẵn và lẻ theo mã evaluator. Với mỗi photo ngoài 12 nguồn, đo thay đổi cosine trung bình ở các sketch sai lớp thuộc một phần, rồi thay đổi số lượt lọt nhầm top 200 ở phần kia. So với QprojSR, tính Pearson trong mỗi lớp photo rồi lấy trung bình hai chiều và các lớp. Nếu số lượt không biến thiên thì gán 0. Hậu kiểm trên tập truy vấn cố định, CI95 theo lớp photo.

Tương quan của V110 chỉ 0,053 [0,025 đến 0,081] và 0,051 [0,022 đến 0,081]. Với các photo V108 chọn FP, tương quan 0,112 [0,075 đến 0,152] và 0,086 [0,038 đến 0,134]. Tính lặp của dịch cosine không đủ để suy ra thay đổi thứ hạng lớn.

[Mã](wrong_top.py) · [Các lớp và độ nhạy](wrong_top.csv)
