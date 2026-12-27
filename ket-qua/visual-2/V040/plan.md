# V040 · Phần attention 11 ngược hướng MLP10 ở sketch

Khóa 2026-12-27T21:40:14.616027+07:00. V035 ghi biên đúng ngoài nguồn trừ sai ở B10 rồi A11 giảm 0,0418 và 0,0330. P114 bỏ toàn bộ cạnh cộng trực tiếp, P143 đổi độ dài residual. Giả thuyết attention 11 xóa phần nội dung hữu ích do MLP10 vừa ghi. Khả năng khác là phép xóa giúp sửa nhiễu. Không khẳng định mới.

Giữ photo P01, sketch Qproj. Với C trừ trung bình theo kênh, d=unit(C(B10−A10)), a=C(A11−B10). Chỉ trừ min(0, a·d)d khỏi đầu ra block 11 ở 49 patch, giữ CLS và đầu vào MLP11. Null tráo d, Angle cùng góc theo Null, Aligned dùng max, DropAll bỏ toàn bộ cạnh cộng trực tiếp. Thêm một tích vô hướng mỗi patch ngoài việc giữ trạng thái. Không dò.

Mẫu 33 tách rời, 300 và 252 sketch, toàn gallery, seed 42, 10.000 lần bootstrap lớp ghép. Dự đoán tăng biên ở nhóm trên nửa bản vẽ khác khó so Null trên 0,01 cả hai tập. Giữ khi hơn V016, SR, Psham, QprojSR, QprojSham ít nhất 2 điểm Ext‑1 và trên 1 Ext‑2, CI95 và bỏ lớp dương, vượt đối chứng cơ chế, thêm ròng hơn một ảnh đúng ngoài nguồn mỗi sketch ở top 200 và AP ngoài nguồn sửa hơn phá. Thiếu thì loại. TU khóa.
