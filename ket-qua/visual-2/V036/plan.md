# V036 · Phi tuyến MLP10 giữa các patch kề nhau

Khóa 2026-12-27T20:51:18.047086+07:00. V035 cho thấy mức tăng biên do MLP10 thấp hơn 0,0853 và 0,0362 ở nhóm khó xác định bằng đa số nghiêm ngặt các bản vẽ khác. Kiểm tra giả thuyết sai khác giữa phản ứng trung bình và phản ứng với đầu vào trung bình thể hiện thông tin nét cục bộ. Đối thuyết là phần này chỉ gây nhiễu. Khác P191 lấy trung bình cả ảnh ở block 11 và P144 đổi cổng. Tham chiếu phân rã neuron của Gandelsman và cộng sự 2406.04341. Chưa xác lập mới.

Giữ P01 photo. Tại sketch, H là c_fc MLP10 trước QuickGELU g, A lấy trung bình chính patch cùng láng giềng chung cạnh trên lưới 7×7. J=A g(H)−g(AH). Cộng W₂J vào 49 patch B10 trước block 11, giữ CLS, đọc Qproj. Null đổi láng giềng j thành (i+11(j−i)) mod 49, giữ tâm và số lượng. Angle khớp góc theo Null. Minus trừ J và Mean cộng trung bình J. Chi phí một phép nhân 49×49 với 49×3072 hai lần, một chiếu và các đuôi đối chứng. Một vector, không dò.

Mẫu 31 tách rời, 300 và 252 sketch, seed 42, gallery đủ. Dự đoán B tăng biên nhóm đa số khó hơn Null ít nhất 0,01 trên hai tập. Giữ khi hơn V016, SR, Psham, QprojSR, QprojSham ít nhất 2 điểm Ext‑1 và trên 1 Ext‑2, CI95 ghép theo lớp 10.000 lần và khi bỏ lớp dương, thắng đối chứng cơ chế, thêm ròng trên 1 ảnh đúng ngoài nguồn mỗi sketch trong top 200 và sửa hơn phá AP ngoài nguồn. Thiếu thì loại. TU khóa.
