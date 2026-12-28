# V062 · Chuẩn tổng đóng góp vùng

Khóa 2026-12-28T15:08:20.967968+07:00. V061 giảm đóng góp lặp làm hỏng 41/32 lượt sâu và chỉ tìm lại 8/10. Giả thuyết đồng thuận giữa patch photo là độ tin cậy có ích. Cạnh tranh là đại lượng này ưu tiên nền lặp, hoặc chỉ do chuẩn của vài vùng. Khác V019 thay metric bằng trọng số CLIP và V007 đổi từng trục sau chiếu. Dùng độ dài trung bình trong thống kê hướng. Chi phí thêm 49 chuẩn và một tích ma trận 49×768 với 768×512, cùng một vector 513 chiều mỗi ảnh. Không chữ, không ghép điểm. Chưa tuyên bố mới.

D_i là đóng góp từng vị trí V016 trước chuẩn hóa. c=||ΣD_i||/Σ||D_i||. B dùng sketch (q,0), photo (cp,sqrt(1−c²)). Null tráo độ dài với hướng vùng cùng ảnh. Angle chuyển phần bù vào chiều trực giao trong 512 bằng quay từng cặp tọa độ. Reverse chỉ đặt c ở sketch, toán học thứ hạng không đổi. Equal dùng độ đồng thuận không trọng số. Opposite dùng phần bù. Q và P so FP, CQ và CP so CLIP. Giữ chuẩn V016 cho Identity.

Mẫu 39, seed 42, 300/252 sketch, toàn gallery. B cần sửa ròng ảnh đúng ngoài nguồn từ sau hạng 1000 vào 200 trên cả hai tập, tăng biên, hơn Null, Angle, Equal, Opposite và Reverse. Giữ nếu tăng ít nhất 2 điểm Ext-1 và trên 1 Ext-2 so V016, QprojSR, QprojSham, SR, Psham với CI95 bootstrap lớp 10000 và bỏ lớp dương. Kiểm tra sai số và hòa Reverse. Không chọn hệ số từ kết quả. TU khóa.
