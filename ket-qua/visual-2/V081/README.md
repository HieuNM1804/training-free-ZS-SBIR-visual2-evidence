# V081 · Chia sẻ value giữa các patch trùng sau conv1

**Loại.** 300/252 sketch mẫu 39, 17.100/12.552 photo, hai T4, seed 42. TU khóa. Bootstrap ghép 10.000 lần theo lớp. 552/552 sketch đổi điểm so FP. Không suy rộng qua tập kiểm định.

|Cấu hình|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|B chỉ sửa sketch trên FP|66,654|61,484|
|Chỉ sửa photo|68,748|64,425|
|Sửa cả hai|66,544|61,578|
|Chỉ sửa sketch ở block 1|66,501|61,865|
|B − CLIP|+36,631|+25,712|
|B − FP|−2,166 [−3,948 đến −0,558]|−2,686 [−6,517 đến +0,270]|
|B − QprojSR|−3,858 [−6,583 đến −1,371]|−4,919 [−8,849 đến −1,641]|
|B − QprojSham|−3,784|−5,032|

So QprojSR thắng 6/25 và 7/21 lớp, bỏ từng lớp còn −4,461 đến −3,135 và −5,500 đến −3,677. Top 200 ngoài nguồn vào/ra 8.711/11.260 và 6.247/8.941 lượt. Cặp sửa/hỏng 43.934.284/79.157.990 và 33.734.330/47.104.178. Ext‑1 P@100 73,917 và mAP@200 74,511. Ext‑2 P@200 58,274. Null gộp nhầm các patch khác nội dung, làm giảm mạnh điểm. B hơn Angle 1,804 và 2,199 nhưng CI95 trên Ext‑2 còn chứa 0.

Nhóm AP dưới 50 ở cả 28 cách đọc V067 trên mẫu 39 có 64/49 sketch. B so FP giảm 4,563 và tăng 3,449 lượt đúng ngoài nguồn mỗi sketch, thiếu mức +5. So hợp ID của QprojSR và 13 B V068–080, B tìm thêm 1,719 và 3,490 ID. Đây là chẩn đoán sau chấm.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_groups.py) · [Bảng](coverage.csv) · [Phân tích](coverage.py) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv) · [Biên nhận](pilot1/receipt.sha256)

## Hai phép sửa có làm mất cùng ảnh đúng không?

Với mỗi sketch, gọi A là tập ID đúng ngoài nguồn xuất hiện ở FP nhưng vắng ở B. Gọi C là số ID đúng có ở đối chứng chỉ sửa block 1 nhưng vắng ở B, tính cả nguồn. Hai cách sửa làm mất chung ít nhất max(0, |A| − C) lượt. Cộng theo sketch rồi chia tổng |A| được 4.287/5.723 (74,91%) và 3.847/4.928 (78,06%). CI95 ghép theo lớp của cận dưới là [70,46 đến 78,78]% và [73,69 đến 82,12]%. Không có đủ ID để đếm chính xác. Kết quả đo sự trùng lặp, chưa xác định nguyên nhân.

[Bảng cận](overlap_bound.csv) · [Tính lại](overlap_bound.py)
