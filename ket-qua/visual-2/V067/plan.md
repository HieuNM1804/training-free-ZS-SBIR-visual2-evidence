# V067 · Kiểm chứng query và cách đọc, toàn bộ hai split

Khóa trước chạy 2026-12-28T16:26:27.171705+07:00. P109 trên Ext‑1 thấy NP−AR +15,654, FP−NP +5,420. Kiểm tra chuyển giao sang Ext‑2. AR theo Is CLIP Cross-Eyed? mục 5.2, công thức P109. Query từ CLS trước block 12 hoặc từ CLS khởi tạo, cùng 49 patch, có hoặc không có đường đọc CLS cuối. AR/FAR dùng residual, bias và MLP. NP/FP dùng thông điệp attention từ patch, bỏ bias, chiếu sau trừ tâm và nhân gamma. Đây là cụm thay đổi. So riêng từng phía cho cả bốn cạnh hình vuông, ký hiệu sketch_photo. FP nội bộ d1c724f3. Không tuyên bố mới từ tái lập.

Dự đoán NP−AR ≥5 điểm trên cả hai, dương khi bỏ từng lớp và CI95 dương. Đối thuyết do query hoặc chỉ ở hạng sâu. FP−NP và (FAR−AR)−(FP−NP) cùng kiểm tra hai metric trên hai split. Phân tích riêng so CLIP, V016 (B), QprojSR, QprojSham. Đối chứng V046 phải tái hiện. Đo cặp sửa/hỏng, tổn thất APall, biên, top 200 và tách ảnh nguồn. Không dùng nhãn trước chốt điểm.

Seed 42, 10.000 bootstrap ghép lớp. Cả 14.179 và 12.694 sketch, toàn gallery giữ trùng, một sketch, một vector và một cosine mỗi cấu hình. Hai T4, một split mỗi GPU. TU khóa. Mỗi biến thể dùng vector 512 chiều. Chạy python -B visual2/submit.py full1 trong worktree research/visual2-fp-factorial, monitor.py rồi fetch.py cùng tag. So mục tiêu 80/80, mức +5 so đối chứng mạnh cho phương pháp mới.
