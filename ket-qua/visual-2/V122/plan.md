# V122 · Hệ số chung và từng head khi đọc CLS

Khóa 2026-12-29T15:22:50.345240+07:00 trước pilot. Nhánh research/visual2-common-scale từ 7ee6c8f5203f671a52f20676eb41a09d3bffa725. [V121](../V121/README.md) thấy độ lớn × residual trên sketch +1,087/+1,270. [V102](../V102/README.md) gợi ý nhiệt độ chung trên đường patch. Kế thừa AR của Chew và đọc tách residual theo [nguồn](../V067/sources.md). Chưa nhận mới.

Giữ FAR bên kia. Query từng head có hướng N hoặc F với độ dài của F nhân các hệ số 1, g, r/g hoặc r. r = norm N chia norm F, g là trung bình nhân của 12 tỷ số. Như V121, 49 patch, giữ bias và MLP. Tính hiệu bỏ g, bỏ r/g, lấy trung bình hai thứ tự và hai hướng. Tương tác là hiệu khi có trừ khi thiếu residual. Dự đoán trên sketch phần g dương trên cả hai split với CI95 dương, lớn hơn phần riêng và đạt ít nhất +0,5 điểm. Đối thuyết do từng head hoặc nguồn. Kiểm tra ảnh theo cùng công thức, không đặt dấu. Lặp B, Null, Angle của V121. Đòi B hơn đối chứng mạnh ≥2 điểm Ext‑1, CI dương và bền khi bỏ lớp, kiểm tra Ext‑2, sửa ròng đồng thuận ngoài nguồn và top 200. Đích +5 và 80/80.

Mẫu 300/252, loại nguồn V121 trong mỗi split và lấy 12 nguồn khác nhau mỗi lớp. Đủ gallery, bootstrap lớp ghép 10.000, seed 42, train.ipynb Kaggle offline 2 T4. Một lượt ảnh cho các đầu đọc, thêm 4 softmax và 8 MLP trên CLS, mỗi cấu hình một vector 512 và cosine. Không tuning, TU khóa.
