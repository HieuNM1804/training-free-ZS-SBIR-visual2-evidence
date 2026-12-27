# V018 · Độ khuếch đại của phép đọc cuối

Khóa 2026-12-27T16:35:12.584825+07:00. V017 kém đối chứng cùng góc ở Ext‑1, −0,235 [−0,467, −0,033]. Đổi hướng chiếu từng sketch có thể không sửa được sự khuếch đại chung do trọng số. Giả thuyết ngược là khuếch đại này giúp giữ tín hiệu lớp.

Babenko và Lempitsky, Aggregating Local Deep Features for Image Retrieval, ICCV 2015 dùng PCA và whitening. Ở đây chỉ kế thừa phép whitening. Từ phép đọc FP của CLIP lấy A = Oᵀ C diag(gamma) proj, với C trừ trung bình kênh. Tính H=(AᵀA)⁻¹ᐟ² bằng trọng số duy nhất, không lấy thống kê ảnh. Kiểm tra H AᵀA H bằng I sai số dưới 1e−6 ở double. Khác P139 đã chuẩn hóa từng head trước khi tính Gram. B lấy hai vector V016 nhân H rồi chuẩn hóa L2. Một phân rã 512 chiều khi mở index, một nhân 512×512 mỗi vector. Không dò.

WQ và WP chỉ thay một phía V016. Null tráo trị riêng của H, Angle cùng hướng Null cùng góc với B tính từ từng vector V016. Giữ bảy mốc cũ, Q/P so FP, CQ/CP so CLS. Cần hơn V016, SR, Psham ≥2 Ext‑1, CI95 dương, bỏ từng lớp vẫn dương, bền Ext‑2, hơn Null và Angle, top 200 tăng ròng, sửa khối lượng AP ngoài nguồn hơn phá. Thiếu thì loại. Mẫu thứ 16, 12 sketch mỗi lớp, gallery đủ, bootstrap 10000 lượt theo lớp và seed 42. TU khóa.
