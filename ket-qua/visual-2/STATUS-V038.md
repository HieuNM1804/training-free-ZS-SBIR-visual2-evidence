# Tiến độ đến V038 · 27/12/2026

Cùng QprojSR trên [toàn tập V022](V022/README.md) đạt 71,205 mAP@all Ext‑1 và 66,759 mAP@200 Ext‑2. Chưa đạt 80/80, chưa xác lập tính mới. TU vẫn khóa.

|Lượt|Phát hiện và quyết định|
|---|---|
|[V032](V032/README.md)|Ở Ext‑1, ảnh luôn sau hạng 1.000 làm mất 0,230 điểm, ảnh đi qua mốc này mất ròng 0,064.|
|[V033](V033/README.md) và [V034](V034/README.md)|Chỉ sửa sketch tăng 1,357 điểm Ext‑2, giảm 0,264 Ext‑1 trên hai mẫu so V016. [Độ lặp](V034/replication.csv). Loại.|
|[V035](V035/README.md)|Qua hai MLP, nhóm khó tăng biên ít hơn 0,082 và 0,047 khi so trong từng lớp. Chẩn đoán, chưa chứng minh nhân quả.|
|[V036](V036/README.md)|Không hơn đối chứng lấy vùng xa. Loại.|
|[V037](V037/README.md)|Thử nghiệm 300 và 252 sketch đạt 70,473 và 67,452. So QprojSR trên cùng mẫu tăng 0,489 [−0,320 đến 1,325] và 0,339 [−0,697 đến 1,518]. Loại.|
|[V038](V038/README.md)|Lặp V037, SHA điểm từng truy vấn khớp cả V022 và V037. Không tăng cỡ mẫu.|

## Ảnh mới trong top 200

So V016, 3.366 lượt đúng ngoài nguồn vào và 3.353 ra ở Ext‑1, 2.701 vào và 2.305 ra ở Ext‑2. Trong số vào, 774 và 655 lượt từng bị cả 15 hàng V022 bỏ sót. Trên Ext‑2, ba lớp chiếm 51,45% số này. Bỏ ba lớp sau chấm, mức tăng so V016 từ +0,630 xuống −0,008. [Theo lớp](V038/by_class.csv) · [Độ nhạy](V038/sensitivity.csv) · [Mã](V038/sensitivity.py).

Hai T4 chạy song song qua 2.ipynb. [Chi phí](V038/replay1/cost.csv). Các lần đổi thứ tự khi đồng điểm không làm đổi chỉ số trong [kiểm tra](ties.csv).