# V070 · Tách thành phần đầu đọc

**Loại B.** Khi bỏ residual khỏi FAR, B đạt 66,740 và 64,810, cao hơn CLIP 36,717 và 29,038. So với FP trên cùng 300 và 252 sketch là −2,080 và +0,639. So QprojSR là −3,772 [−5,003 đến −2,501] và −1,594 [−3,882 đến +0,688]. Ảnh đúng ngoài nguồn vào/ra top 200 so với QprojSR là 9.657/10.647 và 7.447/8.287 lượt.

Trung bình Shapley trên 24 thứ tự cho tương tác query × đầu đọc. Residual đóng góp +4,019 và +4,626 điểm, MLP +3,583 và +2,547. Hiệu residual trừ MLP là +0,435 [−1,226 đến +2,107] và +2,080 [+0,224 đến +3,808]. Chưa thể nói residual lớn hơn MLP trên cả hai split. Đây là phân bổ tương tác theo bốn cờ của V070, không phải mức tăng hiệu năng độc lập. P109 dùng phân rã khác.

Pilot 53 cấu hình với toàn gallery, seed 42, bootstrap ghép lớp 10.000. TU khóa. Lần đầu dừng trước chấm vì parser cấu hình. Lượt hợp lệ pilot2 giữ nguyên kế hoạch, khai báo một danh sách tường minh. Giải nén results.zip vào pilot2 rồi chạy python -B shapley.py.

[Kế hoạch](plan.md) · [Mã](pilot2/code.tgz) · [Kiểm tra](test_components.py) · [Điểm](results.csv) · [Shapley](shapley.csv) · [Chi phí](pilot2/cost.csv) · [Ví dụ](pilot2/examples.csv)
