# V017 · Tách hướng CLS theo tương phản giữa patch

Khóa 2026-12-27T16:26:26.303344+07:00. V016 giữ cả 21 lỗi do hai phía cùng gây ra trong 8.832 bộ ba ngoài nguồn. Nếu CLS chứa chi tiết hình dạng có ích, bỏ toàn bộ hướng này sẽ phá một số cặp đúng. Giả thuyết ngược là cả thành phần nằm trong không gian tương phản cũng gây lệch.

Simon và cộng sự, Adaptive Subspaces for Few-Shot Learning, CVPR 2020, mục 4.1, DOI 10.1109/CVPR42600.2020.00419 dùng SVD và chiếu trực giao theo lớp. Chỉ kế thừa phép chiếu. Từ 49 value sau O và phép chiếu tuyến tính FP của một sketch, trừ trung bình theo patch, lấy cơ sở hàng V qua SVD với ngưỡng số học. Gọi c là CLS trước block cuối qua cùng phép chiếu. Lấy r=c−VVᵀc với V viết theo cột. Trừ hình chiếu của FP lên r, chuẩn hóa L2. Photo giữ P01. Chi phí một SVD 49×512 mỗi sketch. Không tham số dò.

So với V016 bỏ theo c, Angle cùng góc với B hướng V016, Reverse bỏ theo c−r. Giữ bảy mốc, Q/P so FP, CQ/CP so CLS. Cần B hơn SR, Psham và V016 tối thiểu 2 điểm Ext‑1, CI95 dương, bỏ từng lớp vẫn tăng, bền trên Ext‑2, vượt Angle và Reverse. Khối lượng AP ngoài nguồn sửa nhiều hơn phá, tăng ròng ảnh đúng top 200. Thiếu thì loại. Mẫu thứ 15, 12 sketch/lớp, gallery đủ. Bootstrap lớp 10.000 lượt seed 42. Khóa TU.
