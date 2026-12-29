# V116 · Tách độ lớn và hướng giữa các patch

Đã kiểm thử cục bộ trên đầu vào tổng hợp. Chưa chạy Kaggle. Chưa có điểm Sketchy. Giữ TU khóa.

So sánh QprojSR, B giữ chuẩn và đổi hướng, Radius giữ hướng và đổi chuẩn, Full khôi phục V115. Phép kiểm chính xét B có phục hồi ít nhất nửa phần điểm mất ở V115 và hơn Radius trên cả hai split hay không. So sánh từng sketch với Full và các hàng đã chạy ở V115. Giữ riêng mẫu và giao thức V111. Dùng `train.ipynb` offline, hai T4, seed 42.

[Đề cương](plan.md) · [Mã](../../../.method-worktrees/visual2-patch-radius/visual2/image/experiments/one_sketch/paths.py) · [Kiểm thử biến đổi](test_radius.py) · [Phân tích](factorial.py) · [Kiểm thử phân tích](test_factorial.py)
