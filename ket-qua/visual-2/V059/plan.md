# V059 · Gộp đáp ứng mạnh của photo theo kênh

Khóa 2026-12-28T14:36:08.375495+07:00 trước khi chạy. V058 làm mất ròng 952 và 1933 lượt ảnh đúng ngoài nguồn so với QprojSR. V007 hạ kênh triệt tiêu sau chiếu. Ở đây giữ 49 patch, thay riêng phép gộp value trước khi chiếu. Nếu thông tin nhận dạng nằm trong vài vùng của photo, trung bình có thể làm loãng nó. Ngược lại cực trị có thể là nền, hoặc việc đổi chuẩn mới chi phối kết quả.

Nguồn GeM của [Radenovic et al.](https://arxiv.org/abs/1711.02512), công thức 3. [DELG, ECCV 2020](https://arxiv.org/abs/2001.05027) dùng p=3 cố định. Với weight a_i của fixed prefix và kênh value x_i trên P01 trước projection, dùng căn bậc ba tổng a_i max(x_i,0)^3 trừ căn bậc ba tổng a_i max(−x_i,0)^3. p=1 trở về trung bình. Không học, không thay cài đặt theo dữ liệu. Chi phí tuyến tính theo 49×768 trên photo và chuẩn hóa cuối 512 chiều. Chưa khẳng định mới.

B dùng Qproj và photo GeM có dấu. Null xoay từng cặp kênh 45 độ rồi xoay ngược sau gộp, Angle khớp độ dịch góc của B theo hướng Null. Reverse áp dụng lên sketch, giữ P01, Both áp dụng cả hai. Có bốn trạng thái theo CLIP và theo FP. Identity là V016. Đối chứng PosOnly chỉ giữ cực trị dương.

Seed 42, lặp đúng mẫu 39, 300/252 sketch, cả hai gallery. B cần thu thêm ròng trên 1 ảnh đúng ngoài nguồn mỗi sketch so V016 ở cả hai tập, tăng biên trung bình ngoài nguồn và hơn Null, Angle, Reverse. So V016, QprojSR, QprojSham, SR và Psham, yêu cầu Δ ≥2 điểm Ext‑1 và >1 điểm Ext‑2, CI95 và bỏ từng lớp dương. Bootstrap theo lớp 10000 lượt. Tách nguồn, phần mất AP@all sâu sau hạng 1000, cặp đảo, hòa và hỏng. Không dùng kết quả để chọn p. Giữ TU khóa.
