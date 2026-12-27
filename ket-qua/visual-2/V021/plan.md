# V021 · Trao đổi hai chiều trong một sketch

Khóa 2026-12-27T17:06:33.310558+07:00. V020 chưa hơn Self. Nếu các patch ít liên quan hút attention một chiều, bỏ dòng chảy lệch sẽ giữ biên với lớp đúng. Ngược lại patch nổi bật có thể cần thu nhiều hơn trả.

Kế thừa ý tưởng attention tầng giữa từ Yang et al., ResCLIP, CVPR 2025, arXiv 2411.15851. Tính A là softmax QKᵀ/8 của 49 patch block 9, trung bình 12 head. R_ij=min(A_ij,A_ji), bù khối lượng thiếu về đường chéo. Dùng a_FP R trước đọc value trên sketch V016. P01 giữ nguyên. Thêm một QK và 12×49², không dò. OneWay dùng A, Null tráo vị trí R, Angle khớp góc theo Null. Cần hơn SR, Psham, V016 ít nhất 2 điểm Ext‑1, CI95 dương, bỏ lớp vẫn tăng, bền Ext‑2, vượt cả ba đối chứng, top 200 tăng và sửa hơn phá AP ngoài nguồn. Thiếu thì loại. Lượt 19, 12 sketch/lớp, đủ gallery, 10000 bootstrap lớp seed 42. TU khóa.
