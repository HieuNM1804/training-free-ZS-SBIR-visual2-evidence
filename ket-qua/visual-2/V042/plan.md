# V042 · Thành phần ngược hướng riêng từng vùng

Khóa 2026-12-27T22:06:37.476899+07:00. V041 cho thấy tương quan riêng phần với biên V016 là 0,396 và 0,257 sau khi tách lớp, tích độ lớn và tích trung bình. Dự đoán tăng thành phần này giúp phân biệt lớp. Cũng có thể đây chỉ là dấu hiệu của sketch dễ. V040 dùng hướng chưa trừ trung bình 49 patch và bỏ phần ngược hướng.

Giữ P01, Qproj, CLS và đầu vào MLP11. Với w và a như V041, L trừ trung bình 49 patch, h=unit(Lw), J=L[min(0,La·h)h]. Cộng J vào đầu ra block 11 của từng patch sketch. Null tráo h, Angle khớp góc theo Null, Reverse trừ J, Whole cộng La. Thêm phép trừ trung bình và chiếu 49 vector. Không dò. Chưa khẳng định mới.

Mẫu 34 tách rời, 300 và 252 sketch, đủ gallery, seed 42. Giữ nếu tăng biên so Null >0,01 ở nhóm đa số bản vẽ khác khó, hơn đối chứng cơ chế, vượt V016, SR, Psham, QprojSR và QprojSham ít nhất 2 điểm Ext‑1 và trên 1 điểm Ext‑2, CI95 ghép theo lớp 10.000 lần và bỏ từng lớp dương, thêm ròng hơn một ảnh đúng ngoài nguồn mỗi truy vấn trong top 200, AP ngoài nguồn sửa hơn phá. Thiếu thì loại. TU khóa.
