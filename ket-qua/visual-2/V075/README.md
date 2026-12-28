# V075 · Loại điều chỉnh vị trí theo phân bố patch

Mẫu 300/252 sketch, toàn gallery, seed 42. B đạt 60,329 và 54,688. So CLIP tăng 30,306 và 18,917. So QprojSR giảm 10,183 [−14,915 đến −5,801] và 11,715 [−15,585 đến −8,162], thắng 5/25 và 0/21 lớp. So Null giảm 3,817 và 4,565. Lượt ảnh đúng ngoài nguồn vào/ra top 200 là 8.598/14.847 và 5.443/11.659 so QprojSR. Số cặp sửa/hỏng là 47.979.138/157.705.567 và 27.499.878/98.088.999.

Chẩn đoán bằng nhãn sau chấm trên cùng mẫu. Chọn danh sách tốt nhất riêng mỗi sketch trong 28 cấu hình V067 và 8 hàng B mới cho 76,814 và 78,557. Chỉ 8/64 và 1/49 sketch từng dưới 50 đạt ít nhất 50. V075 riêng giúp 6 và 1, Null giúp 2 và 2. Không dùng lựa chọn theo nhãn khi suy luận.

[Kế hoạch](plan.md) · [Chi phí](pilot1/cost.csv) · [Ví dụ](pilot1/examples.csv) · [Mã](pilot1/code.tgz) · [Kiểm tra](test_grid.py) · [Trần trên mẫu](recover.csv) · [Đối chứng](layout_audit.csv)
