# V075 · Loại điều chỉnh vị trí theo phân bố patch

Mẫu 300/252 sketch, toàn gallery, seed 42. B đạt 60,329 và 54,688. So CLIP tăng 30,306 và 18,917. So QprojSR giảm 10,183 [−14,915 đến −5,801] và 11,715 [−15,585 đến −8,162], thắng 5/25 và 0/21 lớp. So Null giảm 3,817 và 4,565. Lượt ảnh đúng ngoài nguồn vào/ra top 200 là 8.598/14.847 và 5.443/11.659 so QprojSR. Số cặp sửa/hỏng là 47.979.138/157.705.567 và 27.499.878/98.088.999.

Chẩn đoán bằng nhãn sau chấm trên cùng mẫu. Chọn danh sách tốt nhất riêng mỗi sketch trong 28 cấu hình V067 và 8 hàng B mới cho 76,814 và 78,557. Chỉ 8/64 và 1/49 sketch từng dưới 50 đạt ít nhất 50. V075 riêng giúp 6 và 1, Null giúp 2 và 2. Không dùng lựa chọn theo nhãn khi suy luận.

[Kế hoạch](plan.md) · [Chi phí](pilot1/cost.csv) · [Ví dụ](pilot1/examples.csv) · [Mã](pilot1/code.tgz) · [Kiểm tra](test_grid.py) · [Trần trên mẫu](recover.csv) · [Đối chứng](layout_audit.csv)

## Lỗi hệ thống trên các sketch khó

Hậu kiểm trên cùng mẫu. Nhóm có AP dưới 50 ở cả 36 bảng còn 56 và 48 sketch. Trong hợp top 200 của QprojSR và tám phương pháp B, số ID đúng ngoài nguồn trung bình chỉ 79,48 và 61,85. [Độ phủ](hard_overlap.csv).

So bảng QprojSR với từng B, loại các ID sai xuất hiện trong cả hai rồi chọn độc lập một ảnh sai mỗi bên. Dùng xác suất chính xác hai ảnh sai có cùng lớp. Đối chứng thay sketch thứ hai bằng sketch cùng lớp thật, khác nguồn và cùng nhóm khó. Chỉ giữ trường hợp có đủ đối chứng. Khác ID vẫn có thể trùng nội dung.

|Tập|Sketch và lớp|Cùng sketch|Đối chứng|Chênh lệch điểm phần trăm [CI95]|
|---|---|---:|---:|---:|
|Ext‑1|53, 17 lớp|28,13%|9,21%|+18,91 [12,10 đến 26,84]|
|Ext‑2|44, 12 lớp|38,45%|28,19%|+10,26 [5,08 đến 14,95]|

[So sánh chính](matched.csv) · [Chồng lấp lớp sai](confusion.csv) · [Sau loại ID chung](disjoint.csv). Bootstrap 10.000 lần theo lớp, seed 42. Đây là chẩn đoán sau chấm, không chứng minh nguyên nhân hay dùng để chọn phương pháp theo từng sketch. Để tái lập, giải nén ZIP của V067–V075 vào từng thư mục chạy rồi chạy các tệp Python cùng tên bảng.
