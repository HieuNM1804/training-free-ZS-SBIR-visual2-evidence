# V121 · Hướng, độ lớn từng head và residual CLS

Khóa 2026-12-29T15:05:31.721384+07:00 trước khi chạy. Nhánh research/visual2-residual-factor từ 7ee6c8f5203f671a52f20676eb41a09d3bffa725. [V067](../V067/README.md) cho tương tác cách đọc × query 5,681 và 4,484 nhưng gộp nhiều thao tác. Theo [nguồn V067](../V067/sources.md) kế thừa AR của Chew, tách residual và MLP từ ClearCLIP, phân rã attention của Gandelsman. V101–102 khảo sát độ lớn khi chỉ đọc patch. Đây là kiểm chứng cơ chế, chưa nhận mới.

Block cuối, 49 patch. N lấy từ CLS thật và F từ CLS khởi tạo. XY dùng hướng X và norm Y riêng từng head. Dùng softmax của qKᵀ/8. Cộng bias V, chiếu cả bias O. Thêm 0 hoặc 1 lần residual CLS trước MLP, giữ nguyên MLP, LN và chiếu. Đo tám ô cả hai phía và riêng sketch khi photo FAR. AR là NN1, FAR là FF1, Reverse là NN0 và B là FF0. Q/P thay riêng sketch/photo từ FAR, CQ/CP từ CLIP. Null đảo hai nửa chiều residual bảo toàn norm, Angle giữ góc FAR tới B theo Null. NNlin/FFlin bỏ tiếp MLP, NP/FP bỏ tiếp bias và đổi LN. Không dò tham số.

Dự đoán chênh lệch FF−NN khi giữ trừ khi bỏ residual dương ≥2 điểm cả hai split, phần hướng chiếm hơn nửa bằng trung bình hai đường đổi hướng. Đối thuyết là tương tác chủ yếu ở MLP hoặc bias. Tách cả trường hợp cố định photo. B chỉ giữ nếu ≥+2 so đối chứng mạnh Ext‑1, CI95 dương, bền khi bỏ lớp và trên Ext‑2, vượt Null/Angle, sửa ròng cặp đồng thuận V114 ngoài nguồn và thêm ròng đúng top 200. Đích +5 và 80/80. Đo sửa/phá, hòa, nguồn và lỗi sâu. Không dùng AP toàn bảng để giải thích AP@200.

Seed 42, bootstrap ghép lớp 10.000. Mẫu V120 300/252, đủ gallery, train.ipynb offline hai T4, mỗi GPU một split và hai luồng hậu kiểm. Một lượt encoder, mỗi cấu hình một vector, một cosine. Đọc thêm từ tensor cuối và MLP, ghi chi phí cả lô. TU khóa.
