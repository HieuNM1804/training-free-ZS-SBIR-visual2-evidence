# V054 · Ảnh thường được tìm thấy có chiếm điểm ở lớp khác?

Khóa 2026-12-28T00:53:14.879690+07:00. V053 ghi nhận mức lặp lại top 200 vượt kỳ vọng. Hậu kiểm biên đã lưu của V022 trên các bản vẽ có ảnh nguồn khác toàn bộ V048. Giữ V016 làm chính. Theo 12 truy vấn V048 từng lớp, nhóm H là photo đúng vào top 200 V016 ít nhất 6 lần. Nhóm L chưa từng vào. Bỏ mọi ảnh nguồn V048. Dùng cả ba đối chứng CLIP, SR, Psham. Không suy luận, điều chỉnh hay chọn điểm theo ID.

Trên cùng sketch, lấy 16 bộ ba ngẫu nhiên ngoài nguồn đã lưu. P là biên trung bình khi ảnh đúng thuộc H trừ khi ảnh đúng thuộc L. N là biên trung bình khi ảnh sai thuộc L trừ khi ảnh sai thuộc H. Chỉ dùng sketch có cả bốn trường hợp. Biên ảnh sai lấy dấu ngược để N dương khi H được ưu tiên cả lúc sai. Truy vấn trọng số đều. Đối thủ ghép ngẫu nhiên nên không diễn giải là chênh lệch điểm chính xác với đối thủ cố định. Ước lượng thêm khi ảnh sai cùng lớp với nhau nếu đủ cặp. Đo số cặp đảo sai khi so CLIP với V016.

Dự đoán thiên lệch chung đáng kể nếu P và N đều dương, N ít nhất một nửa P, cận dưới của N−P/2 và các lần bỏ một lớp dương trên cả hai tập. Nếu cận trên N−P/2 âm và P dương, ưu tiên giả thuyết tín hiệu riêng đúng lớp. Bootstrap 10.000 lần theo lớp sketch, seed 42. Kiểm tra bằng xáo H/L trong lớp. Không thêm lượt chạy hay điểm mAP. TU khóa.
