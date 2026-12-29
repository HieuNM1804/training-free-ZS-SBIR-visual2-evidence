# V118 · Tách tổng trọng số patch khỏi tương tác giữa head và patch

Khóa 2026-12-29T12:38:50.804901+07:00 trước pilot. `research/visual2-head-mass` từ 7ee6c8f5203f671a52f20676eb41a09d3bffa725. V067 FP hơn NP 5,420 và 2,539 điểm. V078 tráo phân bố bên trong từng head chưa tách được hai nguồn này. V117 đổi riêng cách gộp value phá 35,4 và 27,1 triệu cặp đồng thuận ngoài nguồn. Ở đây cố định value.

F và N là attention FP và NP ở block 12 trên 49 patch. B dùng [Sinkhorn như Sinkformers, AISTATS 2022](https://arxiv.org/abs/2110.11773) với tổng hàng bằng 1, tổng cột bằng tổng cột F, khởi tạo N, giữ tỉ số chéo của N. Reverse đổi F,N. Null dịch vòng 6 hàng B, Angle khớp góc từ FP về Null, Independent lặp trung bình hàng F. Q/P đổi mỗi bên so với FP, CQ/CP so CLIP. Cùng phép đọc patch, 512 chiều. Chi phí cân bằng ma trận 12×49, 64 vòng rồi kiểm tra sai số. Không chỉnh nhiệt độ.

Dự đoán lợi ích FP chủ yếu do tổng trọng số patch. Yêu cầu B hơn Reverse ít nhất 2 điểm với CI95 dương, gần FP trong 1 điểm cả hai. Đối thuyết là phân công giữa các head mới quan trọng. Để giữ như phương pháp mới còn cần hơn tất cả đối chứng mạnh ít nhất 2 điểm Ext‑1, bền Ext‑2, CI95 dương, hơn Null và Angle, sửa hơn phá theo khối lượng AP, tăng ảnh đúng ngoài nguồn. Đích +5 và 80/80. Hậu kiểm V117 ghép hạng QprojSR 201–1.000 trong lớp, so biên với ảnh sai đứng trước, tách ảnh nguồn. Không dùng để xếp hạng.

Cùng 300/252 sketch V117, toàn bộ gallery, 10.000 bootstrap lớp ghép, bỏ lớp, seed 42. Kaggle offline `train.ipynb`, hai T4. TU khóa. `python -B visual2/submit.py pilot1` rồi `python -B visual2/fetch.py pilot1`.
