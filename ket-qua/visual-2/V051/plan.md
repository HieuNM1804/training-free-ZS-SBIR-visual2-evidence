# V051 · Độ lặp của tổn thất ở hạng sâu

Khóa 2026-12-28T00:25:29.584487+07:00. Hậu kiểm local các điểm đã chốt. V048 chỉ tìm lại khoảng 4,4% khối lượng lỗi sau hạng 1.000 bằng các cách đọc khác. V003 ghi nhận tương quan khi chia theo ngưỡng 50. Cần biết phần tổn thất sau 1.000 có gắn chặt với ảnh nguồn hay biến động giữa các bản vẽ cùng nguồn. Giữ nguyên tập, ảnh, nhãn sau chấm và encoder. Không thử phương pháp hoặc ghép điểm. Không mở TU.

Từ V022 lấy L là phần mất AP toàn bảng sau 1.000. Trong từng lớp, A là trung bình bình phương chênh L của hai bản vẽ khác nhau cùng nguồn. B là đại lượng tương ứng khi chọn hai nguồn khác nhau. Chọn nguồn đều, rồi chọn bản vẽ đều. Chỉ dùng nguồn có ít nhất hai bản vẽ ở cả hai vế. Báo 1−ΣA/ΣB, các lớp trọng số đều, bootstrap ghép 10.000 lần theo lớp seed 42 và bỏ từng lớp. Dự đoán cận trên CI95 dưới 50% cho V016 và QprojSR trên cả hai tập, đối thuyết là cùng nguồn đã giải thích phần lớn sai khác. Đối chiếu CLIP và AP chính. Không diễn giải tỷ số thành tác động nhân quả.

V048 chỉ có 27 và 16 truy vấn có bản vẽ khác cùng nguồn. Đo thêm phần trăm khối lượng lỗi sâu cũng nằm sâu cho bản vẽ khác cùng nguồn so với khác nguồn cùng lớp, loại photo nguồn của cả hai. Chỉ mô tả vì ít cụm, không suy rộng. Giữ kết quả theo lớp, SHA, số liệu và chi phí. Không tăng số pilot.
