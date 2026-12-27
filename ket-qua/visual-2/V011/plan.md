# V011 · Dấu vết vị trí ở key cuối

Khóa trước pilot. Chín mẫu có 642 và 631 sketch dưới 50 ở cả bảy mốc. Ảnh nguồn nằm trong 200 hạng đầu chỉ ở 16,2% và 13,0%. Giả thuyết lệch do vị trí được cộng trực tiếp ở đầu và còn tồn tại ở key cuối, cạnh tranh với khả năng tín hiệu đó hữu ích. DVT 2401.02957 học khử nhiễu nhiều view, LaPE 2212.05262 học chuẩn hóa riêng. Không dùng mô hình hay tài nguyên của hai bài.

Gọi x là conv1, p là vị trí. d=LNpre(x+p)−LNpre(x+mean(p)). Chỉ khi tính key FP, dùng LN1_12(u−d) với u là residual cuối block 11. Value vẫn từ u. Null tráo d, Angle cùng góc đổi quanh FP theo Null, Value chỉ sửa đường value. Một LNpre và một LN1 phụ trên 49 patch, không chạy lại encoder. Không đổi pixel.

Mẫu thứ mười RNG 42, 12 mỗi lớp, không trùng. Toàn gallery, bảy mốc, B hai phía và thay riêng Q/P trên FP, CQ/CP trên CLS. Giữ nếu hơn mốc mạnh ≥2 Ext‑1, bỏ lớp dương, thắng đối chứng và tăng Ext‑2 với CI95 cụm lớp dương, 10.000 lần seed 42. Nhóm khó tăng, sửa hơn phá ngoài nguồn và dương ròng top 200. Còn lại loại. Khóa TU. Kiểm tra như V007.