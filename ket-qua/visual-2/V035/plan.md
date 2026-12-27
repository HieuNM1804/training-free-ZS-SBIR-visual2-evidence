# V035 · Định vị khác biệt giữa bản vẽ khi giữ nguyên photo

Khóa 2026-12-27T20:39:37.079711+07:00. V034/shared_loss.csv ghi 2.437 và 2.398 sketch có cả 15 AP V022 dưới 50, nguồn ngoài top 200 V016 và một bản vẽ cùng nguồn đạt ít nhất 50. Nhóm này chiếm 51,18% và 54,95% tổn thất còn lại sau chọn tốt nhất theo nhãn. Kiểm tra nơi mất tín hiệu. P188 thay hai miền cùng lúc, P190 chỉ ra sai lệch khi chọn cặp theo một cách đọc. V035 giữ P01 photo và đo cả nhóm tách theo các bản vẽ khác.

Dùng đầu Qproj trên sketch tại B9, A10, B10 (hàng B), A11 và B11, A sau attention và B sau MLP. Trục loại là CLS ở chính tầng đó. Đối chứng FP bỏ phép chiếu trực giao, bảy mốc, CQ, CP, Q, P. Kiểm tra B11 bằng V016. Một lượt backbone, thêm đọc FP từ các trạng thái trung gian. Chẩn đoán, không tuyển hàng theo nhãn.

Dự đoán ở nhóm khó vừa nêu, tổng tăng biên cosine ảnh đúng ngoài nguồn trừ sai qua MLP10 và MLP11 kém các bản vẽ còn lại ít nhất 0,05 ở Ext‑1 và cùng dấu Ext‑2. Kiểm tra cùng nguồn bằng điểm V016 của bản vẽ khác sau chấm. Lặp khi chia chỉ theo đa số bản vẽ khác có cả 15 AP dưới 50, không dùng AP của truy vấn để chia. CI95 ghép theo lớp dương cho chênh lệch trên cả hai nhóm ở Ext‑1, bỏ từng lớp còn dương, FP giữ dấu. Thiếu thì bác bỏ. Mẫu 30, 12 sketch/lớp, 300 và 252, gallery đủ, seed 42, 10.000 lần bootstrap. TU khóa.
