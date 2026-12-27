# V039 · Đối chiếu khả năng giữ ảnh đúng theo cùng hạng xuất phát

Khóa 2026-12-27T21:25:46.019279+07:00. V038 ghi tỷ lệ rời top 200 của ảnh ít cách đọc đồng ý cao hơn 21,31 và 23,73 điểm phần trăm. Có thể do nằm sát hạng 200. Chỉ chẩn đoán, không tuyển cấu hình. Lặp V038 nguyên inference, 300 và 252 sketch, 2 GPU, thêm 200 ID theo đúng thứ tự topk(200) của V016 sau chấm. Không lưu cache suy luận. Đối chiếu từng trường trừ thời gian với V038.

Bỏ nguồn, bỏ V016 và hai hàng trùng trong 15 hàng cũ. Cao khi ít nhất 7/12 hàng tìm thấy, thấp nếu còn lại. So xác suất rơi khỏi top 200 của B, thấp trừ cao trong cùng hạng V016 chính xác, trọng số n₁n₂/(n₁+n₂) tại mỗi hạng. Tính lại trọng số trong bootstrap lớp 10.000 lượt seed 42. Kiểm tra phụ cùng sketch trong khoảng 10 hạng. So Null, Angle, Exact. Giữ giải thích về liên hệ vượt khác biệt hạng nếu cả hai split chênh trên 5 điểm phần trăm, CI95 và bỏ từng lớp dương, kiểm tra phụ cùng dấu. TU khóa.
