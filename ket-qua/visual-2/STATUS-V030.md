# Tiến độ đến V030 · 27/12/2026

Cùng QprojSR trên [toàn tập V022](V022/README.md) đạt 71,205 mAP@all Ext‑1 và 66,759 mAP@200 Ext‑2. Mức tăng so CLIP là 41,045 và 30,583 điểm. QprojSham đạt 71,142 và 66,876. Mục tiêu 80/80 còn mở. Chưa xác lập novelty. Cả hai tập dùng để phát triển, TU vẫn khóa.

Mỗi pilot dùng 300 và 252 sketch tách rời giữa hai lượt, đủ gallery. CI95 bootstrap ghép theo lớp 10.000 lần, seed 42. Mỗi chênh lệch dưới đây tính trên đúng mẫu của hàng đó.

|Mẫu|Tập|mAP chính|So CLIP|So V016|So QprojSR|So QprojSham|
|---|---|---:|---|---|---|---|
|[V029](V029/README.md)|Ext‑1|66,341|+36,553 [+29,797 đến +43,673]|-5,963 [-8,903 đến -3,402]|-6,184 [-9,172 đến -3,488]|-6,118 [-9,113 đến -3,426]|
|[V029](V029/README.md)|Ext‑2|63,002|+26,931 [+17,549 đến +36,514]|-5,260 [-8,703 đến -1,880]|-5,395 [-8,635 đến -2,272]|-5,486 [-8,730 đến -2,389]|
|[V030](V030/README.md)|Ext‑1|68,209|+38,847 [+34,121 đến +43,822]|-1,926 [-3,137 đến -0,765]|-2,100 [-3,631 đến -0,645]|-2,044 [-3,627 đến -0,562]|
|[V030](V030/README.md)|Ext‑2|67,210|+30,829 [+22,582 đến +38,571]|-0,419 [-1,462 đến +0,647]|-0,580 [-1,589 đến +0,540]|-0,601 [-1,667 đến +0,543]|

[V029](V029/README.md) và [V030](V030/README.md) đều loại. Số ảnh đúng ngoài nguồn trong top 200 giảm ròng 2.383 và 2.766 ở V029, 981 và 266 ở V030. [Biến thiên giữa các bản vẽ](STATUS-V029.md).

## Phân biệt ảnh hưởng của thước đo và tập ảnh

Trên cùng 252 sketch Ext‑2, đối chứng tráo vị trí của V030 so với V016 tăng 1,314 điểm mAP@200 [0,286 đến 2,384] và tăng 0,502 điểm mAP@all [−0,290 đến 1,317]. Chênh giữa hai mức tăng là 0,811 [0,272 đến 1,360]. Trên 300 sketch Ext‑1, chính đối chứng này giảm 0,160 mAP@200 và 0,724 mAP@all. Chênh giữa hai mức thay đổi là 0,564 [0,025 đến 1,098]. Việc chỉ tính 200 hạng đầu có lợi hơn cho đối chứng này ở cả hai tập. Chưa thể quy phần khác biệt còn lại cho tập ảnh, do mẫu và số lớp cũng khác nhau.

So với trừ phần trung bình, đối chứng tráo vị trí trên Ext‑2 chỉ hơn 0,194 mAP@200 [−0,321 đến 0,676]. Không chọn hàng này làm phương pháp. Bước tiếp theo là kiểm tra trên mẫu độc lập xem phần chung làm dịch hạng ảnh đúng nhờ đổi attention hay nhờ đổi value. [Mã](V030/cross_metric.py) · [Bảng hậu kiểm](V030/cross_metric.csv).

## Vận hành và kiểm tra

Chỉ dùng 2.ipynb, hai T4 song song, 8 luồng đọc và 2 luồng chấm mỗi tập, batch photo 64, từng sketch riêng. [Đo worker](V026/speed.md) · [Chi phí V030](V030/pilot1/cost.csv). Lượt đầu V029 dừng trước chấm ở kiểm tra góc. [Chi tiết và sửa số học](V029/retry.md). V030 có hai phép thử đổi thứ tự gallery làm đổi chỗ hai ảnh đồng điểm ngoài top 200 ở Ext‑1. Điểm cặp và các chỉ số giữ nguyên trong hai thử nghiệm. [Bằng chứng](V030/README.md).
