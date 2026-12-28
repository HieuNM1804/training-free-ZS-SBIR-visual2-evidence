# V064 · Một photo tăng hạng ở cả lớp đúng và sai

Chấm lại V062 trên đúng 552 sketch, giữ nguyên worker. Toàn bộ mã băm điểm, ID, hạng và chỉ số lưu từ V062 khớp giữa hai lượt. V016 là mốc để tách riêng việc thêm hệ số theo photo. Sau chấm mới dùng nhãn. Loại ảnh nguồn của mỗi truy vấn. Với mỗi ảnh đúng, đo xem ảnh đó cũng vừa vào top 200 của ít nhất một sketch khác lớp hay không.

|Trung bình theo lớp|Ảnh mới vào|Ảnh giữ vị trí|Chênh lệch điểm %, CI95|Lớp dương|
|---|---:|---:|---:|---:|
|Ext‑1|50,62%|38,76%|+11,86 [6,97 đến 16,72]|23/25|
|Ext‑2|58,86%|43,27%|+15,59 [7,97 đến 24,48]|19/21|

Giữ phát hiện mô tả. Chưa suy quan hệ nhân quả vì nhóm vừa vào có thể gần ngưỡng 200 hơn. Không cộng cỡ mẫu. Bootstrap ghép lớp 10.000 lượt, seed 42. Tỷ lệ có điều kiện trên tập sketch đã xét. Cần đối chứng giới hạn tác dụng của độ tin cậy theo sketch.

`research/visual2-coherence-recurrence`. Từ gốc chạy `python -B ket-qua/visual-2/V064/recurrence.py`. [Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Bảng](recurrence.csv) · [Theo lớp](per_class.csv) · [Chi phí](pilot1/cost.csv).
