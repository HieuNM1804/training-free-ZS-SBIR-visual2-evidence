# V046 · Kiểm tra giới hạn V045 trên toàn tập

Khóa 2026-12-27T23:00:06.725599+07:00. V045 đạt 72,781 mAP@all khi biết nhãn và chuyển toàn bộ ảnh sai trong 200 hạng đầu xuống cuối. Lặp V022 trên 14.179 và 12.694 sketch, đủ gallery, 15 hàng. Chỉ thay phần hậu kiểm và nén. So SHA từng truy vấn và toàn bộ chỉ số. Kiểm tra công thức V045 ở K=0,100,200,500,1000 cho CLIP, V016, QprojSR, QprojSham. Dự đoán V016 dưới 80 Ext‑1 tại K=200 kể cả CI95 và bỏ lớp. Seed 42, bootstrap lớp 10.000. AP toàn bảng cả hai tập chỉ để chẩn đoán. TU khóa.
