# V124 · Độ nhạy khi thay query

**Loại B.** Pilot 300/252 sketch, đủ gallery, seed 42, hai T4, train.ipynb offline. TU khóa. CI95 ghép theo lớp 10.000 lần. Chưa xác lập novelty.

|Cấu hình|Ext‑1 mAP@all|Ext‑2 mAP@200|
|---|---:|---:|
|CLIP|29,005|35,372|
|FP|68,030|65,667|
|QprojSR|70,219|67,872|
|Chỉ sketch|70,408|67,693|
|Chỉ photo|70,740|68,013|
|B hai phía|70,849|67,800|
|V123 RootB|70,712|68,140|
|Energy|71,342|68,305|

So với Energy, B giảm 0,493 [−0,903 đến −0,095] và 0,504 [−1,096 đến 0,051]. Thắng 9/25 và 7/21 lớp. Bỏ lớp còn −0,573 đến −0,411 và −0,647 đến −0,332. So QprojSR, ngoài nguồn top 200 vào/ra 3.392/3.269 và 2.392/2.374. Cặp đồng thuận V114 sửa/phá 6.003.646/2.792.219 và 2.834.482/3.298.023. Năm trên 2.376 kiểm tra có thay đổi thứ tự khi hòa, sai lệch AP tối đa dưới 0,00009 điểm.

Nhóm fixed query không giúp cả hai cách đọc là phân nhóm hậu kiểm bằng nhãn. B tăng 3,416 và 1,717 điểm so QprojSR trên 36 và 60 sketch này. Energy dùng cường độ từng head thay độ nhạy, so QprojSR tăng 1,123 [0,717 đến 1,553] và 0,433 [−0,688 đến 1,525]. V125 lặp lại Energy trên nguồn khác.

[Kế hoạch](plan.md) · [Hậu kiểm toàn tập](groups.csv) · [Theo nhóm](contrast.csv) · [CI](band.csv) · [Điểm](all_modes.csv) · [Chi phí](pilot1/cost.csv) · [Mã](pilot1/code.tgz)
