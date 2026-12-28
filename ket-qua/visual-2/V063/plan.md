# V063 · Trọng tâm bộ lọc trong ô 32 px

Khóa 2026-12-28T15:21:37.866607+07:00 trước kết quả. V058 tìm lại 23 và 48 lượt đúng sau hạng 1.000 nhưng mất ròng 952 và 1933 ảnh ngoài nguồn. P441 đo năng lượng còn lại của phép chiếu. P468 tách vùng. V052 sửa attention theo vị trí giữa các patch. Ở đây giả thuyết thông tin vị trí bên trong một ô đã nằm ở các kênh conv1. Đối thuyết hiệu ứng là nhiễu vị trí hoặc chỉ độ dài thay đổi. Chưa khẳng định mới.

Giữ RGB, lưới 49 và mọi trọng số. Trọng tâm kênh k là trung bình tọa độ pixel, đơn vị ô, theo bình phương trọng số conv1. Từng patch có độ lệch theo bình phương chênh đầu ra từng kênh với trung bình 49 patch, trừ trọng tâm chung các kênh. Dùng vi phân mã vị trí học sẵn để cộng phần dịch này trước ln_pre của sketch. Null tráo 49 độ lệch. Reverse đảo dấu. Angle khớp góc với hướng Null tại đầu ra. Identity là V016. Thử riêng so FP và CLIP. Chi phí thêm bốn lượt encoder sketch, ảnh lưu 512 chiều.

Mẫu 39 seed 42, 300/252 sketch và toàn gallery. B cần hơn Null, Reverse, Angle, tăng biên ngoài nguồn và tăng ròng ít nhất 1 ảnh đúng ngoài nguồn mỗi sketch trong top 200 so QprojSR, tăng ít nhất 2 điểm Ext‑1 và trên 1 Ext‑2 so V016, SR, Psham, QprojSR và QprojSham với CI95 bootstrap lớp 10000 và bỏ lớp dương. TU khóa.
