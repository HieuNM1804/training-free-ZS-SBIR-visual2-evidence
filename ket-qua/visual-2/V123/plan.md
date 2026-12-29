# V123 · Đổi trọng số tọa độ trước cosine

Khóa 2026-12-29T15:46:13.416949+07:00 trước pilot, research/visual2-power-match từ 7ee6c8f5203f671a52f20676eb41a09d3bffa725. Theo V122, khi giữ photo FAR, lợi ích query cố định khi so trực tiếp lớn hơn qua ngữ nghĩa +5,963/+4,709. Giả thuyết phần lợi ích này tập trung ở chiều biên độ lớn. Giảm chênh lệch giữa các chiều có thể kéo giảm lợi ích của query cố định, đồng thời cứu cặp sai do một vài chiều chi phối. Đối thuyết là dấu, cơ sở hoặc ngữ nghĩa mới quyết định. Đây là đối chứng thuần ảnh cho mục 4.3, không tái lập P376.

Kế thừa power normalization (Perronnin, Sanchez và Mensink, Improving the Fisher Kernel for Large-Scale Image Classification, ECCV 2010) và AR [nguồn](../V067/sources.md). R(x) = chuẩn hóa L2 của sign(x) sqrt(abs(x)). B áp dụng R cho cả hai phía QprojSR, Q và P cho riêng từng bên. Null = H R(Hx) với H Walsh-Hadamard trực chuẩn. Angle dùng hướng Null với góc B. Reverse bình phương giữ dấu. Đủ bốn tổ hợp query trên hai cách đọc và ba không gian. Không coi phép R là mới.

Đo hiệu ứng đổi query sketch khi giữ photo FAR trước trừ sau R. Dự đoán ≥1 điểm, CI95 dương và vượt Null ở cả hai split. Kiểm tra chiều photo và khi giữ bên kia tự nhiên. B cần ≥+2 Ext‑1 so đối chứng mạnh, CI dương, bền bỏ lớp và Ext‑2, hơn Null và Angle, sửa ròng cặp đồng thuận V114 ngoài nguồn và top 200. Đích +5 và 80/80.

Mẫu V122, 300/252 sketch, đủ gallery, seed 42, bootstrap ghép lớp 10.000 lần. Hai T4, train.ipynb offline, một lượt ảnh, 512 căn bậc hai và chuẩn hóa mỗi vector, một cosine. TU khóa.
