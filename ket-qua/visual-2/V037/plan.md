# V037 · Hai moment của từng kênh ở MLP10

Khóa 2026-12-27T21:00:09.903382+07:00. V036 không hơn láng giềng xa. P191 trừ phần chung QuickGELU ở block 11. Kiểm tra giả thuyết thông tin cần nằm ở độ phân tán từng kênh. Giữ P01, Qproj. H là 49 dòng trước QuickGELU của MLP10 sketch, μ và σ là trung bình và độ lệch chuẩn chia 49. Đặt J=(g(μ+σ)+g(μ−σ))/2−g(μ), cộng W₂J vào 49 patch sau MLP10, giữ CLS. Chi phí hai moment và một chiếu. Null dịch vòng σ, Angle cùng góc theo Null, Minus đảo dấu, Exact dùng mean(g(H))−g(μ). Giữ CQ/CP, Q/P, bảy mốc. Chưa xác lập mới.

Dự đoán biên nhóm đa số khó hơn Null 0,01 cả hai tập, B không kém Exact quá 0,20 điểm. Giữ nếu hơn V016, SR, Psham, QprojSR, QprojSham ≥2 điểm Ext‑1, >1 Ext‑2, CI95 ghép theo lớp 10.000 lần và bỏ lớp dương, hơn Angle, Null và Minus, thêm ròng trên một ảnh đúng ngoài nguồn mỗi sketch ở top 200 và AP ngoài nguồn sửa hơn phá. Thiếu thì loại. Mẫu 32 tách rời 300/252, seed 42, gallery đủ. TU khóa.
