# V025 · Hướng dịch trung bình kênh

Khóa 2026-12-27T18:26:18.881707+07:00. MeanOnly V024 trên nhóm khó Ext‑2 tăng 3,668 [0,661, 6,952] so V016 ở 61 sketch. Ext‑1 tăng 0,122 [−2,139, 2,311] ở 65 sketch. Kiểm tra lại trên mẫu pilot 22, 12 sketch/lớp khác các pilot trước. Dự đoán trên nhóm khó của V022 (cả 15 AP chính dưới 50) là hơn 2 ở Ext‑2 và dương ở Ext‑1. Chỉ ghép nhóm sau chấm.

SimAM của Yang và cộng sự, ICML 2021, Hình 3. X trước vị trí, μ=mean(X), d=(X−μ)², G=sigmoid(0,5+d/(4(Σd/48+0,0001))). B cộng δ=mean(XG)−μ vào X của sketch. Nếu chỉ do giảm độ lớn, Uniform cộng −μ‖δ‖/‖μ‖ cũng đạt như vậy. Angle khớp góc cuối theo hướng Uniform. So với XG, V024, Q/P so FP, CQ/CP so CLS. O(49×768), không dò. Giữ khi hơn 2 điểm Ext‑1 so V016, QprojSR, QprojSham, SR với CI95 và bỏ lớp dương, bền Ext‑2, hơn Uniform và Angle, tăng top 200 và sửa hơn phá AP ngoài nguồn. Bootstrap lớp 10000, seed 42. TU khóa.
