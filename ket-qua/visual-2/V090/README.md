# V090 · Giữ nguyên góc giữa các patch qua MLP10

**Loại phép quay chung.** Mẫu phát triển 39 gồm 300 và 252 sketch, 17.100 và 12.552 photo, seed 42, hai T4 của train.ipynb. TU khóa.

|Phép đo|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|B, chỉ sketch|54,168|53,343|
|Chỉ photo|59,713|66,296|
|Cả hai|43,479|56,678|
|Giữ nguyên hướng từng patch trước MLP10|32,588|32,633|
|B − CLIP|+24,145|+17,572|
|B − FP|−14,652|−10,827|
|B − QprojSR|−16,344 [−21,227 đến −11,305]|−13,060 [−17,643 đến −8,702]|
|B − QprojSham|−16,270 [−21,169 đến −11,223]|−13,173 [−17,771 đến −8,772]|
|B − Null|+2,303|+0,276|
|B − Angle|+0,612|−0,736|

Bootstrap ghép lớp 10.000 lần. So QprojSR thắng 4/25 và 2/21 lớp. Bỏ từng lớp còn −17,252 đến −15,567 và −13,977 đến −11,914. Top 200 ngoài nguồn vào/ra 11.622/20.244 và 6.164/13.022. 754/756 phép kiểm tra thứ tự khớp hoàn toàn. Hai lượt P khác hai vị trí do đồng điểm, một ở top 100. Cả bốn chỉ số và top 200 khớp.

## So sánh theo góc đầu vào

Ở MLP10, ghép theo từng patch mốc với sai khác góc đầu vào ≤0,01 radian giữ 41,09% và 41,37% cạnh. Mức co góc của cặp kề trừ cặp xa là −0,02051 [−0,02228 đến −0,01873] và −0,02108 [−0,02272 đến −0,01932] radian. Dấu âm ở mọi lớp. Ở attention 10 hai khoảng chứa 0. MLP xử lý từng patch. Phép so sánh không tách được nội dung khỏi vị trí. Giữ góc bằng một phép quay chung cũng bỏ thay đổi hướng riêng. Cần tách hai yếu tố này.

[Kế hoạch](plan.md) · [Mã](pilot1/code.tgz) · [Kiểm thử](test_spin.py) · [Ghép](matched.csv) · [Thứ tự](order.csv) · [Phân rã](rank_cost.csv) · [Ví dụ](pilot1/examples.csv) · [Chi phí](pilot1/cost.csv)
