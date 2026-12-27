# V031 · Phần chung của kênh đổi dấu đi qua key hay value?

Khóa 2026-12-27T19:53:58.559779+07:00. V030 MeanOnly trừ V016 đạt −0,435 và +1,119. Có thể đổi key gây hại khi chọn vùng còn đổi value có ích. Giả thuyết cạnh tranh là tác dụng đến từ góc hoặc do chọn mẫu. P192, P194 xét cập nhật MLP trên từng patch. V031 chỉ xét phần chung của tương tác đổi dấu V030 trên sketch. Chưa xác lập tính mới.

Giữ photo P01. Lấy d=W₂ mean(T) từ T đã khóa ở V030. Với z=LN₁₂(u) và z′=LN₁₂(u−d), lấy FP rồi Qproj, B dùng K(z),V(z′). KeyOnly dùng K(z′),V(z). Angle khớp góc theo KeyOnly. BothPaths dùng z′ cả hai phía. Null dịch vòng d một kênh qua value. Thêm một c_fc, một c_proj gộp, LN và V. Không dò. Giữ 7 mốc, CQ/CP, Q/P.

Mẫu 27 tách rời, seed 42, 300 và 252 sketch, đủ gallery. Kiểm tra riêng việc lặp lại tín hiệu BothPaths của V030 MeanOnly trên Ext‑2 với mAP@200 cao hơn V016, CI95 dương. Dự đoán B hơn KeyOnly và BothPaths trên cả hai tập. Kiểm tra thêm tương tác I = BothPaths − KeyOnly − B + V016 tính trên AP từng sketch, với hai thước đo trên cả hai tập. Giữ cơ chế khi B hơn V016, SR, Psham, QprojSR và QprojSham ít nhất 2 điểm Ext‑1 và trên 1 điểm Ext‑2, CI95 ghép theo lớp 10.000 lần và khi bỏ từng lớp dương, vượt các đối chứng cơ chế, tăng ròng hơn một ảnh đúng ngoài nguồn mỗi sketch trong top 200, AP ngoài nguồn sửa hơn phá. Thiếu thì loại. TU khóa.
