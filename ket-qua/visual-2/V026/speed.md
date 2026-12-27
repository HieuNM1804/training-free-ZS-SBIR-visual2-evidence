# V026 · Số luồng đọc ảnh khi chạy hai T4

**Giữ cấu hình của V025.** Khi giảm từ 8 xuống 2 luồng đọc mỗi split, thời gian của split lâu hơn giảm 0,087%, dưới ngưỡng 5% trong [kế hoạch](plan.md). Thời gian lập chỉ mục tăng 0,56%. Đây là một lần đo trên một mẫu, chưa đủ để kết luận số luồng tối ưu với mọi máy.

| Split | Lượt | Luồng đọc | Chỉ mục (s) | Phần còn lại (s) | Tổng sau kiểm tra (s) |
|---|---|---:|---:|---:|---:|
| Ext‑1 | [V025](../V025/pilot1/cost.csv) | 8 | 69,98 | 46,67 | 116,65 |
| Ext‑1 | [V026](speed1/cost.csv) | 2 | 70,37 | 46,17 | 116,55 |
| Ext‑2 | V025 | 8 | 49,20 | 45,60 | 94,79 |
| Ext‑2 | V026 | 2 | 49,50 | 44,74 | 94,24 |

[GPU 0](speed1/log1) và [GPU 1](speed1/log2) chạy đồng thời trên máy có 4 CPU logic khả dụng. Mỗi split giữ hai luồng chấm CPU, batch photo 64 và từng sketch riêng. So sánh giá trị lớn nhất của hai split, không cộng thời gian. Chi phí khởi động, kiểm tra và lấy kết quả nằm ngoài phép đo. [Đối chiếu](compare.py) khớp SHA của điểm, RGB và mọi mảng ngoài thời gian cho 300 và 252 sketch. Không cộng những sketch này vào cỡ mẫu mới.
