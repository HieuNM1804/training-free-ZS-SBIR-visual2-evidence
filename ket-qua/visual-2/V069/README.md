# V069 · Đọc lại patch với thông điệp FP

**Loại sau pilot.** Trên 300 và 252 sketch, đủ gallery, B đạt 62,071 mAP@all Ext‑1 và 62,075 mAP@200 Ext‑2. So CLIP tăng 32,048 và 26,303. So FP trên chính mẫu này giảm 6,748 [−10,389 đến −3,390] và 2,096 [−5,413 đến +0,835]. So QprojSR giảm 8,441 và 4,329 điểm. Chưa có bằng chứng lợi ích của lần đọc thứ hai. Chỉ đổi sketch đạt 66,110 và 61,922. Chỉ đổi photo đạt 65,550 và 63,620.

So FP, ảnh đúng ngoài nguồn vào/ra top 200 là 9.577/11.300 và 6.078/7.559 lượt. Cặp sửa/hỏng là 33.457.672/98.782.167 và 25.714.184/44.223.333. Seed 42, bootstrap ghép lớp 10.000 lần. TU khóa.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm tra](test_reread.py) · [Chi phí](pilot1/cost.csv) · [Ví dụ](pilot1/examples.csv) · [Điểm](results.csv) · [Biên nhận](pilot1/receipt.sha256)
