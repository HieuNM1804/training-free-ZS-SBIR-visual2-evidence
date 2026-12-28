# V076 · Loại chuyển phần attention chung về từng patch

Pilot 300/252 sketch, toàn gallery. B đạt 70,436 mAP@all và 65,375 mAP@200. So CLIP tăng 40,413 và 29,604. So QprojSR là −0,076 [−0,811 đến +0,687] và −1,028 [−2,298 đến +0,036], thắng 12/25 và 9/21 lớp. So Null là −0,028 và −0,093. Lượt ảnh đúng ngoài nguồn vào/ra top 200 so QprojSR là 4.470/4.409 và 2.750/3.195. Cặp sửa/hỏng ngoài nguồn là 16.454.766/21.062.315 và 10.485.448/14.263.557.

Trên nhóm khó V075, chênh xác suất lặp lớp sai so Null là −1,368 và +0,654 điểm phần trăm. Không đạt mức giảm 2 điểm dự kiến. Chỉ 55/56 và 48/48 sketch có đủ ảnh sai khác ID để so. Chênh AP trên cả nhóm là −0,072 và −0,121.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm tra](test_shared.py) · [Chi phí](pilot1/cost.csv) · [Ví dụ](pilot1/examples.csv) · [Xác suất lặp](recurrence.csv) · [Biên nhận](pilot1/receipt.sha256)
