# V016 · Hai can thiệp riêng có bổ trợ nhau?

Khóa 2026-12-27T16:16:30.393492+07:00. Trên V003, tương quan Pearson giữa mức tăng AP từng truy vấn Qproj−FP và P01−FP là 0,546 và 0,324. Dấu trái nhau ở 4414 và 4351 sketch. Không suy điểm ghép bằng cộng AP. Dự đoán cạnh tranh là hai phía cùng sửa một lỗi.

B ghép Qproj của P110 với P01 của P114. Sketch lấy FP trừ hình chiếu lên CLS trước block 12 đã qua phép chiếu FP, chuẩn hóa. Photo bỏ đường cộng attention block 11 nhưng giữ cập nhật MLP, rồi đọc FP. Q và P phải khớp từng bit Qproj và P01. CQ, CP giữ CLS phía kia. QrotP01 dùng phép quay giả cùng góc ở sketch. QprojSR và QprojSham kiểm soát vị trí qua P120. Một encoder và cosine, chi phí thêm một phép đọc FP trên photo, không tham số. Đây là kiểm tra tương tác hai phép đã biết, không nhận mới.

Đo I=B−Q−P+FP. Cần I dương, B hơn SR và Psham ≥2 Ext‑1, bỏ lớp vẫn tăng, dương Ext‑2, hơn đối chứng, CI95 dương, top 200 tăng ròng, khối lượng AP ngoài nguồn sửa hơn phá. Thiếu thì loại. Mẫu mới thứ 14, 12 sketch mỗi lớp, đủ gallery, bootstrap lớp 10000 lần, seed 42. Khóa TU.
