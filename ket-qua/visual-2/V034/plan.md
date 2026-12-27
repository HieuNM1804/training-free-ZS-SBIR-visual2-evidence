# V034 · Đồng bộ phần thay đổi cổng giữa sketch và photo

Khóa 2026-12-27T20:27:38.940007+07:00. Ở V033, Numerator giảm cosine dương ngoài nguồn 0,0232 và 0,0205 so V016, giảm cosine âm 0,0101 và 0,0103. Nếu lệch giữa hai phía làm mất tín hiệu lớp thì áp dụng cùng toán tử lên photo sẽ tăng biên đúng trừ sai và giảm tổn thất ngoài nguồn sau hạng 1.000 ở Ext‑1. Ngược lại, có thể tín hiệu hữu ích của photo sẽ mất theo.

Mỗi ảnh dùng riêng d từ tương tác QuickGELU đổi dấu V030. Đặt x là residual u của Qproj hoặc seq+update của P01. Đọc K từ LN(x−d), V từ LN(x)−γC(d)/σ(x), như Numerator V033. B sửa cả hai phía, QueryOnly và PhotoOnly sửa riêng từng phía. Null dịch kênh d trên photo, Angle khớp góc này, NullQ và AngleQ tương ứng ở sketch. Reverse đổi dấu d ở photo. Giữ bảy mốc, CQ/CP với CLS, Q/P với FP. Chi phí thêm mỗi ảnh là LN, c_fc và một c_proj gộp. Chưa xác lập tính mới.

Mẫu 29 tách rời, seed 42, 300 và 252 sketch. Đo tương tác B−QueryOnly−PhotoOnly+V016. Giữ khi B hơn QueryOnly, PhotoOnly, các đối chứng cơ chế và hơn V016, SR, Psham, QprojSR, QprojSham ít nhất 2 điểm Ext‑1 và trên 1 Ext‑2, CI95 ghép theo lớp 10.000 lần và bỏ lớp dương, tăng ròng trên một ảnh đúng ngoài nguồn mỗi sketch ở top 200, sửa hơn phá khối lượng AP ngoài nguồn. Thiếu thì loại. TU khóa.
