# V015 · Hướng ghi riêng từng nơ-ron qua head

Khóa 2026-12-27T16:07:27.080410+07:00. SR và Psham cùng dưới 50 ở 3695 và 4010 truy vấn. Nguồn Gandelsman et al. ICLR 2025, arXiv 2406.04341, phân rã đường ghi MLP qua attention. Kế thừa FP P108. Nhánh neuron-correspondence dùng cả chữ, V008 tái dựng từ đầu ra. Ở đây chỉ thay tương phản attention, dùng trực tiếp kích hoạt patch.

T_hi là cột i MLP11 qua các phép trừ trung bình, gamma, V_h, O_h và projection FP. D_i=unit(Σ_h T_hi). c_hi=Σ_p (a_hp−1/49) GELU_pi / sigma_p. Trong FP trước chuẩn hóa, thay mỗi c_hi T_hi bằng hình chiếu lên D_i. Kiểm tra phần bị thay với đường tính gộp sai số tương đối dưới 1e−4. Null tráo D sau khi tính hệ số, Angle cùng góc với B theo Null, Remove xóa tương phản. Chi phí lưu 12×3072×512 float và nhân mỗi ảnh. Không dò.

Nếu hướng chung giữ tín hiệu lớp, B hơn SR và Psham ≥2 Ext‑1, bỏ lớp vẫn dương, tăng Ext‑2, CI95 dương cả hai, hơn Null, Angle, Remove, sửa hơn phá ngoài nguồn theo khối lượng AP, top 200 tăng ròng. Ngược lại head riêng chứa phân biệt quan trọng. Thiếu điều kiện thì loại. Lượt 13, 12 sketch mới mỗi lớp, đủ gallery. Bảy mốc cũ, Q/P trên FP, CQ/CP trên CLS. Seed 42, 10000 bootstrap lớp. Khóa TU.
