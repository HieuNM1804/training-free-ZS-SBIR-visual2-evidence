# V124 · Các chiều thay đổi khi đổi query

Khóa 2026-12-29T16:06:35.479075+07:00 trước pilot, research/visual2-query-agreement từ 7ee6c8f5203f671a52f20676eb41a09d3bffa725. V123 cho thấy lợi ích fixed query phụ thuộc biên độ. Hậu kiểm V067 và P376 trong groups.csv cho thấy nhóm cả hai đường ảnh không tăng mất 5,34 và 3,98 điểm qua ngữ nghĩa. Không dùng P376 hoặc nhóm này trong encoder.

Theo [Gandelsman](https://arxiv.org/abs/2310.05916) phân rã thông điệp từng head. D_h là phần chênh lệch FP trừ NP trước L2 của head h, chiếu O, trừ tâm, nhân gamma và projection. E_j = tổng bình phương D_hj theo head. g_j = 1/sqrt(1+E_j/mean(E)). B trả unit(g*x) trên QprojSR, Q và P riêng từng bên, GateCQ, GateCP, GateCLIP trên CLIP. Null dịch vòng g 256 chiều, Angle cùng góc theo Null, Reverse dùng 1/g. Energy dùng FP thay hiệu, Sum bình phương tổng. Cạnh tranh là hướng thay đổi có thông tin phân biệt hoặc chỉ cần giảm biên độ như V123 RootB. Không nhận mới.

Dự đoán B vượt RootB và Angle với CI95 dương, tăng ròng ít nhất một ảnh đúng ngoài nguồn trong top 200 mỗi sketch và hơn QprojSR ở nhóm không tăng cả hai đường. Cần ≥+2 Ext‑1 so đối chứng mạnh, CI dương và bền bỏ lớp, kiểm tra Ext‑2 và cặp đồng thuận V114. Đích +5 và 80/80. Pilot V123 300/252 đủ gallery, seed 42, bootstrap lớp 10.000. Một lần đọc ảnh, thêm chiếu 12 head, một vector 512 và cosine. train.ipynb offline hai T4, TU khóa.
