# Tiến độ nhánh ảnh–ảnh ngày 27/12/2026

Mục tiêu 80 trên từng split vẫn mở. Chỉ chạy qua `2.ipynb` trên Kaggle offline, CLIP ViT‑B/32 thị giác đóng băng, một sketch mỗi lần, một vector mỗi ảnh và cosine. TU vẫn khóa. [Nhật ký](INDEX.md) · [Kiểm tra từng lô](checked.csv).

## [Toàn tập V003](V003/README.md)

|Cấu hình|Ext‑1 mAP@all|mAP@200 phụ|P@100|Ext‑2 mAP@200|P@200|
|---|---:|---:|---:|---:|---:|
|CLIP|30,1607|42,3407|41,4144|36,1764|33,6572|
|SR|70,4133|78,5040|77,9417|66,1201|63,1121|
|Psham|70,3526|78,4948|77,9253|66,2345|63,2236|

SR so với CLIP tăng 40,25 và 29,94 điểm. So với Psham chênh +0,061 [−0,025, +0,148] và −0,114 [−0,454, +0,107]. Cả hai đều là đối chứng cũ. Chưa chứng minh được đóng góp mới.

## [Hai GPU và bốn luồng chấm điểm](V012/speed.md)

Hai Tesla T4, mỗi GPU một split và hai worker CPU chấm kết quả. Sau lỗi ghi ở lượt đầu, lượt chạy lại đã khớp toàn bộ điểm 552 truy vấn V011. Thời gian lớn hơn trong hai tiến trình sau kiểm tra cách ly giảm từ 119,53 xuống 103,15 giây. Giữ cấu hình này ở V013. Chưa đo lại toàn tập.

## [Pilot V013](V013/README.md)

11 pilot đều không qua ngưỡng. 3.300 và 2.772 sketch không lặp giữa các pilot. V013 so với SR giảm 1,402 điểm [−2,218, −0,548] và 0,904 điểm [−2,159, +0,241]. Số ảnh đúng vào và ra top 200 lần lượt là 6.500 và 7.357 ở Ext‑1, 5.020 và 5.393 ở Ext‑2. Loại. [Hậu kiểm theo lớp](V013/recurrence.md) cho thấy cần cải thiện cả ngoài năm lớp khó. Các khoảng đều là CI95 bootstrap theo lớp, seed 42, 10.000 lượt.
