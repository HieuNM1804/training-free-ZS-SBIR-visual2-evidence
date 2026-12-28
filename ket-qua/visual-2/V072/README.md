# V072 · Loại chặn biên độ trên từng patch

Trên 300/252 sketch và toàn bộ gallery, B đạt 62,630 mAP@all và 59,242 mAP@200, hơn CLIP 32,607 và 23,470. So FP là −6,189 [−8,324 đến −4,090] và −4,929 [−9,060 đến −1,145]. So QprojSR là −7,882 và −7,162, thắng 4/25 và 6/21 lớp. Giảm cả khi bỏ từng lớp. So QprojSham là −7,807 và −7,274.

Chặn riêng key làm giảm 1,964 và 1,557 điểm. Chặn riêng value giảm 2,163 và 2,213. Tương tác key × value âm 2,062 và 1,159 điểm, CI95 đều dưới 0. Chưa tách được tác hại trội từ một phía. So QprojSR sửa/hỏng 44.379.769/106.796.294 và 35.299.926/74.055.544 cặp ngoài nguồn. Số lượt ảnh đúng ngoài nguồn vào/ra top 200 là 10.386/14.457 và 7.092/11.117. Không tiếp tục chỉnh ngưỡng.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Đối chứng](path_contrasts.csv) · [Kiểm tra](check_paths.py) · [Chi phí](pilot1/cost.csv) · [Ví dụ](pilot1/examples.csv) · [Biên nhận](pilot1/receipt.sha256)
