# V041 · Dấu thành phần ghi ở MLP10 và attention 11

Khóa 2026-12-27T21:53:39.078094+07:00. Lặp V040, mẫu 33 gồm 300 và 252 sketch, đủ gallery. Aligned khớp V016 trên từng truy vấn. Kiểm tra dấu tích vô hướng trước và sau khi bỏ thành phần chung trong từng sketch. Giữ nguyên điểm và so SHA mọi truy vấn. Không cộng mẫu mới, không dùng chẩn đoán cho suy luận. TU khóa.

Gọi w là cập nhật MLP10 và a là attention 11 tại từng patch, mỗi vector đã trừ trung bình theo kênh. m và n là trung bình của w và a theo 49 patch trong cùng ảnh. Sau khi trả điểm, lưu w·a, (w−m)·(a−n), w·n, m·a, m·n, hai hệ số chiếu V040 thực và tráo, hai bình phương chuẩn. Kiểm tra đẳng thức phân rã. Chi phí thêm chín số mỗi patch. Dự đoán không có hệ số thực dương, sau khi trừ m,n tỷ lệ dương trên 20% ở mỗi tập và m·n giải thích trên một nửa độ lớn trung bình tích ban đầu. CI95 bootstrap lớp 10.000 lần seed 42, bỏ lớp vẫn đạt. Thiếu thì bác bỏ. Không nhận diện cơ chế mới chỉ từ dấu.
