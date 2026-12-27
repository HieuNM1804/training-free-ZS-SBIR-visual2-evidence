# V052 · Tương tác vị trí giữa các patch ở block đầu

Khóa trước điểm 2026-12-28T00:38:16.029885+07:00 trên research/visual2-position-pair, từ V050. V051 cho thấy cùng nguồn chỉ giảm bình phương chênh tổn thất sâu 24,49% và 22,35% với V016. Kiểm tra xem liên hệ vị trí học sẵn có kéo sai các nét khi đổi bố cục. Ngược lại, liên hệ đó có thể cần cho nhận dạng.

Tách e là phần của mã vị trí trừ trung bình 49 vị trí, truyền qua hai LayerNorm với độ lệch chuẩn gốc và không lấy bias. Từng head lấy L=(Wq e)(Wk e)ᵀ/8. B trừ L trừ trung bình theo hàng truy vấn khỏi logit patch–patch. Chuẩn hóa có điều kiện với FP64, giữ nguyên khối lượng CLS, value và hàng CLS. Giữ Qproj và P01. Thêm hai phép chiếu và 12 bảng 49×49. Null tráo đồng thời hàng cột, Angle khớp góc theo Null, Reverse đổi dấu, Marginal chỉ bỏ trung bình. V010 bỏ phần query chung, V011 thay key cuối. Chưa xác lập mới.

Mẫu 39 seed 42 gồm 300/252 sketch và đủ gallery. Giữ nếu trên cả hai tập AP ngoài nguồn ròng do vượt hạng 1.000 tăng >0,5, biên nhóm đa số khó hơn Null >0,01, vào ròng top 200 ngoài nguồn >1 mỗi sketch, thắng đối chứng cơ chế, hơn V016, SR, Psham, QprojSR và QprojSham ≥2 điểm Ext‑1 và >1 Ext‑2, CI95 ghép lớp 10.000 lần và bỏ từng lớp dương. TU khóa. Chi phí và điểm thực nghiệm chỉ báo sau khi chạy.
