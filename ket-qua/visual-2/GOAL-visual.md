# Đích nghiên cứu của visual‑2

Hai tập phát triển Sketchy. Một cấu hình có cơ chế kiểm chứng được đạt đồng thời ít nhất 80 mAP@all Ext‑1 và 80 mAP@200 Ext‑2. Không thay bằng trung bình. Mốc sàng lọc là hơn đối chứng ảnh mạnh ít nhất 2 điểm Ext‑1 với CI95 dương và kiểm tra độ bền trên Ext‑2. Khóa TU cho tới khi đủ điều kiện và có SHA‑256 của cấu hình duy nhất. Không mở dữ liệu hay dùng kết quả TU trong nghiên cứu này.

Chỉ 2.ipynb do người dùng kết nối, Kaggle không mạng. Chỉ CLIP ViT‑B/32 thị giác đã đóng băng, một RGB chuẩn, một vector chuẩn hóa và tích vô hướng mỗi phương pháp, từng sketch độc lập. Không huấn luyện, gradient, ảnh seen, chữ, biến đổi bổ sung, thống kê gallery, thay điểm hay xếp lại. Giữ trùng. Evaluator KD tách biệt. Seed 42, bootstrap ghép 10.000 lần theo lớp, giữ mọi sketch khi lấy lại một lớp. Không thay mục tiêu phiên khác. Xem PROMPT-ANH-ANH.md và 9 mục GOAL.md theo phạm vi thuần ảnh.
