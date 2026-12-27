# V013 · Tích chéo trong mẫu số LayerNorm của key

Khóa trước khi chạy. V011 đẩy ròng 807 và 768 ảnh đúng khỏi top 200. P143 thay độ dài ở MLP10 trên residual, P192 tách key và value, P194 khớp góc. Ở đây chỉ thay tác động của tích chéo lên mẫu số tại key đọc FP cuối. Không suy ra novelty từ khác biệt này.

Với từng patch, x và h lần lượt là đầu vào và cập nhật MLP11 đã trừ trung bình theo kênh. a=mean((x+h)²)+eps và b=mean(x²+h²)+eps. Nếu tích chéo âm làm logit bị phóng đại, dùng g=sqrt(a/b) chia trung bình nhân của g trên 49 patch cùng ảnh. Thay LN bởi beta+g*(LN−beta) trước khi tính key. Giữ value và đường truyền gốc. Chi phí hai mô men 49×768 và một phép đọc. Giả thuyết đối lập là độ dài có ích hoặc chỉ cần đổi góc. Null tráo g trong ảnh, Angle đi theo Null cùng góc từ FP, Value thay riêng đường value. Không tham số học hoặc dò.

Dự đoán B vượt SR và Psham ít nhất 2 điểm Ext‑1, CI95 dương, dương khi bỏ từng lớp, tăng Ext‑2, lợi hơn Null và Angle, thêm đúng ròng top 200, sửa nhiều hơn phá theo khối lượng AP ngoài nguồn. Thiếu bất cứ điều kiện nào thì loại. Đo biên trên bộ ba ngẫu nhiên và nhóm sâu. 12 sketch mới mỗi lớp lượt thứ 11, seed 42. Toàn gallery, 7 mốc cũ, Q/P từng phía so FP, CQ/CP so CLS. Bootstrap theo lớp 10.000 lần, seed 42. Giữ cấu hình V012, kiểm tra cách ly, một sketch, TU khóa.
