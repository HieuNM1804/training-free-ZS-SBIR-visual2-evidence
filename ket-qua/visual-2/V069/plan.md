# V069 · Lần đọc thứ hai dùng thông điệp FP

Khóa 2026-12-28T17:17:39.912066+07:00. V067 cho thấy tương tác query với đầu đọc +5,681 và +4,484. V068 bác bỏ ảnh hưởng lớn từ thay query CLS block 10. Thử thay đổi trực tiếp điều kiện đọc patch cuối. Giả thuyết là bỏ CLS tích lũy và cho nội dung FP định hướng lại query giúp phục hồi ảnh đúng ngoài nguồn. Đối thuyết chỉ cần hướng thay đổi bất kỳ hoặc phản hồi làm lỗi cũ nặng hơn.

Từ FP chưa chiếu ra 512, dùng hướng thông điệp trong 768 chiều sau W, trừ tâm. Cộng vào CLS khởi tạo với cùng chuẩn sau trừ tâm, qua LN1 cuối và Wq. Đọc lại đúng 49 K,V, một lần, giữ riêng thông điệp lần hai. Một vector 512 và cosine, không thêm lượt qua backbone. B đổi hai phía, Q/P cho từng phía so FP, CQ/CP so CLIP. Null tráo patch của V trước phản hồi và khớp góc dịch so FP. Angle khớp góc theo NP. Reverse trừ thay vì cộng. Equal dùng thông điệp đọc đều. Opposite chỉ dùng nội dung. Identity trùng V016. Tiền lệ FP và AR như V067. Chưa xác nhận mới.

Mẫu 39 và cả gallery, 300/252 sketch, seed 42, bootstrap ghép lớp 10.000. Kỳ vọng hơn FP ≥2 và Null dương CI95, thu ròng cặp ngoài nguồn, cần +5 so đối chứng mạnh nhất cả hai split và bỏ lớp dương trước khi đề xuất. TU khóa. Nhánh research/visual2-content-reread, python -B visual2/submit.py pilot1 rồi fetch.py pilot1.
