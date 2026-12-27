# V010 · Phần query chung ở block đầu

2026-12-27T14:57:07.605219+07:00 trước điểm. V006 phạt patch lặp ở đầu vào thất bại. Nhóm dưới 50 chiếm 68,17% và 72,23% tổn thất của phép chọn tốt nhất V003. P154 đo đồng thuận ở block 12. Giả thuyết là phần chung ở block 1 ưu tiên vị trí không có nét, gây ảnh sai vượt ảnh đúng. Ngược lại, nó có thể mang thông tin ngữ cảnh hữu ích.

Trong từng head, trừ trung bình 49 hàng của ma trận logit patch–patch khỏi từng hàng của nó. Chuẩn hóa trên 49 cột, giữ trọng số cột CLS và hàng CLS gốc. Key, value và mọi block tiếp theo tới FP giữ nguyên. Thêm một phép lấy trung bình trên 49×49 mỗi head. Null tráo cột của phần trừ, Reverse cộng thay vì trừ, Angle khớp góc theo Null. Giữ bảy hàng V003, Q/P trên FP, CQ/CP trên CLS và B hai phía.

Mẫu thứ chín 12 mỗi lớp không trùng, toàn gallery, RNG 42 như V009. B phải hơn từng mốc mạnh ≥2 điểm Ext‑1, thắng các đối chứng, bỏ lớp dương và tăng Ext‑2 với CI95 ghép cụm lớp 10.000 lần dương. Tăng AP nhóm dưới 50, sửa nhiều hơn phá ngoài nguồn, dương ròng top 200. Trượt thì loại. Không tuning. Kiểm tra độc lập như V009. TU khóa. Chưa xác lập tính mới.
