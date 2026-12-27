# V019 · Tách chuẩn photo bằng hai ma trận nghịch đảo

Khóa 2026-12-27T16:46:04.551632+07:00. Trên V018, WP−WQ tăng 0,043 và 0,479 điểm nhưng hai CI95 chứa 0. Hệ số ở tử số của hai cách chấm này giống nhau. P178 đo mẫu số khi cộng ba vector theo một đường khác. Kiểm tra trên mẫu mới khi giữ nguyên tử số của V016.

Với q và p chuẩn hóa từ V016, H=(AᵀA)⁻¹ᐟ² của V018 và J=H⁻¹. B dùng unit(qJ) và unit(pH). Vì JHᵀ=I, tử số trước chuẩn hóa bằng q·p. Trên một truy vấn, thay đổi thứ tự chỉ phụ thuộc chuẩn pH và sai số số học. Kiểm tra tích hai ma trận đã làm tròn có sai số tối đa dưới 2e−5. Tính ma trận một lần từ trọng số, thêm một nhân 512×512 mỗi ảnh. Không tham số dò.

Nếu giảm điểm do độ khuếch đại của photo sửa sai thật, B cần vượt V016, SR và Psham ít nhất 2 điểm Ext‑1, CI95 dương, bỏ từng lớp vẫn tăng và bền Ext‑2, hơn Reverse (hoán đổi J,H), Null (tráo phổ, vẫn nghịch đảo) và Angle (khớp góc từng phía). Tăng ròng top 200 và khối lượng AP sửa ngoài nguồn lớn hơn phá. Thiếu điều kiện thì loại. Đối thuyết là tử số mới quan trọng. WQ, WP, V018, InvQ tách các phía. Q/P so FP và CQ/CP so CLS. Tất cả dùng cosine, từng ảnh độc lập. Mẫu 17, 12 sketch mỗi lớp, đủ gallery. Seed 42, bootstrap lớp 10.000 lượt. TU khóa. Chưa xác lập mới.
