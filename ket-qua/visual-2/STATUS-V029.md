# Kết quả đến V029 · 27/12/2026

Mục tiêu 80/80 còn mở. [Toàn tập V022](V022/README.md) đo cùng cấu hình QprojSR 71,205 mAP@all và 66,759 mAP@200. QprojSham đạt 71,142 và 66,876. Chưa có cơ chế đạt điều kiện giữ. Khóa TU.

[Thử nghiệm V029](V029/README.md) bác bỏ việc giảm theo độ phân tán 49 vùng trong mỗi photo. Mẫu 25 tách rời gồm 300 và 252 sketch. Chạy từ `2.ipynb`, hai T4, mỗi split 8 luồng đọc và 2 luồng chấm. Lượt đầu dừng trước chấm ở kiểm tra Angle. Lượt hai dùng float64 riêng để dựng đối chứng. Giữ nguyên ngưỡng, dữ liệu, công thức và kế hoạch. [Log](V029/retry.md).

## Phân tích V022 sau chấm

Với từng sketch tính AP trừ AP trung bình của các bản vẽ cùng nguồn, lấy tổng bình phương rồi chia cho tổng bình phương sau khi trừ trung bình từng lớp. V016 đạt 61,14% [56,21 đến 65,92] và 66,28% [60,98 đến 70,40]. Hai mốc QprojSR và QprojSham cũng cho kết quả gần như vậy. Đây là biến thiên quan sát, chưa tách được nét vẽ, bố cục và chất lượng bản vẽ. CI95 bootstrap 10.000 lần theo lớp, seed 42.

Sau khi trừ trung bình trong từng nguồn, điểm cosine với ảnh đúng ngoài nguồn đóng góp 91,90% và 94,04% hiệp phương sai giữa AP và biên đúng trừ sai. Điều này gợi ý đo xem tín hiệu nhận diện lớp xuất hiện rồi mất ở đâu trong quá trình xử lý một sketch. Chỉ hậu kiểm. [Mã](V029/within_source.py) · [Bảng](V029/within_source.csv).
