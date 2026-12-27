# V045 · Giới hạn sửa ảnh sai đầu bảng

Khóa 2026-12-27T22:41:49.696639+07:00. Trong mẫu V044, ảnh sai thuộc top 200 chỉ chiếm 15,32% và 23,96% tổn thất AP toàn bảng ngoài nguồn của V016. Lặp V044 nguyên mẫu 300/252, không cộng cỡ mẫu. Giữ thứ hạng KD đầy đủ, đo khác biệt với topk(200) khi hòa. Chỉ thêm hạng dương và ID đầu bảng ở evaluator. So SHA và mọi trường cũ trừ thời gian.

Hậu kiểm giả định biết nhãn. Chuyển hết ảnh sai trong K hạng đầu V016 xuống cuối, giữ thứ tự phần còn lại. Với ảnh đúng thứ j hạng r, hạng mới là j nếu r≤K, nếu không là r trừ số ảnh sai trong K. Dự đoán ngay cả giới hạn này vẫn dưới 80 mAP@all Ext‑1 với K=200, CI95 theo lớp 10.000 lượt seed 42 và bỏ từng lớp vẫn dưới 80. Đối chứng K=0, 100, 500, 1000. Báo phụ Ext‑2 trên AP toàn bảng. Không áp dụng cho AP@200, không can thiệp điểm, không dùng khi suy luận. TU khóa.
